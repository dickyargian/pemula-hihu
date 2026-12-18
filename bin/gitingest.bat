@echo off
if exist "%LOCALAPPDATA%\Programs\Python\Python314\python.exe" (
    "%LOCALAPPDATA%\Programs\Python\Python314\python.exe" -m gitingest %*
) else if exist "C:\Python314\python.exe" (
    "C:\Python314\python.exe" -m gitingest %*
) else (
    py -3.14 -m gitingest %* 2>nul || python -m gitingest %*
)
