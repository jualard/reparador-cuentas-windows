# Reparador de Cuentas y Perfiles · Windows

Utilidad de escritorio en Python (`tkinter`) diseñada para diagnosticar y reparar cuentas de usuario locales, perfiles y servicios relacionados en Windows sin necesidad de formatear el equipo.

**Autor:** JUALARD  
**Versión actual:** `1.5.0`

## Características principales
- **Reparación integral de usuario (`🛠️ Reparar usuario`):** revisa si la cuenta local existe (o intenta crearla), aplica `net user <usuario> /active:yes`, verifica/inicia servicios clave (`ProfSvc` y `Schedule`), revisa la carpeta en `C:\Users`, detecta carpetas relacionadas (como respaldos o perfiles temporales) y consulta eventos recientes relevantes del sistema.
- **Detección automática y manual:** identifica el usuario activo al iniciar o mediante el botón `🎯 Detectar usuario`, con validación estricta del nombre de cuenta.
- **Soporte bilingüe en vivo (`ES` / `EN`):** cambia el idioma de la interfaz, tooltips, pestaña de guía y reportes al instante.
- **Interfaz moderna y descansada:** paleta oscura suave (`slate/carbón`) con escalado DPI, tarjetas con acento lateral, indicador de estado en vivo y tooltips al pasar el cursor.
- **Ícono integrado:** genera un ícono `.ico` multiresolución (`16x16`, `32x32`, `48x48`, `256x256`) desde el mismo código sin dependencias externas.
- **Guía integrada y exportación de reportes:** pestaña `📖 Guía de funciones` y exportación de registros a `.txt` con firma de autoría y marca de tiempo.

## Compilación a `.exe`
Asegúrate de tener `PyInstaller` instalado (`pip install pyinstaller`) y ejecuta tu `build.bat` o estos comandos:

```bat
python -c "from reparador_cuentas import build_ico_bytes; open('app_icon.ico', 'wb').write(build_ico_bytes())"
python -m PyInstaller --noconfirm --onefile --windowed --uac-admin --icon "app_icon.ico" --name "ReparadorCuentasWin" reparador_cuentas.py