"""Measure hard-exudate coverage in IDRiD segmentation training images 01–04."""

import argparse
import csv
import sys
from decimal import Decimal
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from PIL import Image
from scipy import ndimage


def read_training_image(archive, filename):
    paths = [
        name for name in archive.namelist()
        if "/a. Training Set/" in name and name.endswith("/" + filename)
        and not name.startswith("__MACOSX/")
    ]
    if len(paths) != 1:
        raise ValueError(f"Expected one training file named {filename}, found {len(paths)}")
    with Image.open(BytesIO(archive.read(paths[0]))) as image:
        return image.copy()


def retinal_field(red_channel, threshold):
    components, count = ndimage.label(red_channel > threshold, structure=np.ones((3, 3)))
    if count == 0:
        raise ValueError("No retinal field found at this threshold")
    sizes = np.bincount(components.ravel())
    largest = 1 + np.argmax(sizes[1:])
    return ndimage.binary_fill_holes(components == largest)


def measure(archive, image_id, threshold):
    photo = read_training_image(archive, image_id + ".jpg").convert("RGB")
    mask = read_training_image(archive, image_id + "_EX.tif")
    pixels = np.asarray(mask)
    if pixels.ndim != 2 or mask.size != photo.size or not np.isin(pixels, [0, 1]).all():
        raise ValueError(f"{image_id}: expected an aligned, indexed 0/1 hard-exudate mask")

    marked = pixels == 1
    field = retinal_field(np.asarray(photo)[:, :, 0], threshold)
    if np.any(marked & ~field):
        raise ValueError(f"{image_id}: marked pixels fall outside the estimated field")
    area = int(marked.sum())
    field_area = int(field.sum())
    coverage = Decimal(100) * area / field_area
    return image_id, area, field_area, format(coverage, ".6f")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="IDRiD A_Segmentation.zip")
    parser.add_argument("--red-threshold", type=int, default=20,
                        help="minimum red intensity, exclusive (default: 20)")
    parser.add_argument("--output", type=Path, help="write CSV here (default: stdout)")
    args = parser.parse_args()
    if not 0 <= args.red_threshold <= 254:
        parser.error("--red-threshold must be between 0 and 254")

    with ZipFile(args.archive) as archive:
        rows = [measure(archive, f"IDRiD_{n:02}", args.red_threshold) for n in range(1, 5)]
    header = ("image", "hard_exudate_pixels", "retinal_field_pixels", "coverage_percent")
    if args.output:
        with args.output.open("w", encoding="utf-8", newline="") as output:
            csv.writer(output).writerows([header, *rows])
    else:
        csv.writer(sys.stdout, lineterminator="\n").writerows([header, *rows])


if __name__ == "__main__":
    main()
