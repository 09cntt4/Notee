@echo off
:: Bật lại dịch vụ thông báo giấy phép Windows
sc config wuauserv start= auto
net start wuauserv

:: Bật lại dịch vụ Windows Update
sc config sppsvc start= auto
net start sppsvc

:: Thông báo cho người dùng
echo.
echo Windows activation notifications have been enabled.
pause
