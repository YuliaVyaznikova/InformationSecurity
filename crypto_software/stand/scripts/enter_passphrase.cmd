@echo off
setlocal
set "CRYPTO_SECRET="
title Cryptographic software - Test passphrases
echo Open the password field in the intended VirtualBox guest first.
echo.
echo 1. VeraCrypt normal container in Debian A
echo 2. VeraCrypt outer volume in Debian A
echo 3. VeraCrypt hidden volume in Debian A
echo 4. OpenPGP key in Debian A
echo 5. OpenPGP key in Debian B
echo 6. OpenPGP key in Debian C
echo 7. Local Debian login or sudo
echo 8. Debian LUKS2 startup passphrase
echo 9. Debian VeraCrypt startup passphrase
echo.
choice /C 123456789 /N /M "Choose 1-9: "
set "CRYPTO_CHOICE=%errorlevel%"
set "CRYPTO_TARGET=A"
if "%CRYPTO_CHOICE%"=="1" set "CRYPTO_SECRET=veracrypt-normal"
if "%CRYPTO_CHOICE%"=="2" set "CRYPTO_SECRET=veracrypt-outer"
if "%CRYPTO_CHOICE%"=="3" set "CRYPTO_SECRET=veracrypt-hidden"
if "%CRYPTO_CHOICE%"=="4" set "CRYPTO_SECRET=openpgp-A"
if "%CRYPTO_CHOICE%"=="5" set "CRYPTO_SECRET=openpgp-B"
if "%CRYPTO_CHOICE%"=="5" set "CRYPTO_TARGET=B"
if "%CRYPTO_CHOICE%"=="6" set "CRYPTO_SECRET=openpgp-C"
if "%CRYPTO_CHOICE%"=="6" set "CRYPTO_TARGET=C"
if "%CRYPTO_CHOICE%"=="7" set "CRYPTO_SECRET=debian-a"
if "%CRYPTO_CHOICE%"=="7" set /p "CRYPTO_TARGET=Which Debian guest (A, B, C, L or V)? "
if "%CRYPTO_CHOICE%"=="8" set "CRYPTO_SECRET=luks-system"
if "%CRYPTO_CHOICE%"=="8" set "CRYPTO_TARGET=L"
if "%CRYPTO_CHOICE%"=="9" set "CRYPTO_SECRET=veracrypt-system-boot"
if "%CRYPTO_CHOICE%"=="9" set "CRYPTO_TARGET=V"
if not defined CRYPTO_SECRET exit /b 1
echo.
choice /C YN /N /M "Password box ready in Debian %CRYPTO_TARGET%? [Y/N] "
if errorlevel 2 exit /b 0
powershell.exe -NoProfile -Command "$target=$env:CRYPTO_TARGET.ToUpperInvariant(); if($target -notin @('A','B','C','L','V')){throw 'Invalid guest selected'}; $vm='debian_'+$target.ToLowerInvariant(); if($target -eq 'L'){$vm='debian_luks'}; if($target -eq 'V'){$vm='debian_veracrypt'}; $vbox='C:\Program Files\Oracle\VirtualBox\VBoxManage.exe'; $client=New-Object -ComObject 'VirtualBox.VirtualBoxClient'; $machine=$client.VirtualBox.FindMachine($vm); if($machine.SettingsFilePath -ne ('D:\crypto_software\stand\vms\'+$vm+'\'+$vm+'.vbox')){throw 'Unexpected VM'}; $file=Join-Path 'C:\IMPORTANT\NSU\4\information_protection\task3\.work' ('lab5-'+$env:CRYPTO_SECRET+'.dpapi'); if(!(Test-Path -LiteralPath $file)){throw 'Passphrase file is not available'}; $value=[System.Net.NetworkCredential]::new('',(ConvertTo-SecureString (Get-Content -LiteralPath $file -Raw))).Password; if($value -notmatch '^[0-9a-f]{32,48}$'){throw 'Invalid lab passphrase'}; & $vbox controlvm $vm keyboardputstring $value; exit $LASTEXITCODE"
if errorlevel 1 (
  echo Cannot type the passphrase. Check the VM state and your Windows account.
  pause
  exit /b 1
)
echo Passphrase typed in the requested guest. Confirm the dialog there.
pause
