import functools
import operator
import random

import numpy as np
from PIL import Image

from image_encrypt.ciphers.base import BaseImageCipher, ImageArray
from image_encrypt.exceptions import ImageCountError


class ChanCipher(BaseImageCipher):
    def validate_odd(self, images: list[Image.Image]) -> None:
        self.validate_count(images, 3)
        if len(images) % 2 == 0:
            raise ImageCountError(f"ChanCipher requires an odd number of images, but got {len(images)}")

    def get_image_key(self, image: ImageArray) -> ImageArray:
        key_pixels: set[tuple[int, int]] = set()

        def get_key_pixels(x, y) -> int:
            key_pixels.add((x, y))
            return int(image[x, y])

        random.seed(get_key_pixels(self.HEIGHT // 2, self.WIDTH // 2))
        random.seed(
            int.from_bytes(
                bytes(get_key_pixels(random.randint(0, self.HEIGHT - 1), random.randint(0, self.WIDTH - 1)) for _ in range(8)),
                byteorder="little",
            )
        )
        image_key = np.array([[random.randint(0, 255) for _ in range(self.WIDTH)] for _ in range(self.HEIGHT)], dtype=np.uint8)
        for x, y in key_pixels:
            image_key[x, y] = 0

        return image_key

    def encrypt(self, images: list[Image.Image]) -> list[ImageArray]:
        self.validate_odd(images)
        plain_images = [self.preprocessing_image(image) for image in images]

        cipher_images = [None] * len(plain_images)
        offset, center = 0, (len(plain_images) - 1) // 2
        cipher_images[center] = functools.reduce(operator.xor, plain_images) ^ self.get_image_key(plain_images[0])
        while offset < center:
            offset += 1
            cipher_images[center - offset] = cipher_images[center - offset + 1] ^ plain_images[center - offset + 1]
            cipher_images[center + offset] = cipher_images[center + offset - 1] ^ plain_images[center + offset]
        return cipher_images

    def decrypt(self, images: list[Image.Image]) -> list[ImageArray]:
        self.validate_odd(images)
        cipher_images = [self.preprocessing_image(image) for image in images]

        plain_images = [cipher_images[0] ^ cipher_images[-1] ^ cipher_images[(len(cipher_images) - 1) // 2]]
        for idx in range(1, len(cipher_images)):
            plain_images.append(cipher_images[idx - 1] ^ cipher_images[idx])
        plain_images[0] ^= self.get_image_key(plain_images[0])
        return plain_images
