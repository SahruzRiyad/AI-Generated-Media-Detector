from fastapi import APIRouter, File, UploadFile

from app.schemas.detection import DetectionResult

router = APIRouter(tags=["detection"])


@router.post("/detect/image", response_model=DetectionResult)
async def detect_image(file: UploadFile = File(...)):
    # TODO: save upload, call services.detection.detect_image, log to Supabase.
    raise NotImplementedError


@router.post("/detect/video", response_model=DetectionResult)
async def detect_video(file: UploadFile = File(...)):
    # TODO: save upload, call services.detection.detect_video, log to Supabase.
    raise NotImplementedError
