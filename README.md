# Vi-REW／Vi-REW Pro｜影片倒轉與合併

Vi-REW 可以倒轉整支影片，也能把倒放片段接在原片後面，讓畫面回到起點，做成首尾連續的動態背景。Vi-REW Pro 可以逐幀設定起點和終點，只倒轉或合併選定的片段。

**繁體中文（台灣）** · [English (US)](README.en-US.md) · [日本語](README.ja-JP.md)

![Vi-REW 影片倒轉與正反串接](docs/vi-banner.svg)

## Windows x64 下載

v1.2.3　·　[Vi-REW.exe](https://github.com/baphont/Vi-REW/releases/download/v1.2.3/Vi-REW.exe)　·　[Vi-REW.Pro.exe](https://github.com/baphont/Vi-REW/releases/download/v1.2.3/Vi-REW.Pro.exe)

## 選擇倒放範圍

- **Vi-REW**　按「選擇檔案」或拖入影片，再按「開始倒轉」。標準版沒有選段功能。影片長度超過 0.1 秒時，程式會先略過最後 0.05 秒。
- **Vi-REW Pro**　按「開啟檔案」，在預覽中用左右箭頭逐幀移動。先按「設定起點」，移到結束位置再按「設定終點」，最後按「開始輸出」。

## 播放順序與檔名

兩版都把 MP4 存在原影片旁。輸出前請先移走同名成品，以免覆蓋。

- 只倒放，檔名結尾為 `_REW.mp4`。
- 勾選 Boomerang，程式會先正放再倒放，檔名結尾為 `_boomerang.mp4`。Pro 版只串接選定的片段。

## 編碼與限制

建議先用 30 秒以內的短片。標準版會偵測硬體編碼器，AMD 和 Intel 顯示卡尚未實機驗證。此處的 Pro 版使用 CPU 編碼，預覽需要 OpenCV。

## 介面與預覽

介面會在啟動時跟隨 Windows 顯示語言。支援繁體中文、英文和日文，其他語言顯示英文。

拖曳視窗頂端的空白處可移動視窗，雙擊可放大或還原。按右鍵開啟視窗選單，按 × 關閉。左下角可切換深淺色。

| 深色 | 焙茶淺色 |
| --- | --- |
| ![Vi-REW dark](docs/preview-dark.png) | ![Vi-REW light](docs/preview-light.png) |
| ![Vi-REW Pro dark](docs/vi-rew-pro-dark.png) | ![Vi-REW Pro light](docs/vi-rew-pro-light.png) |

## Windows 執行檔與首次啟動

Windows x64 的單檔 EXE 可直接開啟，免裝 Python。首次啟動或更新後第一次開啟時，程式會把元件解壓到 `%LOCALAPPDATA%\JC.WORK\Runtime`，需要稍等。之後會沿用已解壓的元件。 首次解壓影音元件可能需要十多秒。

## 介面字型

內建 [WAAKU Fold 方折體](fonts/README.md) SemiBold 600，免安裝，啟動時不需連網下載字型。字型採 [SIL OFL 1.1](fonts/OFL.txt) 授權，散布時請保留版權與授權文件。

## 下載與執行原始碼

[下載原始碼 ZIP](https://github.com/baphont/Vi-REW/archive/refs/heads/main.zip)

ZIP 內是原始碼。解壓後在專案資料夾開啟 PowerShell，用 Python 3.11 安裝套件。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt "moviepy==1.0.3"
```

Vi-REW · `.\.venv\Scripts\python.exe Vi-REW.py`

Vi-REW Pro · `.\.venv\Scripts\python.exe Vi-REW-Pro.py`

兩版都用 MoviePy 1.x。出現 FFmpeg 錯誤時，請確認環境支援所選的編碼器。

## 自行打包 Windows x64 版

```powershell
.\.venv\Scripts\python.exe -m pip install "pyinstaller>=6,<7" Pillow
.\.venv\Scripts\python.exe build.py
```

[Tori Kira · JC.WAAKU](https://link.jc-factory.net/)
