# Reparador de Cuentas y Perfiles · Windows

Utilidad de escritorio en Python (`tkinter`) diseñada para diagnosticar y reparar cuentas de usuario locales, perfiles y servicios relacionados en Windows sin necesidad de formatear el equipo.

**Autor:** JUALARD  
**Versión actual:** `1.5.0`

## Características principales
- **Reparación integral de usuario (`🛠️ Reparar usuario`):** revisa si la cuenta local existe (o intenta crearla), aplica `net user <usuario> /active:yes`, verifica o inicia servicios clave (`ProfSvc` y `Schedule`), revisa la carpeta en `C:\Users`, detecta carpetas relacionadas y consulta eventos recientes relevantes del sistema.
- **Detección automática y manual:** identifica el usuario activo al iniciar o mediante `🎯 Detectar usuario`, con validación del nombre de cuenta.
- **Soporte bilingüe en vivo (`ES` / `EN`):** cambia el idioma de la interfaz, sugerencias, pestaña de guía y reportes al instante.
- **Interfaz cómoda para la vista:** tema oscuro suave con escalado DPI, tarjetas con franja lateral, estado de ejecución en vivo y avisos al pasar el cursor.
- **Ícono integrado:** genera un ícono `.ico` multiresolución desde el propio código sin depender de archivos externos.
- **Guía integrada y reportes `.txt`:** incluye pestaña `📖 Guía de funciones` y exportación de registros con firma y fecha.

## Uso y compilación
- Para usar el ejecutable directamente, revisa la sección **Releases** del repositorio y ejecútalo como Administrador.
- Si deseas compilarlo desde el código fuente, ejecuta el script `build.bat` incluido en el proyecto.

## Alcance y seguridad
- Ejecuta comandos mediante listas de argumentos (`shell=False`), con límites de tiempo y validación de nombres y rutas en `C:\Users`.
- Enfocado en administración local de Windows; bloqueos de dominio/red corporativa o fallos profundos del sistema pueden requerir revisión adicional.
