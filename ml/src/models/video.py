"""Deepfake video models (3D-CNN / R(2+1)D, or frame-CNN + temporal head)."""


def build_video_model(name: str = "r3d_18", pretrained: bool = True, num_classes: int = 2):
    """Return a video classifier. TODO: torchvision.models.video or custom."""
    raise NotImplementedError
