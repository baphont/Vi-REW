# Vi-REW ｜ 影片倒轉與來回循環

把一段動作倒著播，或讓它正放一次、再沿原路倒回去。適合短片特效、動態桌布和循環背景。

| 想做的效果 | Windows 版本 |
| --- | --- |
| 整段倒放，或把原片接上倒放片段 | [Vi-REW.exe 標準版](https://drive.google.com/file/d/1XHepGLBagBd83jGxiEf0-jvElWcpCOm-/view?usp=drive_link) |
| 逐幀預覽，挑出一小段再倒放 | [Vi-REW Pro.exe](https://drive.google.com/file/d/1k_4-fNjlU_9wKxdwr6xGweKdLddPHQru/view?usp=drive_link) |

兩個 Google Drive 下載連結目前都需要存取權。也可以從下方原始碼啟動。

 [作者與其他工具](https://linktr.ee/tori.kira)

## 做一段來回播放的短片

1. 將影片拖入視窗。若只想保留中間一段，請用 Pro 版拖動預覽滑桿，分別設定起點與終點。
2. 勾選 **Boomerang**，輸出「正放 → 倒放」。只需要倒放時，保持未勾選。
3. 開始輸出。結果會放在原片旁，例如 `wave_boomerang.mp4` 或 `wave_REW.mp4`。重做之前請先保留想留下的同名結果。

建議先用 30 秒內的短片。標準版會嘗試選用硬體編碼器，實際可用性取決於顯示卡和驅動程式。Pro 版使用 CPU 的 libx264。片尾精度很重要時，請先預覽輸出，標準版對長於 0.1 秒的影片會先略去末尾 0.05 秒。

## 從原始碼啟動

在獨立 Python 環境中安裝相依套件。兩個入口都使用 MoviePy 1.x 的 `moviepy.editor`，安裝時指定相容版本。

```sh
python -m pip install -r requirements.txt "moviepy==1.0.3"
```

標準版執行 `python Vi-REW.py`，Pro 版執行 `python Vi-REW-Pro.py`。

需要先找出適合接續的畫面？用 [Vi-Las](https://github.com/baphont/Vi-Las) 一次挑選多張尾幀。
