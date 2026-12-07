@echo off
netsh wlan show profiles
set /p name="Enter WiFi name: "
netsh wlan show profile name="%name%" key=clear
pause
