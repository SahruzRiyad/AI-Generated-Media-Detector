"""Explainability: Grad-CAM heatmaps (CNN) and attention rollout (ViT).

Produces the visual overlays shown next to each prediction in the UI.
"""


def gradcam_heatmap(model, image_tensor, target_layer):
    """Return a Grad-CAM heatmap overlay. TODO: implement with pytorch-grad-cam."""
    raise NotImplementedError


def attention_rollout(model, image_tensor):
    """Return a ViT attention map. TODO: implement attention rollout."""
    raise NotImplementedError
