# Vi-REW and Vi-REW Pro | Reverse and join videos

Vi-REW reverses a full video and can append the reversed clip to the original. The motion returns to its starting point so the video can loop as an animated background. Vi-REW Pro lets you set the start and end frame by frame and apply either effect to just that section.

[繁體中文（台灣）](README.md) · **English (US)** · [日本語](README.ja-JP.md)

![Vi-REW](docs/vi-banner.svg)

## Windows x64 downloads

v1.2.4　·　[Vi-REW.exe](https://github.com/baphont/Vi-REW/releases/download/v1.2.4/Vi-REW.exe)　·　[Vi-REW.Pro.exe](https://github.com/baphont/Vi-REW/releases/download/v1.2.4/Vi-REW.Pro.exe)

## Choose the range

- **Vi-REW** · Click **Choose file** or drop a video into the window, then click **Reverse video**. The standard version has no range controls. For videos longer than 0.1 seconds, it trims the final 0.05 seconds before processing.
- **Vi-REW Pro** · Click **Open file**. Use the arrow buttons to step through the preview. Click **Set start**, advance to the end of the segment, click **Set end**, then **Export**.

## Playback and filenames

Both versions save the MP4 next to the source video. Move any previous output with the same name before exporting again to avoid overwriting it.

- Reverse playback alone produces a filename ending in `_REW.mp4`.
- Select **Boomerang** to play forward and then backward. The filename ends in `_boomerang.mp4`. Pro uses the selected range for both directions.

## Encoding and limits

Start with a clip of 30 seconds or less. The standard version detects hardware encoders. AMD and Intel GPUs have not been tested on physical hardware. The Pro version in this repository encodes on the CPU and uses OpenCV for previews.

## Window controls and previews

At startup, the app uses your Windows display language. It supports Traditional Chinese, English and Japanese. Other languages default to English.

Drag the top bar to move the window, double-click to maximize or restore it, or right-click for the window menu. Click × to close. Switch themes at the bottom left.

| Dark | Light · Hojicha |
| --- | --- |
| ![Vi-REW dark](docs/en-US/preview-dark.png) | ![Vi-REW light](docs/en-US/preview-light.png) |
| ![Vi-REW Pro dark](docs/en-US/vi-rew-pro-dark.png) | ![Vi-REW Pro light](docs/en-US/vi-rew-pro-light.png) |

## First launch on Windows

Open the Windows x64 EXE directly. It includes Python. The first launch after each download or update can take a moment while the app unpacks its files to `%LOCALAPPDATA%\JC.WORK\Runtime`. Later launches reuse those files. Unpacking the video components can take more than ten seconds.

## Interface font

[WAAKU Fold](fonts/README.md) SemiBold 600 is bundled with the app. It works offline without a separate font installation. Keep the copyright notice and [SIL OFL 1.1 license](fonts/OFL.txt) with the font when redistributing it.

## Run from source

[Download source ZIP](https://github.com/baphont/Vi-REW/archive/refs/heads/main.zip)

The ZIP contains source files. Extract it, open PowerShell in the project folder and use Python 3.11 to install the dependencies.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt "moviepy==1.0.3"
```

Vi-REW · `.\.venv\Scripts\python.exe Vi-REW.py`

Vi-REW Pro · `.\.venv\Scripts\python.exe Vi-REW-Pro.py`

Both versions use MoviePy 1.x. If FFmpeg reports an error, check that your build supports the selected encoder.

## Build the Windows x64 EXE

```powershell
.\.venv\Scripts\python.exe -m pip install "pyinstaller>=6,<7" Pillow
.\.venv\Scripts\python.exe build.py
```

[Tori Kira · JC.WAAKU](https://link.jc-factory.net/)
