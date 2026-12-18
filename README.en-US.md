[繁體中文（台灣）](README.md) · **English (US)** · [日本語](README.ja-JP.md)

# Vi-REW｜JC.WAAKU

Reverse a video or play it forward and backward.

The app follows your system display language. It supports Traditional Chinese (Taiwan), US English, and Japanese. Other languages default to English.

![Vi-REW](docs/vi-banner.svg)

[Download the source code](https://github.com/baphont/Vi-REW/archive/refs/heads/main.zip)

> [!NOTE]
> **The EXE takes longer to start the first time.** On first launch and after each update, the app extracts the required components to `%LOCALAPPDATA%\JC.WORK\Runtime`. Later launches reuse those local files without extracting them again.
> The first launch can take over ten seconds while the video components are extracted.
>
> The single-file Windows x64 EXE runs without a separate installation of Python or FreeCAD. Only follow the Python and dependency setup instructions below if you run from source.

## Window controls

Drag the empty space at the top to move the window. Double-click there to maximize or restore it, or right-click for the window menu. Use × to close the app and the buttons at the bottom left to change themes.

| Dark · Original | Light · Hojicha |
| --- | --- |
| ![Vi-REW dark](docs/en-US/preview-dark.png) | ![Vi-REW light](docs/en-US/preview-light.png) |
| ![Vi-REW Pro dark](docs/en-US/vi-rew-pro-dark.png) | ![Vi-REW Pro light](docs/en-US/vi-rew-pro-light.png) |

## Choose a version

| Script | Use it for |
| --- | --- |
| [Vi-REW.py](Vi-REW.py) | Reverse an entire clip, with or without the original at the beginning. |
| [Vi-REW-Pro.py](Vi-REW-Pro.py) | Preview the clip and mark start and end frames to process only a section. |

## Reverse or Boomerang

Drop a clip into the window or select a file. Choose whether to include the original, then export. In Pro, trim camera shake at the beginning or a pause at the end before you export. The result is saved next to the source.

If the camera moves from a wide shot to a close-up of a flower, the two options produce these results.

| Mode | Playback | Output |
| --- | --- | --- |
| Reverse only | Close-up to wide shot | `flower_REW.mp4` |
| Boomerang | Wide shot to close-up and back | `flower_boomerang.mp4` |

Start with clips under 30 seconds. A dedicated editor may be more efficient for longer videos.

## Encoding

The standard edition detects hardware encoders. The author has not tested AMD or Intel GPUs. When reporting a crash, include the GPU model and error message. Pro encodes on the CPU and uses OpenCV for previews.

## Run from source

The original project recommends Python 3.8 or later. Use a virtual environment. Both versions use the `moviepy.editor` API from MoviePy 1.x.

```bash
python -m pip install -r requirements.txt "moviepy==1.0.3"
```

Run `python Vi-REW.py` or `python Vi-REW-Pro.py`.

To install dependencies manually, run both commands in order.

```bash
python -m pip install "PySide6>=6.5.0" "moviepy==1.0.3" "imageio-ffmpeg>=0.4.7"
python -m pip install "proglog>=0.1.10" "opencv-python>=4.7.0" "numpy>=1.21.0"
```

If FFmpeg reports an error, check whether the current environment provides the selected encoder.

[Tori Kira · More tools](https://link.jc-factory.net/)

To build a Windows x64 EXE, install the dependencies above and run

```powershell
python -m pip install "pyinstaller>=6,<7" Pillow
python build.py
```
