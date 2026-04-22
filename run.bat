@echo off
cd /d "%~dp0"
echo Dang khoi dong may chu web cuc bo (Local Server)...
echo.
echo Vui long KHONG tat cua so nay. 
echo De dung may chu, nhan Ctrl + C
echo.

:: Mo trinh duyet voi cong 8088 de tranh trung lap
start http://localhost:8088/index.html

:: Chay Python server o port 8088
python -m http.server 8088
