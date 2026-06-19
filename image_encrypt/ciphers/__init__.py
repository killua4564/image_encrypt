import enum

from image_encrypt.ciphers.chan import ChanCipher
from image_encrypt.ciphers.chenwu import ChenWuCipher
from image_encrypt.ciphers.chenwufix import ChenWuFixCipher


class CipherType(enum.Enum):
    chan = ChanCipher
    chenwu = ChenWuCipher
    chenwufix = ChenWuFixCipher


__all__ = ["CipherType"]
