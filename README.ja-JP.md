# Vi-REW／Vi-REW Pro｜動画の逆再生と結合

Vi-REW は動画全体を逆再生したり、元の動画の後ろに逆再生した映像をつないだりできます。映像が最初の位置に戻るので、繰り返し再生できる背景動画を作れます。Vi-REW Pro では開始位置と終了位置をフレーム単位で指定し、選んだ区間だけを逆再生・結合できます。

[繁體中文（台灣）](README.md) · [English (US)](README.en-US.md) · **日本語**

![Vi-REW](docs/vi-banner.svg)

## Windows x64 版のダウンロード

v1.2.4　·　[Vi-REW.exe](https://github.com/baphont/Vi-REW/releases/download/v1.2.4/Vi-REW.exe)　·　[Vi-REW.Pro.exe](https://github.com/baphont/Vi-REW/releases/download/v1.2.4/Vi-REW.Pro.exe)

## 逆再生する範囲を選ぶ

- **Vi-REW**　「ファイルを選択」を押すか動画をドロップし、「逆再生にする」を押します。通常版では範囲を指定できません。0.1 秒を超える動画は、処理前に末尾の 0.05 秒を切り取ります。
- **Vi-REW Pro**　「ファイルを開く」を押します。プレビューの左右の矢印で 1 フレームずつ移動し、「開始位置」を押します。終わりの位置まで進めて「終了位置」を押し、「書き出す」を選びます。

## 再生順とファイル名

どちらも元の動画と同じフォルダーに MP4 を保存します。上書きを防ぐため、同名の出力ファイルは先に移動してください。

- 逆再生のみの場合、ファイル名の末尾は `_REW.mp4` です。
- ブーメランを選ぶと、順再生の後に逆再生が続きます。ファイル名の末尾は `_boomerang.mp4` です。Pro 版では選択した範囲だけを使います。

## エンコードと制限

まずは 30 秒以内の短い動画をお使いください。通常版はハードウェアエンコーダーを検出します。AMD と Intel の GPU は実機での検証が済んでいません。ここで配布している Pro 版は CPU でエンコードし、プレビューに OpenCV を使います。

## 画面と操作

起動時に Windows の表示言語に合わせて、日本語、繁体字中国語、英語のいずれかで表示します。その他の言語では英語になります。

上部の余白をドラッグすると移動、ダブルクリックすると最大化・元に戻す操作ができます。右クリックでメニューを開き、× で閉じます。左下で配色を切り替えられます。

| ダーク | ライト・ほうじ茶 |
| --- | --- |
| ![Vi-REW dark](docs/ja-JP/preview-dark.png) | ![Vi-REW light](docs/ja-JP/preview-light.png) |
| ![Vi-REW Pro dark](docs/ja-JP/vi-rew-pro-dark.png) | ![Vi-REW Pro light](docs/ja-JP/vi-rew-pro-light.png) |

## Windows 版の初回起動

Windows x64 版の EXE は Python をインストールせずに実行できます。初回と更新後の初回は `%LOCALAPPDATA%\JC.WORK\Runtime` に必要なファイルを展開するため、起動に少し時間がかかります。次回からは展開済みのファイルを使います。 動画処理用のファイルの展開に 10 秒以上かかることがあります。

## 画面のフォント

[WAAKU Fold](fonts/README.md) SemiBold 600 を同梱しています。フォントのインストールや起動時のダウンロードは不要です。フォントを再配布する際は著作権表示と [SIL OFL 1.1](fonts/OFL.txt) のライセンス文書を同梱してください。

## ソースコードから起動する

[ソースコードをダウンロード（ZIP）](https://github.com/baphont/Vi-REW/archive/refs/heads/main.zip)

ZIP にはソースコードが入っています。展開したフォルダーで PowerShell を開き、Python 3.11 で必要なパッケージをインストールします。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt "moviepy==1.0.3"
```

Vi-REW · `.\.venv\Scripts\python.exe Vi-REW.py`

Vi-REW Pro · `.\.venv\Scripts\python.exe Vi-REW-Pro.py`

どちらも MoviePy 1.x を使います。FFmpeg エラーが出た場合は、選択したエンコーダーに対応しているか確認してください。

## Windows x64 版のビルド

```powershell
.\.venv\Scripts\python.exe -m pip install "pyinstaller>=6,<7" Pillow
.\.venv\Scripts\python.exe build.py
```

[Tori Kira · JC.WAAKU](https://link.jc-factory.net/)
