import torch
import torch.nn as nn
from torchvision.models import efficientnet_b0, EfficientNet_B0_Weights

# 15 Classes in exact alphabetical order standard
CLASS_NAMES = [
    "Pepper,_bell___Bacterial_spot",
    "Pepper,_bell___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites Two-spotted_spider_mite",
    "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy"
]

def build_efficientnet_b0(num_classes=15, pretrained=True):
    """
    Constructs an EfficientNet-B0 backbone with pretrained ImageNet weights
    and customized classification head for the 15-class task.
    """
    weights = EfficientNet_B0_Weights.DEFAULT if pretrained else None
    model = efficientnet_b0(weights=weights)
    
    # Replace the default 1000-class classifier head
    in_features = model.classifier[1].in_features
    model.classifier = nn.Sequential(
        nn.Dropout(p=0.2, inplace=True),
        nn.Linear(in_features, num_classes)
    )
    return model

if __name__ == "__main__":
    net = build_efficientnet_b0(num_classes=15, pretrained=False)
    x = torch.randn(2, 3, 224, 224)
    out = net(x)
    print(f"EfficientNet-B0 output shape: {out.shape}")
