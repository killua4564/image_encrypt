import argparse
import shutil
from pathlib import Path

from PIL import Image

from image_encrypt.ciphers import CipherType
from image_encrypt.exceptions import ImageCipherError


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument("-c", "--cipher", default="chenwu", help="choose your cipher")
    parser.add_argument("-i", "--input", default="plain", help="your input image folder")
    parser.add_argument("-o", "--output", default="encrypt", help="your output image folder")
    parser.add_argument("-d", "--decrypt", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)

    try:
        image_cipher = CipherType[args.cipher].value
    except KeyError:
        print(f"Error: unknown cipher '{args.cipher}', choose from {[cipher.name for cipher in CipherType]}")
        return

    input_dir = Path(args.input)
    if not input_dir.is_dir():
        print(f"Error: input folder '{args.input}' does not exist")
        return

    try:
        images = [Image.open(path) for path in sorted(input_dir.glob("*.png"))]
        results = image_cipher().decrypt(images) if args.decrypt else image_cipher().encrypt(images)
    except ImageCipherError as error:
        print(f"Error: {error}")
        return
    except OSError as error:
        print(f"Error: cannot read input images - {error}")
        return

    output_dir = Path(args.output)
    if output_dir.exists():
        shutil.rmtree(output_dir)

    output_dir.mkdir()
    for idx, image in enumerate(results):
        Image.fromarray(image).save(output_dir / f"{idx}.png", "PNG")
