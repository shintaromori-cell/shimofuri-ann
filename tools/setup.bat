@echo off
chcp 65001 > nul
echo ============================================================
echo   霜降り明星ANN 文字起こしツール セットアップ
echo ============================================================
echo.
echo Pythonのバージョンを確認中...
python --version
if %errorlevel% neq 0 (
    echo.
    echo ❌ Pythonが見つかりません。
    echo    https://www.python.org からインストールしてください。
    echo    インストール時に「Add Python to PATH」にチェックを入れてください。
    pause
    exit /b 1
)

echo.
echo 必要なライブラリをインストール中...
pip install faster-whisper
echo.
echo ============================================================
echo   ✅ セットアップ完了！
echo ============================================================
echo.
echo 使い方：
echo   transcribe.py に音声ファイル（mp3など）をドラッグ＆ドロップ
echo.
pause
