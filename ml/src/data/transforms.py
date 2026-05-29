"""Image/video preprocessing and augmentation pipelines."""


def train_transforms(image_size: int = 224):
    """Augmentations for training (resize, flip, normalize). TODO: implement."""
    raise NotImplementedError


def eval_transforms(image_size: int = 224):
    """Deterministic preprocessing for validation/inference. TODO: implement."""
    raise NotImplementedError
