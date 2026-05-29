from pydantic import BaseModel


class DetectionResult(BaseModel):
    label: str                      # "real" | "ai-generated"
    confidence: float               # 0..1
    media_type: str                 # "image" | "video"
    model_name: str
    explanation_url: str | None = None   # URL to Grad-CAM / heatmap overlay
