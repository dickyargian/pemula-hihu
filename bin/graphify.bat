@echo off
if exist "%LOCALAPPDATA%\Programs\Python\Python312\Scripts\graphify.exe" (
  "%LOCALAPPDATA%\Programs\Python\Python312\Scripts\graphify.exe" %*
) else (
  python -m graphify %*
)
