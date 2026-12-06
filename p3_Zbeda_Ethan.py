from itertools import cycle
from pathlib import Path

import matplotlib.animation as animation
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


def image_load(filename):
    with Image.open(filename) as image:
        return np.array(image.convert("RGB"))


def convert_bw(img):
    averages = img.mean(axis=2, keepdims=True).astype(np.uint8)
    return np.broadcast_to(averages, img.shape).copy()


def image_gen(filename, steps=30):
    if steps < 2:
        raise ValueError("steps must be at least 2")
    color = image_load(filename)
    grayscale = convert_bw(color)
    fade = np.linspace(0, 1, steps)
    weights = np.concatenate((fade, fade[-2:0:-1]))
    for weight in cycle(weights):
        blend = color * (1 - weight) + grayscale * weight
        yield np.rint(blend).astype(np.uint8)


def main():
    filename = Path(__file__).with_name("florida-keys-800-480.jpg")
    frames = image_gen(filename)
    figure, axes = plt.subplots()
    artist = axes.imshow(next(frames), interpolation="none", animated=True)
    axes.set_title("Color to grayscale")
    axes.set_axis_off()

    def update(frame):
        artist.set_array(frame)
        return (artist,)

    transition = animation.FuncAnimation(
        figure, update, frames=frames, interval=60, blit=True,
        repeat=False, cache_frame_data=False,
    )
    plt.show()
    return transition


if __name__ == "__main__":
    main()
