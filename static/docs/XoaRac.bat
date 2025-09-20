@echo off
echo He thong dang duoc toi uu hoa, vui long cho...

:: Chạy với quyền quản trị
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo Ban can chay tap tin nay voi quyen Administrator.
    pause
    exit
)
:: Xóa các tệp tạm thời của người dùng hiện tại
echo Dang xoa cac tap tin tam ...
del /s /q %temp%\*
rd /s /q %temp%

:: Xóa Prefetch
echo Dang xoa Prefetch...
del /s /q C:\Windows\Prefetch\*
rd /s /q C:\Windows\Prefetch

:: Xóa dữ liệu trong Recycle Bin sử dụng PowerShell
:: echo Dang xoa du lieu trong Recycle Bin...
:: PowerShell -NoProfile -Command "Clear-RecycleBin -Force"

:: Chạy Disk Cleanup cho tất cả các ổ đĩa
echo Dang chay Disk Cleanup...
cleanmgr /sagerun:1

:: Toi uu hoan tat!!
echo Da xoa temp,Prefetch,Recycle!
pause
