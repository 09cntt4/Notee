@echo off
net session >nul 2>&1
if %errorLevel% neq 0 (
    powershell -Command "Start-Process '%~0' -Verb RunAs"
    exit
)
w32tm /config /manualpeerlist:"10.10.115.171" /syncfromflags:manual /reliable:YES /update
w32tm /resync
exit
