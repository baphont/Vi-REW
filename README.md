**繁體中文（台灣）** · [English (US)](README.en-US.md) · [日本語](README.ja-JP.md)

# Vi-REW｜JC.WAAKU

影片倒轉與正反串接

啟動時會依系統的顯示語言選用繁體中文（台灣）、美式英文或日文，其他語言使用英文。

![Vi-REW 影片倒轉與正反串接](docs/vi-banner.svg)

Vi-REW 可以倒放整支影片，也能把倒放的片段接在原片後面，讓畫面沿著原來的動作回到第一幀。

> [!NOTE]
> **EXE 版首次執行會比較緩慢。** 第一次開啟或更新版本後首次啟動時，程式會將必要元件解壓到 `%LOCALAPPDATA%\JC.WORK\Runtime`。之後會直接使用本機已解壓的元件，不必每次重新解壓。
> 倒放版包含影音編碼元件，第一次開啟可能需要十多秒。
>
> Windows x64 單檔 EXE 可直接執行，無需另裝 Python 或 FreeCAD。從原始碼執行時，才需要依下方說明安裝 Python 和相依套件。

## 無標題列介面

拖曳頂端空白處移動視窗，雙擊可最大化或還原。右鍵開啟視窗選單，按右上角 × 關閉。左下角可切換配色。

| 深色 · 原配色 | 淺色 · 焙茶 |
| --- | --- |
| ![Vi-REW dark](docs/preview-dark.png) | ![Vi-REW light](docs/preview-light.png) |
| ![Vi-REW Pro dark](docs/vi-rew-pro-dark.png) | ![Vi-REW Pro light](docs/vi-rew-pro-light.png) |

## 選擇版本

| 啟動檔 | 適合怎麼用 |
| --- | --- |
| [Vi-REW.py](Vi-REW.py) | 拖入整支影片，直接倒放或串接原片。 |
| [Vi-REW-Pro.py](Vi-REW-Pro.py) | 先預覽畫面，按幀設定起點和終點，只處理想要的片段。 |

[下載 Vi-REW 原始碼](https://github.com/baphont/Vi-REW/archive/refs/heads/main.zip)

## 同一支短片，兩種播放方式

假設鏡頭從遠景慢慢推到近景，最後停在一朵花上。

| 選項 | 播放效果 | 輸出檔名 |
| --- | --- | --- |
| 只倒轉 | 從花朵近景退回遠景 | `flower_REW.mp4` |
| 勾選 Boomerang | 遠景 → 花朵近景 → 遠景，適合反覆播放 | `flower_boomerang.mp4` |

拖入影片或按選檔按鈕，決定是否串接原片，再開始輸出。使用 Pro 版時，可以先把開頭晃動、片尾停頓的部分排除。成品會放在原片旁。

> [!TIP]
> 建議使用 **30 秒以內**的短片。較長的影片交給專業剪輯軟體處理，通常更有效率。

## GPU 加速與相容性

標準版會偵測硬體編碼器。作者尚未在 AMD 和 Intel 顯示卡上實測，若遇到閃退，歡迎附上顯示卡型號與錯誤訊息回報。Pro 版的原始碼採用 CPU 編碼，影片預覽需要 OpenCV。

<details>
<summary><strong>用 Python 執行 · 標準版與 Pro 版</strong></summary>

原專案建議 Python 3.8 以上。請在獨立虛擬環境中安裝套件。兩版都使用 MoviePy 1.x 的 `moviepy.editor` 介面。

```bash
python -m pip install -r requirements.txt "moviepy==1.0.3"
```

| 版本 | 啟動指令 |
| --- | --- |
| 標準版 | `python Vi-REW.py` |
| Pro 版 | `python Vi-REW-Pro.py` |

若需手動安裝套件，請依序執行下列指令。

```bash
python -m pip install "PySide6>=6.5.0" "moviepy==1.0.3" "imageio-ffmpeg>=0.4.7"
python -m pip install "proglog>=0.1.10" "opencv-python>=4.7.0" "numpy>=1.21.0"
```

若出現 FFmpeg 錯誤，請檢查目前環境是否提供所選的影片編碼器。

</details>

---

[**Tori Kira** · 作者與其他工具 ↗](https://link.jc-factory.net/)

在 Windows x64 從原始碼打包，先安裝上述相依套件，再執行

```powershell
python -m pip install "pyinstaller>=6,<7" Pillow
python build.py
```
