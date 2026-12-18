@echo off
if exist "%APPDATA%\npm\repomix.cmd" (call "%APPDATA%\npm\repomix.cmd" %*) else (call npx --yes repomix %*)
