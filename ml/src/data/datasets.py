"""Dataset loaders for real vs. AI-generated images and deepfake video frames."""


class ImageDataset:
    """Loads images labeled real (0) / ai-generated (1).

    TODO: implement with torch.utils.data.Dataset; read from data/processed,
    apply transforms from transforms.py.
    """


class VideoFrameDataset:
    """Loads sampled frames (or clips) from real / deepfake videos.

    TODO: extract frames with opencv, return clip tensors for video models.
    """
