@echo off
if exist "%LOCALAPPDATA%\Programs\Python\Python312\Scripts\agent-reach.exe" (
  "%LOCALAPPDATA%\Programs\Python\Python312\Scripts\agent-reach.exe" %*
) else (
  python -m agent_reach %*
)
