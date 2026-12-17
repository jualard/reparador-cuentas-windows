# Notas de desarrollo — Reparador de Cuentas y Perfiles

**Autor:** JUALARD

## Evolución del proyecto

1. **Diagnóstico inicial del problema:**
   - Se partió de un aviso de cuenta bloqueada (`Asist_contabilidad`) en una laptop de trabajo y dificultades al crear/cambiar usuarios, confirmando que en muchos casos se resuelve desde administración local sin reinstalar Windows.

2. **Primera versión con interfaz y compilación (`v1.0.0`):**
   - Creación de `reparador_cuentas.py` con `tkinter` y `build.bat` usando `PyInstaller` (`--onefile --windowed --uac-admin`) para diagnosticar cuentas con `net user`, activarlas (`/active:yes`), crear usuarios locales y ejecutar `sfc /scannow` y `DISM`.

3. **Ejecución en segundo plano, reparación guiada y reportes (`v1.1.0`):**
   - Incorporación de hilos (`threading`) para evitar congelamientos de la interfaz, flujo de reparación automática, revisión de servicios `ProfSvc` y `Schedule`, y guardado de reportes en `.txt`.

4. **Diseño visual descansado y DPI (`v1.2.0`):**
   - Ajuste de escalado DPI en Windows y adopción de una paleta oscura suave (`slate/carbón`) con acentos en cian, menta y ámbar para reducir la fatiga visual.

5. **Ícono integrado, detección de usuario y corrección de codificación (`v1.2.1` - `v1.2.2`):**
   - Generación de un ícono `.ico` multiresolución (`16x16` a `256x256`) desde librería estándar sin archivos externos ni `Pillow`.
   - Detección automática del usuario en sesión al abrir y mediante botón `🎯 Detectar usuario`.
   - Mejora en la decodificación de salidas de consola en español (`utf-8` / `cp850` / `cp1252`) y formato de eventos del sistema para evitar caracteres extraños.

6. **Tooltips, pestaña de guía, firma `JUALARD` y seguridad (`v1.3.0`):**
   - Agregado de sugerencias emergentes (tooltips) al pasar el mouse y pestaña `📖 Guía de funciones`.
   - Firma de autoría `JUALARD` en interfaz, guía y reportes `.txt`.
   - Endurecimiento de seguridad para GitHub: `shell=False`, `timeout`, validación estricta del nombre de usuario y verificación de rutas dentro de `C:\Users`.

7. **Soporte bilingüe `ES` / `EN` y mejoras visuales (`v1.4.0`):**
   - Selector rápido de idioma Español / Inglés en vivo, tarjetas con franja lateral de color y estado de ejecución (`● Listo` / `◐ Ejecutando...`).

8. **Botón `🛠️ Reparar usuario` (`v1.5.0`):**
   - Incorporación de `repair_user_full` para detectar fallos habituales de cuenta local y perfil (cuenta faltante o deshabilitada, servicios `ProfSvc`/`Schedule` detenidos, carpeta de perfil o carpetas relacionadas en `C:\Users` y eventos recientes) y aplicar las reparaciones locales disponibles.