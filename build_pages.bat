@echo off
chcp 65001 >nul
rem MDから見返し用HTMLを再生成する（markdownが無ければ自動で入れる）
cd /d %~dp0
python -c "import markdown" 2>nul
if errorlevel 1 (
  echo markdown をインストールします...
  python -m pip install markdown
)
python build_pages.py
pause
