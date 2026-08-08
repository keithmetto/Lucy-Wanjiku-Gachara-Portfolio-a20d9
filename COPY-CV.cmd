@echo off
cd /d "%~dp0"
copy /Y "%USERPROFILE%\Downloads\LUCY WANJIKU GACHARA.pdf" "Lucy-Wanjiku-Gachara-CV.pdf"
if errorlevel 1 (
  echo Could not find the CV in Downloads. Place "LUCY WANJIKU GACHARA.pdf" in this folder as Lucy-Wanjiku-Gachara-CV.pdf
) else (
  echo CV copied successfully.
)
pause
