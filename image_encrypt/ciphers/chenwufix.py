from PIL import Image

from image_encrypt.ciphers.base import BaseImageCipher, ImageArray


class ChenWuFixCipher(BaseImageCipher):
    def encrypt(self, images: list[Image.Image]) -> list[ImageArray]:
        self.validate_count(images, 2)
        plain_images = [self.preprocessing_image(image) for image in images]

        key = self.get_random_key()
        cipher_images = [key, plain_images[1] ^ key]
        for idx in range(2, len(plain_images)):
            cipher_images.append(plain_images[idx - 1] ^ plain_images[idx] ^ key)
        cipher_images.append(plain_images[0] ^ plain_images[-1] ^ key)
        return cipher_images

    def decrypt(self, images: list[Image.Image]) -> list[ImageArray]:
        self.validate_count(images, 2)
        cipher_images = [self.preprocessing_image(image) for image in images]

        key = cipher_images[0]
        plain_images = [key, cipher_images[1] ^ key]
        for idx in range(2, len(cipher_images) - 1):
            plain_images.append(key ^ cipher_images[idx] ^ plain_images[-1])
        plain_images[0] = key ^ cipher_images[-1] ^ plain_images[-1]
        return plain_images
