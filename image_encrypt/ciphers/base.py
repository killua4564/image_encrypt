import abc
import os

import numpy as np
from PIL import Image

from image_encrypt.exceptions import ImageCountError, ImageSizeError

ImageArray = np.typing.NDArray[np.uint8]


class BaseImageCipher(abc.ABC):
    HEIGHT: int = 512
    WIDTH: int = 512

    def validate_count(self, images: list[Image.Image], minimum: int) -> None:
        if len(images) < minimum:
            raise ImageCountError(f"At least {minimum} images are required, but got {len(images)}")

    def preprocessing_image(self, image: Image.Image) -> ImageArray:
        data = np.array(image)

        if data.ndim > 2:
            data = np.squeeze(data[:, :, 0])

        if data.shape != (self.HEIGHT, self.WIDTH):
            raise ImageSizeError(f"Image size is {data.shape}, but ({self.HEIGHT}, {self.WIDTH}) is required")

        return data

    def get_random_key(self) -> ImageArray:
        return np.frombuffer(os.urandom(self.HEIGHT * self.WIDTH), dtype=np.uint8).reshape(self.HEIGHT, self.WIDTH)

    @abc.abstractmethod
    def encrypt(self, images: list[Image.Image]) -> list[ImageArray]:
        raise NotImplementedError

    @abc.abstractmethod
    def decrypt(self, images: list[Image.Image]) -> list[ImageArray]:
        raise NotImplementedError
