@echo off
setlocal
set "machine="
set "vbox=%ProgramFiles%\Oracle\VirtualBox\VBoxManage.exe"
if not exist "%vbox%" (
    echo VirtualBox was not found.
    pause
    exit /b 1
)
echo A. debian_a - VeraCrypt and OpenPGP, participant A
echo B. debian_b - OpenPGP, participant B
echo C. debian_c - OpenPGP, participant C
echo L. debian_luks - Debian with LUKS2
echo V. debian_veracrypt - Debian on a VeraCrypt partition
echo.
choice /C ABCLV /N /M "Choose A, B, C, L or V: "
set "selection=%errorlevel%"
if "%selection%"=="1" set "machine=debian_a"
if "%selection%"=="2" set "machine=debian_b"
if "%selection%"=="3" set "machine=debian_c"
if "%selection%"=="4" set "machine=debian_luks"
if "%selection%"=="5" set "machine=debian_veracrypt"
if not defined machine exit /b 1
"%vbox%" startvm "%machine%" --type gui
if errorlevel 1 (
    pause
    exit /b 1
)

