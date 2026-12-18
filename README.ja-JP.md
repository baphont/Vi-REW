[繁體中文（台灣）](README.md) · [English (US)](README.en-US.md) · **日本語**

# Vi-REW｜JC.WAAKU

動画の逆再生と往復再生

起動時にシステムの表示言語に合わせて、日本語、繁体字中国語（台湾）、英語（米国）のいずれかで表示します。その他の言語では英語で表示します。

![Vi-REW](docs/vi-banner.svg)

動画を逆再生したり、元の動画の後ろに逆再生した映像をつないだりできます。

[ソースコードをダウンロード](https://github.com/baphont/Vi-REW/archive/refs/heads/main.zip)

> [!NOTE]
> **EXE 版は初回の起動に少し時間がかかります。** 初回と更新後の最初の起動時に、必要なファイルを `%LOCALAPPDATA%\JC.WORK\Runtime` に展開します。次回からは展開済みのファイルをそのまま使うため、毎回展開する必要はありません。
> 動画処理用のファイルを展開するため、初回の起動に 10 秒以上かかる場合があります。
>
> Windows x64 版は EXE ファイル 1 つで起動でき、Python や FreeCAD を別途インストールする必要はありません。ソースコードから実行する場合のみ、以下の手順で Python と依存パッケージを用意してください。

## ウィンドウの操作

上部の余白をドラッグして移動、ダブルクリックで最大化・元のサイズに戻す、右クリックでメニューを表示できます。右上の × で閉じます。配色は左下で切り替えられます。

| ダーク（従来色） | ライト（ほうじ茶） |
| --- | --- |
| ![Vi-REW dark](docs/ja-JP/preview-dark.png) | ![Vi-REW light](docs/ja-JP/preview-light.png) |
| ![Vi-REW Pro dark](docs/ja-JP/vi-rew-pro-dark.png) | ![Vi-REW Pro light](docs/ja-JP/vi-rew-pro-light.png) |

## バージョンを選ぶ

| 起動ファイル | 用途 |
| --- | --- |
| [Vi-REW.py](Vi-REW.py) | 動画全体を逆再生、または往復再生にします。 |
| [Vi-REW-Pro.py](Vi-REW-Pro.py) | プレビューで開始・終了フレームを指定し、必要な範囲だけ処理します。 |

## 逆再生と Boomerang

動画をドロップするか、ファイル選択ボタンで開きます。元の動画を先頭に残すかどうかを選んで書き出します。Pro では冒頭の手ぶれや末尾の静止部分を先に除けます。出力先は元の動画と同じフォルダーです。

遠景から花のアップに寄る動画なら、次のようになります。

| 設定 | 再生順 | 出力ファイル |
| --- | --- | --- |
| 逆再生のみ | 花のアップから遠景へ | `flower_REW.mp4` |
| Boomerang | 遠景から花のアップに寄り、遠景に戻る | `flower_boomerang.mp4` |

30 秒以内の短い動画を推奨します。長い動画は専用の編集ソフトの方が効率よく処理できる場合があります。

## エンコードと互換性

標準版はハードウェアエンコーダーを検出します。作者は AMD と Intel の GPU では動作を確認していません。異常終了した場合は GPU の型番とエラーメッセージをお知らせください。Pro は CPU でエンコードし、プレビューには OpenCV を使います。

## Python で起動する

元のプロジェクトの推奨環境は Python 3.8 以上です。仮想環境に依存パッケージをインストールします。どちらの版も MoviePy 1.x の `moviepy.editor` を使用します。

```bash
python -m pip install -r requirements.txt "moviepy==1.0.3"
```

標準版は `python Vi-REW.py`、Pro は `python Vi-REW-Pro.py` で起動します。

個別にインストールする場合は、以下のコマンドを順番に実行します。

```bash
python -m pip install "PySide6>=6.5.0" "moviepy==1.0.3" "imageio-ffmpeg>=0.4.7"
python -m pip install "proglog>=0.1.10" "opencv-python>=4.7.0" "numpy>=1.21.0"
```

FFmpeg でエラーが出る場合は、選択したエンコーダーを現在の環境で利用できるか確認してください。

[Tori Kira · その他のツール](https://link.jc-factory.net/)

Windows x64 で EXE を作成するには、上記の依存パッケージをインストールしてから実行します。

```powershell
python -m pip install "pyinstaller>=6,<7" Pillow
python build.py
```
