from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    environment: str = "development"

    # Supabase
    supabase_url: str = ""
    supabase_key: str = ""

    # Models
    model_dir: str = "../ml/checkpoints"
    image_model: str = "resnet50"
    video_model: str = "r3d_18"
    device: str = "cpu"

    # Uploads
    upload_dir: str = "uploads"
    max_upload_mb: int = 50

    # CORS
    allowed_origins: list[str] = ["http://localhost:3000"]

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
