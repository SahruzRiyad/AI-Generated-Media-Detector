"""Bridges FastAPI routes to the ML inference code in ml/src/inference.

The Detector is loaded once at startup and reused across requests.
"""

from app.core.config import settings
from app.schemas.detection import DetectionResult

# from ml.src.inference.predict import Detector   # wire up once ml is installed/on path


def detect_image(file_path: str) -> DetectionResult:
    # TODO: run image Detector, build DetectionResult with explanation overlay.
    raise NotImplementedError


def detect_video(file_path: str) -> DetectionResult:
    # TODO: run video Detector, build DetectionResult with per-frame explanation.
    raise NotImplementedError
