@echo off
cd /d "%~dp0"

python -c "from reparador_cuentas import build_ico_bytes; open('app_icon.ico', 'wb').write(build_ico_bytes())"

python -m PyInstaller --noconfirm --onefile --windowed --uac-admin --icon "app_icon.ico" --name "ReparadorCuentasWin" reparador_cuentas.py

echo.
echo Compilacion terminada. Revisa dist\ReparadorCuentasWin.exe
pause