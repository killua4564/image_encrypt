class ImageCipherError(Exception):
    """Base class for all image cipher errors."""


class ImageSizeError(ImageCipherError):
    """Raised when an image is not the required size."""


class ImageCountError(ImageCipherError):
    """Raised when the number of images is invalid for the chosen cipher."""
