"""Inference API shared by scripts and the FastAPI backend.

Loads a trained checkpoint and returns label + confidence (+ optional explanation).
Keep this dependency-light so the backend can import it directly.
"""

from dataclasses import dataclass


@dataclass
class Prediction:
    label: str            # "real" | "ai-generated"
    confidence: float     # 0..1
    model_name: str
    explanation_path: str | None = None


class Detector:
    """Wraps a loaded model for single-image / single-video prediction."""

    def __init__(self, checkpoint_path: str, model_name: str, device: str = "cpu"):
        self.checkpoint_path = checkpoint_path
        self.model_name = model_name
        self.device = device
        # TODO: build model via models.registry.build_model and load weights.

    def predict_image(self, image_path: str, explain: bool = True) -> Prediction:
        raise NotImplementedError

    def predict_video(self, video_path: str, explain: bool = True) -> Prediction:
        raise NotImplementedError
