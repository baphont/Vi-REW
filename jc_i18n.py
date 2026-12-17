"""UI language only. Keep file paths, media and saved preferences independent."""
import os as _os
import sys as _sys

def _language():
    tag = _os.environ.get("JC_UI_LANG", "").strip()
    if not tag and _sys.platform == "win32":
        try:
            import ctypes
            # The Windows display language can differ from date/number formats.
            code = ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3ff
            if code:
                return {4: "zh-TW", 17: "ja-JP"}.get(code, "en-US")
        except (AttributeError, OSError):
            pass
    if not tag:
        try:
            from PySide6.QtCore import QLocale
            tag = next(iter(QLocale.system().uiLanguages()), "")
        except ImportError:
            tag = _os.environ.get("LANG", "")
    return {"zh": "zh-TW", "ja": "ja-JP"}.get(tag.lower().replace("_","-").split("-")[0], "en-US")

LANG = _language()

def tr(zh, en, ja):
    return zh if LANG == "zh-TW" else ja if LANG == "ja-JP" else en

def msg(text):
    if LANG == "zh-TW":
        return text
    return MESSAGES[text][LANG == "ja-JP"]


MESSAGES = {
    'AMD 極速模式': ('AMD fast mode', 'AMD 高速モード'),
    'CPU 極速模式 (Ultrafast)': ('CPU fast mode (Ultrafast)', 'CPU 高速モード（Ultrafast）'),
    'Intel QSV 極速模式': ('Intel QSV fast mode', 'Intel QSV 高速モード'),
    'NVIDIA 極速模式 (P1)': ('NVIDIA fast mode (P1)', 'NVIDIA 高速モード（P1）'),
    '[ 設定起點': ('[ Set start', '[ 開始位置'),
    '[系統訊息] 模式: CPU Ultrafast': ('[System] Mode: CPU Ultrafast', '[システム] モード：CPU Ultrafast'),
    '[系統訊息] 模式: NVIDIA NVENC P1': ('[System] Mode: NVIDIA NVENC P1', '[システム] モード：NVIDIA NVENC P1'),
    '串接原檔 (Boomerang 效果)': ('Prepend original (Boomerang)', '先頭に元の動画を追加（ブーメラン）'),
    '初始化極速引擎...': ('Starting fast encoder…', '高速エンコーダーを起動中…'),
    '初始化處理引擎...': ('Starting engine…', '処理を開始しています…'),
    '合併 正向+倒轉...': ('Joining forward and reverse clips…', '順再生と逆再生を結合中…'),
    '合併並輸出 (UltraFast)...': ('Joining and exporting (UltraFast)…', '結合・書き出し中（UltraFast）…'),
    '啟用 Boomerang 效果 (正向+倒轉)': ('Boomerang (forward + reverse)', 'ブーメラン（順再生＋逆再生）'),
    '執行裁切: {}s - {}s': ('Trimming: {} s – {} s', '切り出し中：{} 秒 ～ {} 秒'),
    '完成': ('Done', '完了'),
    '完成！\n已儲存為：{}': ('Done!\nSaved to: {}', '完了しました。\n保存先：{}'),
    '尚未選擇範圍 (預設全片)': ('Full video (no range selected)', '範囲未指定（動画全体）'),
    '已載入: {}': ('Loaded: {}', '読み込み済み：{}'),
    '已選擇：\n{}': ('Selected:\n{}', '選択中：\n{}'),
    '影片處理完成！\n儲存位置：{}': ('Video processed.\nSaved to: {}', '動画の処理が完了しました。\n保存先：{}'),
    '影片處理成功！\n儲存於：{}': ('Video saved to\n{}', '動画を保存しました。\n{}'),
    '循環/輸出區間: {}f -> {}f (長度: {}s)': ('Range: {}f → {}f ({} s)', '対象範囲：{}f → {}f（{} 秒）'),
    '成功': ('Done', '完了'),
    '找不到 FFmpeg': ('FFmpeg not found', 'FFmpeg が見つかりません'),
    '找不到檔案: {}': ('File not found: {}', 'ファイルが見つかりません：{}'),
    '拖曳影片檔案至此\n或點擊下方按鈕選擇': ('Drop a video here\nor select a file below', 'ここに動画をドロップするか\n下のボタンで選択してください'),
    '播放/暫停 (Space)': ('Play/Pause (Space)', '再生／一時停止（Space）'),
    '準備就緒': ('Ready', '準備完了'),
    '無法開啟影片': ('Could not open the video.', '動画を開けません。'),
    '生成暫存檔 (Boomerang)...': ('Creating temporary file (Boomerang)…', '一時ファイルを作成中（ブーメラン）…'),
    '生成暫存檔 (UltraFast)...': ('Creating temporary file (UltraFast)…', '一時ファイルを作成中（UltraFast）…'),
    '發生錯誤': ('Error', 'エラー'),
    '等待開始...': ('Waiting to start…', '待機中…'),
    '終點必須大於起點': ('The end must be after the start.', '終了位置は開始位置より後に設定してください。'),
    '處理失敗: {}': ('Processing failed: {}', '処理に失敗しました：{}'),
    '處理完成': ('Done', '処理完了'),
    '處理時發生錯誤：\n{}': ('Processing error:\n{}', '処理エラー：\n{}'),
    '計算倒轉特效...': ('Calculating reverse playback…', '逆再生を計算中…'),
    '設定終點 ]': ('Set end ]', '終了位置 ]'),
    '請拖曳影片至此載入': ('Drop a video here', 'ここに動画をドロップ'),
    '讀取原始影片...': ('Reading source video…', '元の動画を読み込み中…'),
    '載入影片...': ('Loading video…', '動画を読み込み中…'),
    '輸出倒轉影片 (UltraFast)...': ('Exporting reversed video (UltraFast)…', '逆再生動画を書き出し中（UltraFast）…'),
    '輸出倒轉影片...': ('Exporting reversed video…', '逆再生動画を書き出し中…'),
    '輸出與循環範圍': ('Export and loop range', '書き出し・ループ範囲'),
    '選擇影片': ('Choose video', '動画を選択'),
    '選擇檔案': ('Choose file', 'ファイルを選択'),
    '錯誤': ('Error', 'エラー'),
    '錯誤: {}': ('Error: {}', 'エラー：{}'),
    '錯誤：請選擇有效的影片檔案': ('Select a valid video file.', '有効な動画ファイルを選択してください。'),
    '開啟檔案': ('Open file', 'ファイルを開く'),
    '開始倒轉': ('Reverse video', '逆再生にする'),
    '開始輸出': ('Export', '書き出す'),
}
