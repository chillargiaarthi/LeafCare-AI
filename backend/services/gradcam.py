import threading
import torch
import torch.nn.functional as F
import numpy as np
import cv2

class GradCAM:
    def __init__(self, model, target_layer):
        self.model = model
        self.target_layer = target_layer
        self.gradients = None
        self.activations = None
        self._lock = threading.Lock()
        self._register_hooks()

    def _register_hooks(self):
        def forward_hook(module, input, output):
            self.activations = output

        def backward_hook(module, grad_input, grad_output):
            self.gradients = grad_output[0]

        self.target_layer.register_forward_hook(forward_hook)
        self.target_layer.register_full_backward_hook(backward_hook)

    def generate(self, input_tensor, target_class=None):
        """
        Generates Grad-CAM activation heatmap for the target class.
        Thread-safe: acquired with self._lock to protect mutable activations/gradients.
        input_tensor: (1, 3, 224, 224)
        """
        with self._lock:
            self.model.eval()
            self.model.zero_grad()

            output = self.model(input_tensor)
            if target_class is None:
                target_class = torch.argmax(output, dim=1).item()

            score = output[0, target_class]
            score.backward()

            # Global average pooling on gradients
            if self.gradients is None or self.activations is None:
                return np.zeros((224, 224), dtype=np.float32), target_class

            gradients = self.gradients.detach()
            activations = self.activations.detach()

            pooled_gradients = torch.mean(gradients, dim=[2, 3], keepdim=True)
            cam = torch.sum(pooled_gradients * activations, dim=1, keepdim=True)
            cam = F.relu(cam)

            cam = cam.squeeze().cpu().numpy()
            if np.max(cam) != np.min(cam):
                cam = (cam - np.min(cam)) / (np.max(cam) - np.min(cam) + 1e-8)
            else:
                cam = np.zeros_like(cam)

            # Clear state after generation to avoid leaks
            self.gradients = None
            self.activations = None

            return cam, target_class

    @staticmethod
    def overlay_heatmap(rgb_img, heatmap, alpha=0.55):
        """
        rgb_img: np.ndarray (H, W, 3), range [0, 255], uint8
        heatmap: np.ndarray (h, w), range [0.0, 1.0]
        """
        h, w = rgb_img.shape[:2]
        heatmap_resized = cv2.resize(heatmap, (w, h))
        heatmap_uint8 = np.uint8(255 * heatmap_resized)
        
        # Apply Jet colormap (standard in Grad-CAM literature)
        color_map = cv2.applyColorMap(heatmap_uint8, cv2.COLORMAP_JET)
        color_map = cv2.cvtColor(color_map, cv2.COLOR_BGR2RGB)
        
        overlay = np.float32(color_map) * alpha + np.float32(rgb_img) * (1 - alpha)
        overlay = np.clip(overlay, 0, 255).astype(np.uint8)
        return overlay
