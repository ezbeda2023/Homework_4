from pathlib import Path

import numpy as np
from image_blur import image_load, image_save, img_blur


def img_miniature(img, levels=(23, 13, 5, 0, 7, 17, 31)):
    levels = tuple(levels)
    if len(levels) < 3 or len(set(levels)) < 3:
        raise ValueError("Use at least three slices with different blur levels")
    if any(level < 0 or (level and level % 2 == 0) for level in levels):
        raise ValueError("Blur levels must be 0 or positive odd kernel sizes")
    if img.shape[0] < len(levels):
        raise ValueError("The image needs at least one row per slice")
    result = img.copy()
    boundaries = np.linspace(0, img.shape[0], len(levels) + 1, dtype=int)
    padding = max(levels) // 2
    padded = np.pad(img, ((padding, padding), (padding, padding), (0, 0)), mode="reflect")
    for start, stop, level in zip(boundaries, boundaries[1:], levels):
        if level <= 1:
            continue
        radius = level // 2
        top = start + padding - radius
        bottom = stop + padding + radius
        band = padded[top:bottom]
        filtered = img_blur(band, np.ones((level, level)))
        result[start:stop] = filtered[radius:-radius, padding:padding + img.shape[1]]
    return result


def main():
    source = Path(__file__).with_name("florida-keys-800-480.jpg")
    destination = source.with_name("florida-keys-miniature.png")
    image = image_load(str(source))
    result = img_miniature(image)
    image_save(str(destination), result)


if __name__ == "__main__":
    main()
