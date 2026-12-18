@echo off
if exist "%LOCALAPPDATA%\Programs\Python\Python312\Scripts\graphify-mcp.exe" (
  "%LOCALAPPDATA%\Programs\Python\Python312\Scripts\graphify-mcp.exe" %*
) else (
  python -m graphify.serve %*
)
