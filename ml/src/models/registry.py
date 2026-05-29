"""Single entry point to build any model by name, used by training and inference."""

from .cnn import build_cnn
from .vit import build_vit
from .video import build_video_model


def build_model(name: str, pretrained: bool = True, num_classes: int = 2):
    if name.startswith("vit"):
        return build_vit(name, pretrained, num_classes)
    if name in {"r3d_18", "mc3_18", "r2plus1d_18", "video_r3d"}:
        return build_video_model(name, pretrained, num_classes)
    return build_cnn(name, pretrained, num_classes)
