@echo off
:: Dừng dịch vụ thông báo giấy phép Windows
net stop wuauserv

:: Vô hiệu hóa dịch vụ thông báo giấy phép Windows
sc config wuauserv start= disabled

:: Dừng dịch vụ Windows Update
net stop sppsvc

:: Vô hiệu hóa dịch vụ Windows Update
sc config sppsvc start= disabled

:: Thông báo cho người dùng và khởi động lại máy tính
echo.
echo Windows activation notifications have been disabled.
echo The system will restart now.
pause
shutdown /r /t 0
