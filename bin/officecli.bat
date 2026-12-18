@echo off
setlocal
if exist "%LOCALAPPDATA%\OfficeCLI\officecli.exe" (
  "%LOCALAPPDATA%\OfficeCLI\officecli.exe" %*
  exit /b %ERRORLEVEL%
)
if exist "%LOCALAPPDATA%\Microsoft\WinGet\Packages\iOfficeAI.OfficeCLI_Microsoft.Winget.Source_8wekyb3d8bbwe\officecli.exe" (
  "%LOCALAPPDATA%\Microsoft\WinGet\Packages\iOfficeAI.OfficeCLI_Microsoft.Winget.Source_8wekyb3d8bbwe\officecli.exe" %*
  exit /b %ERRORLEVEL%
)
if exist "%~dp0officecli.exe" (
  "%~dp0officecli.exe" %*
  exit /b %ERRORLEVEL%
)
where officecli.exe >nul 2>&1
if %ERRORLEVEL% equ 0 (
  officecli.exe %*
  exit /b %ERRORLEVEL%
)
echo [!] officecli.exe not found on this machine.
exit /b 1