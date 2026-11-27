"""Train and evaluate EfficientNet-B0 on the complete 15-class colour dataset.

Images are hashed and deduplicated before a fixed 70/15/15 stratified split.
The test split is evaluated once, after validation-based model selection.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
from PIL import Image
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_recall_fscore_support,
)
from sklearn.model_selection import train_test_split
from torch.utils.data import DataLoader, Dataset
from torchvision import transforms

from backend.models.efficientnet import CLASS_NAMES, build_efficientnet_b0


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = (
    PROJECT_ROOT
    / "dataset"
    / "full_15_classes_source"
    / "plantvillage dataset"
    / "color"
)
OUTPUT_DIR = PROJECT_ROOT / "backend" / "weights"
CHECKPOINT_PATH = OUTPUT_DIR / "efficientnet_b0_plantvillage15_full_best.pth"
METADATA_PATH = OUTPUT_DIR / "efficientnet_b0_plantvillage15_full_metadata.json"
SPLIT_PATH = OUTPUT_DIR / "full_dataset_split_manifest.json"
METRICS_PATH = OUTPUT_DIR / "evaluation_metrics_full.json"
HISTORY_PATH = OUTPUT_DIR / "training_history_full.json"

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}
SEED = 42


def seed_everything(seed: int = SEED) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def windows_long_path(path: Path | str) -> str:
    """Return a path PIL can open even when it exceeds MAX_PATH on Windows."""
    absolute = os.path.abspath(os.fspath(path))
    if os.name == "nt" and not absolute.startswith("\\\\?\\"):
        return "\\\\?\\" + absolute
    return absolute


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with open(windows_long_path(path), "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def discover_unique_images() -> tuple[list[str], list[int], list[str], int]:
    paths: list[str] = []
    labels: list[int] = []
    hashes: list[str] = []
    seen_hashes: set[str] = set()
    duplicate_count = 0

    for class_index, class_name in enumerate(CLASS_NAMES):
        class_dir = DATA_ROOT / class_name
        if not class_dir.is_dir():
            raise FileNotFoundError(f"Missing class directory: {class_dir}")

        # pathlib.Path.is_file() can return False for these original filenames
        # because the absolute project path exceeds Windows MAX_PATH.  scandir
        # resolves file metadata from the shorter parent directory correctly.
        with os.scandir(class_dir) as entries:
            class_files = sorted(
                (Path(entry.path) for entry in entries if entry.is_file()),
                key=lambda path: path.name,
            )
        class_files = [path for path in class_files if path.suffix.lower() in IMAGE_EXTENSIONS]
        if not class_files:
            raise RuntimeError(f"No images found for class: {class_name}")

        # Hashing is I/O-bound; parallel reads avoid a several-minute delay on
        # Windows Defender/NTFS when opening thousands of small JPEG files.
        with ThreadPoolExecutor(max_workers=8) as pool:
            class_hashes = pool.map(sha256_file, class_files)
        for path, file_hash in zip(class_files, class_hashes):
            if file_hash in seen_hashes:
                duplicate_count += 1
                continue
            seen_hashes.add(file_hash)
            paths.append(str(path.relative_to(PROJECT_ROOT)))
            labels.append(class_index)
            hashes.append(file_hash)

    return paths, labels, hashes, duplicate_count


def build_split() -> tuple[dict[str, list[dict]], dict]:
    if SPLIT_PATH.exists():
        data = json.loads(SPLIT_PATH.read_text(encoding="utf-8"))
        return data["splits"], data["summary"]

    paths, labels, hashes, duplicate_count = discover_unique_images()
    indices = np.arange(len(paths))

    train_indices, remainder_indices = train_test_split(
        indices,
        test_size=0.30,
        random_state=SEED,
        stratify=np.asarray(labels),
    )
    val_indices, test_indices = train_test_split(
        remainder_indices,
        test_size=0.50,
        random_state=SEED,
        stratify=np.asarray(labels)[remainder_indices],
    )

    def records(selected: np.ndarray) -> list[dict]:
        return [
            {
                "path": paths[int(index)],
                "label": int(labels[int(index)]),
                "class_name": CLASS_NAMES[int(labels[int(index)])],
                "sha256": hashes[int(index)],
            }
            for index in selected
        ]

    splits = {
        "train": records(train_indices),
        "validation": records(val_indices),
        "test": records(test_indices),
    }
    summary = {
        "seed": SEED,
        "source_directory": str(DATA_ROOT.relative_to(PROJECT_ROOT)),
        "total_unique_images": len(paths),
        "duplicates_removed": duplicate_count,
        "train_images": len(train_indices),
        "validation_images": len(val_indices),
        "test_images": len(test_indices),
        "class_names": CLASS_NAMES,
        "class_counts": {
            CLASS_NAMES[index]: count
            for index, count in sorted(Counter(labels).items())
        },
    }
    SPLIT_PATH.write_text(
        json.dumps({"summary": summary, "splits": splits}, indent=2),
        encoding="utf-8",
    )
    return splits, summary


class PlantDataset(Dataset):
    def __init__(self, records: list[dict], transform) -> None:
        self.records = records
        self.transform = transform

    def __len__(self) -> int:
        return len(self.records)

    def __getitem__(self, index: int):
        record = self.records[index]
        image_path = PROJECT_ROOT / record["path"]
        with Image.open(windows_long_path(image_path)) as source:
            image = source.convert("RGB")
        return self.transform(image), int(record["label"])


def make_loaders(splits: dict, batch_size: int, workers: int):
    normalize = transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225],
    )
    train_transform = transforms.Compose(
        [
            transforms.RandomResizedCrop(224, scale=(0.80, 1.0)),
            transforms.RandomHorizontalFlip(p=0.5),
            transforms.RandomVerticalFlip(p=0.15),
            transforms.RandomRotation(20),
            transforms.ColorJitter(
                brightness=0.15,
                contrast=0.15,
                saturation=0.15,
                hue=0.02,
            ),
            transforms.ToTensor(),
            normalize,
        ]
    )
    evaluation_transform = transforms.Compose(
        [
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            normalize,
        ]
    )

    loader_options = {
        "batch_size": batch_size,
        "num_workers": workers,
        "pin_memory": torch.cuda.is_available(),
        "persistent_workers": workers > 0,
    }
    return {
        "train": DataLoader(
            PlantDataset(splits["train"], train_transform),
            shuffle=True,
            **loader_options,
        ),
        "validation": DataLoader(
            PlantDataset(splits["validation"], evaluation_transform),
            shuffle=False,
            **loader_options,
        ),
        "test": DataLoader(
            PlantDataset(splits["test"], evaluation_transform),
            shuffle=False,
            **loader_options,
        ),
    }


def class_weights(records: list[dict], device: torch.device):
    counts = Counter(record["label"] for record in records)
    total = len(records)
    values = [total / (len(CLASS_NAMES) * counts[index]) for index in range(len(CLASS_NAMES))]
    return torch.tensor(values, dtype=torch.float32, device=device)


def run_epoch(model, loader, criterion, device, optimizer=None) -> dict:
    training = optimizer is not None
    model.train(training)
    total_loss = 0.0
    y_true: list[int] = []
    y_pred: list[int] = []

    for images, targets in loader:
        images = images.to(device, non_blocking=True)
        targets = targets.to(device, non_blocking=True)
        if training:
            optimizer.zero_grad(set_to_none=True)

        with torch.set_grad_enabled(training):
            outputs = model(images)
            loss = criterion(outputs, targets)
            if training:
                loss.backward()
                optimizer.step()

        total_loss += loss.item() * images.size(0)
        predictions = outputs.argmax(dim=1)
        y_true.extend(targets.detach().cpu().tolist())
        y_pred.extend(predictions.detach().cpu().tolist())

    accuracy = accuracy_score(y_true, y_pred)
    precision, recall, f1, _ = precision_recall_fscore_support(
        y_true,
        y_pred,
        average="macro",
        zero_division=0,
    )
    return {
        "loss": total_loss / len(loader.dataset),
        "accuracy": float(accuracy),
        "precision_macro": float(precision),
        "recall_macro": float(recall),
        "f1_macro": float(f1),
        "y_true": y_true,
        "y_pred": y_pred,
    }


def train_phase(
    phase_name,
    model,
    loaders,
    criterion,
    device,
    epochs,
    learning_rate,
    history,
    best_state,
    patience,
) -> None:
    trainable = [parameter for parameter in model.parameters() if parameter.requires_grad]
    optimizer = torch.optim.AdamW(trainable, lr=learning_rate, weight_decay=1e-4)
    scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
        optimizer, mode="max", factor=0.35, patience=1, min_lr=1e-6
    )
    epochs_without_improvement = 0

    for epoch in range(1, epochs + 1):
        started = time.time()
        train_metrics = run_epoch(model, loaders["train"], criterion, device, optimizer)
        validation_metrics = run_epoch(model, loaders["validation"], criterion, device)
        scheduler.step(validation_metrics["f1_macro"])

        entry = {
            "phase": phase_name,
            "epoch": epoch,
            "learning_rate": optimizer.param_groups[0]["lr"],
            "elapsed_seconds": round(time.time() - started, 2),
            "train": {key: value for key, value in train_metrics.items() if not key.startswith("y_")},
            "validation": {
                key: value for key, value in validation_metrics.items() if not key.startswith("y_")
            },
        }
        history.append(entry)
        HISTORY_PATH.write_text(json.dumps(history, indent=2), encoding="utf-8")
        print(
            f"[{phase_name}] epoch {epoch}/{epochs} | "
            f"train loss={train_metrics['loss']:.4f} acc={train_metrics['accuracy']:.4f} "
            f"| val loss={validation_metrics['loss']:.4f} "
            f"acc={validation_metrics['accuracy']:.4f} "
            f"macro_f1={validation_metrics['f1_macro']:.4f} "
            f"| {entry['elapsed_seconds']:.1f}s",
            flush=True,
        )

        if validation_metrics["f1_macro"] > best_state["f1"]:
            best_state.update(
                {"f1": validation_metrics["f1_macro"], "phase": phase_name, "epoch": epoch}
            )
            torch.save(model.state_dict(), CHECKPOINT_PATH)
            epochs_without_improvement = 0
            print(f"Saved new best checkpoint: macro_f1={best_state['f1']:.4f}", flush=True)
        else:
            epochs_without_improvement += 1
            if epochs_without_improvement >= patience:
                print(f"Early stopping {phase_name} after {epoch} epochs.", flush=True)
                break


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--head-epochs", type=int, default=6)
    parser.add_argument("--finetune-epochs", type=int, default=3)
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--patience", type=int, default=3)
    parser.add_argument(
        "--eval-only",
        action="store_true",
        help="Run evaluation directly on the test set using existing best checkpoint",
    )
    args = parser.parse_args()

    seed_everything()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(min(12, os.cpu_count() or 1))
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    print("=== Complete PlantVillage 15-class training ===", flush=True)
    print(f"Device: {device}", flush=True)
    print("Hashing, deduplicating, and creating a fixed 70/15/15 split...", flush=True)
    splits, split_summary = build_split()
    print(json.dumps(split_summary, indent=2), flush=True)

    loaders = make_loaders(splits, args.batch_size, args.workers)
    model = build_efficientnet_b0(num_classes=len(CLASS_NAMES), pretrained=not args.eval_only).to(device)
    criterion = nn.CrossEntropyLoss(
        weight=class_weights(splits["train"], device),
        label_smoothing=0.05,
    )
    history: list[dict] = []
    best_state = {"f1": -1.0, "phase": None, "epoch": None}

    if args.eval_only:
        if not CHECKPOINT_PATH.exists():
            raise FileNotFoundError(f"Checkpoint not found at {CHECKPOINT_PATH}")
        print(f"Loading best checkpoint from {CHECKPOINT_PATH} for untouched test evaluation...", flush=True)
        if HISTORY_PATH.exists():
            try:
                history = json.loads(HISTORY_PATH.read_text(encoding="utf-8"))
                best_entry = max(history, key=lambda x: x["validation"]["f1_macro"])
                best_state = {
                    "f1": best_entry["validation"]["f1_macro"],
                    "phase": best_entry["phase"],
                    "epoch": best_entry["epoch"],
                }
            except Exception as e:
                print(f"Warning: could not parse history: {e}", flush=True)
    else:
        for parameter in model.features.parameters():
            parameter.requires_grad = False
        train_phase(
            "classifier_head",
            model,
            loaders,
            criterion,
            device,
            args.head_epochs,
            1e-3,
            history,
            best_state,
            args.patience,
        )

        model.load_state_dict(torch.load(CHECKPOINT_PATH, map_location=device))
        for parameter in model.features[-2:].parameters():
            parameter.requires_grad = True
        train_phase(
            "top_backbone_finetune",
            model,
            loaders,
            criterion,
            device,
            args.finetune_epochs,
            8e-5,
            history,
            best_state,
            args.patience,
        )

    model.load_state_dict(torch.load(CHECKPOINT_PATH, map_location=device))
    test_metrics = run_epoch(model, loaders["test"], criterion, device)
    report = classification_report(
        test_metrics["y_true"],
        test_metrics["y_pred"],
        labels=list(range(len(CLASS_NAMES))),
        target_names=CLASS_NAMES,
        output_dict=True,
        zero_division=0,
    )
    matrix = confusion_matrix(
        test_metrics["y_true"],
        test_metrics["y_pred"],
        labels=list(range(len(CLASS_NAMES))),
    )
    final_metrics = {
        "dataset": split_summary,
        "best_validation": best_state,
        "test": {key: value for key, value in test_metrics.items() if not key.startswith("y_")},
        "classification_report": report,
        "confusion_matrix": matrix.tolist(),
    }
    METRICS_PATH.write_text(json.dumps(final_metrics, indent=2), encoding="utf-8")
    METADATA_PATH.write_text(
        json.dumps(
            {
                "architecture": "EfficientNet-B0",
                "checkpoint": CHECKPOINT_PATH.name,
                "class_names": CLASS_NAMES,
                "image_size": [224, 224],
                "normalization_mean": [0.485, 0.456, 0.406],
                "normalization_std": [0.229, 0.224, 0.225],
                "split_manifest": SPLIT_PATH.name,
                "evaluation_metrics": METRICS_PATH.name,
                "best_validation": best_state,
                "test_accuracy": test_metrics["accuracy"],
                "test_macro_f1": test_metrics["f1_macro"],
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    print("=== Final untouched test result ===", flush=True)
    print(
        f"accuracy={test_metrics['accuracy']:.4f} "
        f"macro_precision={test_metrics['precision_macro']:.4f} "
        f"macro_recall={test_metrics['recall_macro']:.4f} "
        f"macro_f1={test_metrics['f1_macro']:.4f}",
        flush=True,
    )
    print(f"Checkpoint: {CHECKPOINT_PATH}", flush=True)
    print(f"Metrics: {METRICS_PATH}", flush=True)


if __name__ == "__main__":
    main()
