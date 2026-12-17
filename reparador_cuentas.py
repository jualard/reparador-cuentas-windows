import base64
import ctypes
import datetime
import glob
import os
import re
import struct
import subprocess
import sys
import tempfile
import threading
import tkinter as tk
import zlib
from tkinter import filedialog, messagebox, scrolledtext


AUTHOR_NAME = "JUALARD"
APP_VERSION = "1.5.0"

# Paleta oscura descansada con acentos suaves (evita blancos puros y neones agresivos)
BG_MAIN = "#0F131C"          # Fondo principal carbón profundo suave
BG_CARD = "#171D2B"          # Superficie de tarjetas
BG_INPUT = "#0C1018"         # Campo de entrada
BG_LOG = "#0B0E15"           # Consola de salida
BG_TAB_INACTIVE = "#131824"  # Pestaña inactiva
BORDER_SUBTLE = "#252E42"    # Borde sutil
TEXT_PRIMARY = "#E6EDF3"     # Texto principal suave
TEXT_MUTED = "#94A3B8"       # Texto secundario

ACCENT_BLUE = "#38BDF8"      # Cian suave
ACCENT_BLUE_H = "#0284C7"
ACCENT_MINT = "#34D399"      # Verde menta
ACCENT_MINT_H = "#059669"
ACCENT_AMBER = "#FBBF24"     # Ámbar cálido
ACCENT_AMBER_H = "#D97706"
ACCENT_VIOLET = "#A78BFA"    # Violeta suave para reparación integral de usuario
ACCENT_VIOLET_H = "#7C3AED"
ACCENT_SLATE = "#2B364B"     # Pizarra moderna
ACCENT_SLATE_H = "#3B4A66"
DANGER_SOFT = "#F87171"      # Rojo suave

USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9._-]{1,64}$")


TRANSLATIONS = {
    "es": {
        "window_title": f"Reparador de Cuentas y Perfiles · {AUTHOR_NAME}",
        "app_title": "Reparador de Cuentas y Perfiles",
        "author_line": f"Autor: {AUTHOR_NAME} · v{APP_VERSION}",
        "admin_checking": "⏳ Verificando...",
        "admin_active": "🛡️ ADMIN ACTIVO",
        "admin_inactive": "⚠️ SIN ADMIN",
        "admin_log_ok": "[OK] {author} · Ejecutándose con privilegios de Administrador.",
        "admin_log_warn": "[AVISO] No se detectaron privilegios de Administrador. Abre como Administrador para aplicar cambios.",
        "tab_repair": "⚡ Consola y Reparación",
        "tab_repair_tip": "Herramientas de diagnóstico, reparación de cuentas y registro en vivo.",
        "tab_guide": "📖 Guía de funciones",
        "tab_guide_tip": "Explicación detallada de qué hace cada botón y cuándo usarlo.",
        "card_user": "CUENTA DE USUARIO OBJETIVO",
        "user_label": "Nombre de usuario:",
        "user_entry_tip": "Usa letras, números, punto, guion o guion bajo (sin espacios ni símbolos).",
        "btn_detect": "🎯 Detectar usuario",
        "btn_detect_tip": "Detecta el usuario activo en la sesión actual.",
        "detected_init": "Detección automática al iniciar",
        "detected_ok": "Detectado: {user}",
        "detected_none": "Ingresa o detecta un usuario válido",
        "detected_log_ok": "[OK] Usuario detectado automáticamente: '{user}'",
        "detected_log_none": "[AVISO] No se pudo identificar un usuario válido automáticamente.",
        "card_actions": "DIAGNÓSTICO Y REPARACIÓN",
        "btn_repair_user": "🛠️ Reparar usuario",
        "btn_repair_user_tip": "Busca fallos comunes en la cuenta y perfil (estado, servicios, carpetas/respaldos) y aplica reparaciones posibles.",
        "btn_auto": "⚡ Reparar cuenta automáticamente",
        "btn_auto_tip": "Verifica o crea la cuenta local, la activa y revisa ProfSvc.",
        "btn_diag": "🔍 Diagnosticar perfil",
        "btn_diag_tip": "Revisa estado de cuenta, carpeta en C:\\Users y eventos del Sistema.",
        "btn_enable": "🔓 Habilitar / Activar",
        "btn_enable_tip": "Habilita la cuenta local seleccionada (/active:yes).",
        "btn_create": "➕ Crear usuario local",
        "btn_create_tip": "Crea y activa un usuario local nuevo con ese nombre.",
        "btn_svc": "🔄 Servicios de perfil",
        "btn_svc_tip": "Revisa e inicia ProfSvc y Schedule si están detenidos.",
        "btn_users": "📋 Listar usuarios",
        "btn_users_tip": "Lista las cuentas locales registradas en el equipo.",
        "btn_sfc": "🩺 Reparar sistema (SFC + DISM)",
        "btn_sfc_tip": "Repara archivos del sistema con SFC y DISM (puede tardar varios minutos).",
        "card_log": "REGISTRO DE DIAGNÓSTICO Y ACCIONES",
        "status_ready": "● Listo",
        "status_busy": "◐ Ejecutando...",
        "btn_save": "💾 Guardar .txt",
        "btn_save_tip": "Exporta el registro actual a un archivo .txt.",
        "btn_clear": "🧹 Limpiar",
        "btn_clear_tip": "Limpia la consola de registro.",
        "footer": f"Desarrollado por {AUTHOR_NAME} · Administración local de cuentas y perfiles Windows",
        "warn_empty_title": "Usuario vacío",
        "warn_empty_msg": "Escribe o detecta un nombre de usuario primero.",
        "warn_invalid_title": "Nombre no válido",
        "warn_invalid_msg": "Usa solo letras, números, puntos, guiones o guion bajo (máx. 64 caracteres).",
        "info_nodata_title": "Sin datos",
        "info_nodata_msg": "No hay nada en el registro para guardar.",
        "save_dialog_title": "Guardar reporte de diagnóstico",
        "saved_title": "Reporte guardado",
        "saved_msg": "Reporte guardado en:\n{path}",
        "report_header": (
            "Herramienta: Reparador de Cuentas y Perfiles v{version}\n"
            "Autor: {author}\n"
            "Fecha: {date}\n"
        ),
        "guide_header": f"GUÍA DETALLADA DE FUNCIONES · AUTOR: {AUTHOR_NAME}",
        "guide_sub": "Qué hace cada herramienta y cuándo conviene aplicarla en soporte técnico:",
        "guide_what": "Qué hace: ",
        "guide_when": "Cuándo usarlo: ",
        "guide_items": [
            (
                "🛠️ Reparar usuario",
                "Analiza el estado de la cuenta local, detecta si falta, está deshabilitada, si ProfSvc/Schedule están detenidos o si existen carpetas de respaldo/temporales relacionadas en C:\\Users, y aplica las reparaciones locales posibles.",
                "Ideal cuando un usuario presenta bloqueos, fallos de perfil o comportamientos irregulares al iniciar sesión.",
            ),
            (
                "🎯 Detectar usuario",
                "Identifica el usuario activo en la sesión actual y lo coloca en el campo de texto.",
                "Útil al abrir el programa en otra laptop o para confirmar el nombre exacto de sesión.",
            ),
            (
                "⚡ Reparar cuenta automáticamente",
                "Valida el nombre, comprueba si existe la cuenta local (o intenta crearla), la activa y verifica el servicio ProfSvc.",
                "Primera opción rápida cuando una cuenta local está deshabilitada, bloqueada o falla al iniciar sesión.",
            ),
            (
                "🔍 Diagnosticar perfil",
                "Consulta 'net user <usuario>', verifica su carpeta en C:\\Users y busca eventos recientes relevantes en el registro del Sistema.",
                "Ideal antes de hacer cambios para ver el estado real de la cuenta y del entorno.",
            ),
            (
                "🔓 Habilitar / Activar",
                "Ejecuta 'net user <usuario> /active:yes' para habilitar una cuenta local desactivada.",
                "Útil cuando la cuenta local quedó inhabilitada o bloqueada a nivel de cuenta local.",
            ),
            (
                "➕ Crear usuario local",
                "Crea una cuenta local nueva con 'net user <usuario> /add' y la deja habilitada.",
                "Sirve para levantar una cuenta local limpia o de respaldo si el perfil anterior no responde.",
            ),
            (
                "🔄 Servicios de perfil",
                "Revisa 'ProfSvc' (Servicio de perfiles de usuario) y 'Schedule', iniciándolos si se encuentran detenidos.",
                "Recomendado cuando Windows tarda en cargar perfiles o falla al cambiar de sesión.",
            ),
            (
                "📋 Listar usuarios",
                "Muestra las cuentas locales registradas en el equipo mediante 'net user'.",
                "Práctico cuando no recuerdas el nombre exacto de la cuenta en esa laptop.",
            ),
            (
                "🩺 Reparar sistema (SFC + DISM)",
                "Ejecuta 'sfc /scannow' y 'DISM /Online /Cleanup-Image /RestoreHealth' para reparar archivos dañados de Windows.",
                "Úsalo cuando sospeches corrupción de archivos del sistema; puede tardar varios minutos.",
            ),
            (
                "💾 Guardar .txt / 🧹 Limpiar",
                "Exporta el registro (con firma de autoría y fecha) a un archivo .txt, o limpia el visor en pantalla.",
                "Útil para documentar revisiones por equipo o limpiar antes de una nueva prueba.",
            ),
        ],
    },
    "en": {
        "window_title": f"Account & Profile Repair Tool · {AUTHOR_NAME}",
        "app_title": "Account & Profile Repair Tool",
        "author_line": f"Author: {AUTHOR_NAME} · v{APP_VERSION}",
        "admin_checking": "⏳ Checking...",
        "admin_active": "🛡️ ADMIN ACTIVE",
        "admin_inactive": "⚠️ NO ADMIN",
        "admin_log_ok": "[OK] {author} · Running with Administrator privileges.",
        "admin_log_warn": "[WARN] Administrator privileges not detected. Run as Administrator to apply changes.",
        "tab_repair": "⚡ Console & Repair",
        "tab_repair_tip": "Account diagnostics, repair actions, and live output log.",
        "tab_guide": "📖 Function Guide",
        "tab_guide_tip": "Detailed explanation of each button and when to use it.",
        "card_user": "TARGET USER ACCOUNT",
        "user_label": "Username:",
        "user_entry_tip": "Use letters, numbers, dot, hyphen, or underscore (no spaces or special symbols).",
        "btn_detect": "🎯 Detect user",
        "btn_detect_tip": "Detects the active user in the current session.",
        "detected_init": "Auto-detect on startup",
        "detected_ok": "Detected: {user}",
        "detected_none": "Enter or detect a valid user",
        "detected_log_ok": "[OK] Auto-detected user: '{user}'",
        "detected_log_none": "[WARN] Could not auto-detect a valid active user.",
        "card_actions": "DIAGNOSTICS & REPAIR",
        "btn_repair_user": "🛠️ Repair user",
        "btn_repair_user_tip": "Finds common account & profile issues (state, services, folders/backups) and applies available repairs.",
        "btn_auto": "⚡ Auto-repair account",
        "btn_auto_tip": "Checks or creates local account, enables it, and checks ProfSvc.",
        "btn_diag": "🔍 Diagnose profile",
        "btn_diag_tip": "Checks account status, C:\\Users folder, and recent System events.",
        "btn_enable": "🔓 Enable / Activate",
        "btn_enable_tip": "Enables the selected local account (/active:yes).",
        "btn_create": "➕ Create local user",
        "btn_create_tip": "Creates and enables a new local user with this name.",
        "btn_svc": "🔄 Profile services",
        "btn_svc_tip": "Checks and starts ProfSvc and Schedule if stopped.",
        "btn_users": "📋 List users",
        "btn_users_tip": "Lists local user accounts on this computer.",
        "btn_sfc": "🩺 Repair system (SFC + DISM)",
        "btn_sfc_tip": "Repairs Windows system files with SFC and DISM (may take several minutes).",
        "card_log": "DIAGNOSTIC & ACTION LOG",
        "status_ready": "● Ready",
        "status_busy": "◐ Running...",
        "btn_save": "💾 Save .txt",
        "btn_save_tip": "Exports the current log to a .txt file.",
        "btn_clear": "🧹 Clear",
        "btn_clear_tip": "Clears the log console.",
        "footer": f"Developed by {AUTHOR_NAME} · Windows local account & profile maintenance tool",
        "warn_empty_title": "Empty username",
        "warn_empty_msg": "Enter or detect a username first.",
        "warn_invalid_title": "Invalid username",
        "warn_invalid_msg": "Use only letters, numbers, dots, hyphens, or underscores (max 64 chars).",
        "info_nodata_title": "No data",
        "info_nodata_msg": "There is nothing in the log to save.",
        "save_dialog_title": "Save diagnostic report",
        "saved_title": "Report saved",
        "saved_msg": "Report saved to:\n{path}",
        "report_header": (
            "Tool: Account & Profile Repair Tool v{version}\n"
            "Author: {author}\n"
            "Date: {date}\n"
        ),
        "guide_header": f"DETAILED FUNCTION GUIDE · AUTHOR: {AUTHOR_NAME}",
        "guide_sub": "What each tool does and when to use it during support:",
        "guide_what": "What it does: ",
        "guide_when": "When to use: ",
        "guide_items": [
            (
                "🛠️ Repair user",
                "Inspects the local account state, detects missing/disabled accounts, stopped ProfSvc/Schedule services, or related backup/temp folders under C:\\Users, and applies available local repairs.",
                "Ideal when a user has lockouts, profile glitches, or irregular sign-in behavior.",
            ),
            (
                "🎯 Detect user",
                "Detects the active user in the current session and fills the username field.",
                "Helpful when opening the app on another laptop or confirming the exact session name.",
            ),
            (
                "⚡ Auto-repair account",
                "Validates the name, checks if the local account exists (or attempts creation), enables it, and checks ProfSvc.",
                "First choice when a local account is disabled, locked, or failing at sign-in.",
            ),
            (
                "🔍 Diagnose profile",
                "Runs 'net user <username>', checks its C:\\Users folder, and inspects recent relevant System events.",
                "Ideal before making changes to see real account and environment state.",
            ),
            (
                "🔓 Enable / Activate",
                "Runs 'net user <username> /active:yes' to enable a disabled local account.",
                "Useful when the local account is disabled or locked at the local account level.",
            ),
            (
                "➕ Create local user",
                "Creates a new local user with 'net user <username> /add' and enables it.",
                "Useful to spin up a clean or backup local account if the previous profile misbehaves.",
            ),
            (
                "🔄 Profile services",
                "Checks 'ProfSvc' (User Profile Service) and 'Schedule', starting them if stopped.",
                "Helpful when Windows takes long to load profiles or sign-in switching stalls.",
            ),
            (
                "📋 List users",
                "Lists local user accounts present on the PC via 'net user'.",
                "Handy when you are unsure of the exact account name on that machine.",
            ),
            (
                "🩺 Repair system (SFC + DISM)",
                "Runs 'sfc /scannow' and 'DISM /Online /Cleanup-Image /RestoreHealth' to repair corrupted Windows files.",
                "Use when system file corruption is suspected; may take several minutes.",
            ),
            (
                "💾 Save .txt / 🧹 Clear",
                "Exports the log (with author signature and timestamp) to a .txt file, or clears the console.",
                "Great for keeping per-machine support logs or clearing before a new test.",
            ),
        ],
    },
}


def _png_chunk(chunk_type: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(chunk_type + data) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)


def _render_icon_rgba(size: int) -> bytearray:
    """Dibuja un ícono técnico (perfil en menta + reparación en cian sobre carbón)."""
    buf = bytearray(size * size * 4)

    def set_px(x: int, y: int, r: int, g: int, b: int, a: int = 255) -> None:
        if 0 <= x < size and 0 <= y < size:
            idx = (y * size + x) * 4
            if a >= 255:
                buf[idx : idx + 4] = bytes((r, g, b, 255))
            else:
                alpha = a / 255.0
                inv = 1.0 - alpha
                pr, pg, pb, pa = buf[idx], buf[idx + 1], buf[idx + 2], buf[idx + 3]
                out_a = min(255, int(pa + a * (1.0 - pa / 255.0)))
                buf[idx] = int(r * alpha + pr * inv)
                buf[idx + 1] = int(g * alpha + pg * inv)
                buf[idx + 2] = int(b * alpha + pb * inv)
                buf[idx + 3] = out_a

    pad = max(1, size // 16)
    rad = max(2, size // 5)
    for y in range(size):
        for x in range(size):
            inside = True
            if x < pad + rad and y < pad + rad:
                dx, dy = x - (pad + rad), y - (pad + rad)
                if dx * dx + dy * dy > rad * rad:
                    inside = False
            elif x >= size - pad - rad and y < pad + rad:
                dx, dy = x - (size - pad - rad - 1), y - (pad + rad)
                if dx * dx + dy * dy > rad * rad:
                    inside = False
            elif x < pad + rad and y >= size - pad - rad:
                dx, dy = x - (pad + rad), y - (size - pad - rad - 1)
                if dx * dx + dy * dy > rad * rad:
                    inside = False
            elif x >= size - pad - rad and y >= size - pad - rad:
                dx, dy = x - (size - pad - rad - 1), y - (size - pad - rad - 1)
                if dx * dx + dy * dy > rad * rad:
                    inside = False
            elif x < pad or x >= size - pad or y < pad or y >= size - pad:
                inside = False

            if inside:
                on_border = (
                    abs(x - pad) <= max(0, size // 32)
                    or abs(x - (size - pad - 1)) <= max(0, size // 32)
                    or abs(y - pad) <= max(0, size // 32)
                    or abs(y - (size - pad - 1)) <= max(0, size // 32)
                )
                if on_border:
                    set_px(x, y, 56, 189, 248, 220)
                else:
                    set_px(x, y, 21, 27, 38, 255)

    cx = size * 0.45
    head_y = size * 0.34
    head_r = size * 0.14

    for y in range(size):
        for x in range(size):
            dx = x - cx
            dy = y - head_y
            if dx * dx + dy * dy <= head_r * head_r:
                set_px(x, y, 52, 211, 153, 255)

            sh_cx = size * 0.45
            sh_cy = size * 0.72
            rx = size * 0.25
            ry = size * 0.17
            nx = (x - sh_cx) / max(1.0, rx)
            ny = (y - sh_cy) / max(1.0, ry)
            if y >= sh_cy - ry * 0.25 and (nx * nx + ny * ny) <= 1.0:
                set_px(x, y, 52, 211, 153, 255)

            kx, ky = size * 0.72, size * 0.72
            kr = size * 0.13
            kdx = x - kx
            kdy = y - ky
            dist_sq = kdx * kdx + kdy * kdy
            if dist_sq <= kr * kr:
                if dist_sq <= (kr * 0.42) ** 2:
                    set_px(x, y, 21, 27, 38, 255)
                else:
                    set_px(x, y, 56, 189, 248, 255)

    return buf


def _rgba_to_png(rgba: bytearray, size: int) -> bytes:
    raw = bytearray()
    stride = size * 4
    for y in range(size):
        raw.append(0)
        start = y * stride
        raw.extend(rgba[start : start + stride])

    ihdr = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    idat = zlib.compress(bytes(raw), level=9)
    return (
        b"\x89PNG\r\n\x1a\n"
        + _png_chunk(b"IHDR", ihdr)
        + _png_chunk(b"IDAT", idat)
        + _png_chunk(b"IEND", b"")
    )


def build_ico_bytes() -> bytes:
    """Genera un archivo .ico válido con tamaños 16, 32, 48 y 256 px."""
    sizes = [16, 32, 48, 256]
    png_entries: list[tuple[int, bytes]] = []
    for s in sizes:
        rgba = _render_icon_rgba(s)
        png_entries.append((s, _rgba_to_png(rgba, s)))

    header = struct.pack("<HHH", 0, 1, len(png_entries))
    offset = 6 + 16 * len(png_entries)
    dir_entries = bytearray()
    payload = bytearray()

    for s, png_data in png_entries:
        w = 0 if s >= 256 else s
        h = 0 if s >= 256 else s
        dir_entries.extend(
            struct.pack("<BBBBHHII", w, h, 0, 0, 1, 32, len(png_data), offset)
        )
        payload.extend(png_data)
        offset += len(png_data)

    return header + bytes(dir_entries) + bytes(payload)


def ensure_icon_file() -> str:
    icon_dir = os.path.join(tempfile.gettempdir(), "ReparadorCuentasWin_Assets")
    os.makedirs(icon_dir, exist_ok=True)
    icon_path = os.path.join(icon_dir, "reparador_cuentas.ico")
    ico_b64 = base64.b64encode(build_ico_bytes()).decode("ascii")
    raw_ico = base64.b64decode(ico_b64)
    if not os.path.exists(icon_path) or os.path.getsize(icon_path) != len(raw_ico):
        with open(icon_path, "wb") as f:
            f.write(raw_ico)
    return icon_path


def enable_dpi_awareness() -> None:
    if os.name == "nt":
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            try:
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass


def is_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def is_valid_username(name: str) -> bool:
    return bool(USERNAME_PATTERN.fullmatch(name))


def safe_profile_path(username: str) -> str | None:
    """Devuelve C:\\Users\\<usuario> solo si permanece estrictamente dentro de C:\\Users."""
    base_dir = os.path.abspath("C:\\Users")
    candidate = os.path.abspath(os.path.join(base_dir, username))
    try:
        if os.path.commonpath([base_dir, candidate]) == base_dir and candidate != base_dir:
            return candidate
    except ValueError:
        return None
    return None


def find_related_profile_folders(username: str) -> list[str]:
    """Busca carpetas en C:\\Users relacionadas con el usuario (p. ej. .bak, .000, TEMP)."""
    base_dir = os.path.abspath("C:\\Users")
    if not os.path.isdir(base_dir):
        return []
    matches: list[str] = []
    for pattern in (f"{username}*", f"*{username}*"):
        for path in glob.glob(os.path.join(base_dir, pattern)):
            abs_p = os.path.abspath(path)
            try:
                if os.path.commonpath([base_dir, abs_p]) == base_dir and abs_p != base_dir:
                    if abs_p not in matches:
                        matches.append(abs_p)
            except ValueError:
                continue
    return matches


def decode_win_output(raw: bytes | None) -> str:
    """Decodifica salidas de consola de Windows sin romper tildes ni ñ."""
    if not raw:
        return ""
    try:
        return raw.decode("utf-8").strip()
    except UnicodeDecodeError:
        pass
    for enc in ("cp850", "cp1252"):
        try:
            text = raw.decode(enc, errors="strict")
            if "\ufffd" not in text:
                return text.strip()
        except UnicodeDecodeError:
            continue
    return raw.decode("cp850", errors="replace").strip()


def sanitize_display_text(text: str) -> str:
    """Limpia caracteres no imprimibles o marcas extrañas de eventos del sistema."""
    cleaned = "".join(
        ch if (ch.isprintable() or ch in "\r\n\t") else " " for ch in text
    )
    return cleaned.strip()


def run_cmd(args_or_cmd: list[str], timeout: int = 300) -> tuple[int, str]:
    """Ejecuta comandos del sistema sin shell=True y con límite de tiempo."""
    creationflags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    try:
        proc = subprocess.run(
            args_or_cmd,
            shell=False,
            capture_output=True,
            text=False,
            timeout=timeout,
            creationflags=creationflags,
        )
        out_str = decode_win_output(proc.stdout)
        err_str = decode_win_output(proc.stderr)
        combined = "\n".join(part for part in (out_str, err_str) if part)
        return proc.returncode, sanitize_display_text(combined)
    except subprocess.TimeoutExpired:
        return 1, "Error: El comando superó el tiempo de espera."
    except Exception as exc:
        return 1, f"Error al ejecutar comando: {exc}"


def detect_current_user() -> str:
    """Detecta el nombre de usuario activo en Windows."""
    if os.name == "nt":
        try:
            buf_len = ctypes.c_ulong(256)
            buf = ctypes.create_unicode_buffer(256)
            if ctypes.windll.advapi32.GetUserNameW(buf, ctypes.byref(buf_len)):
                if buf.value:
                    return buf.value.strip()
        except Exception:
            pass

    for env_key in ("USERNAME", "USER"):
        val = os.environ.get(env_key, "").strip()
        if val:
            return val

    try:
        login = os.getlogin().strip()
        if login:
            return login
    except Exception:
        pass

    return ""


class TooltipManager:
    """Muestra una sugerencia breve y limpia al pasar el mouse sobre un widget."""

    def __init__(self, root: tk.Tk, delay_ms: int = 360) -> None:
        self.root = root
        self.delay_ms = delay_ms
        self._after_id: str | None = None
        self._tip_win: tk.Toplevel | None = None
        self._active_widget: tk.Widget | None = None

    def attach(self, widget: tk.Widget, text: str) -> None:
        widget.bind("<Enter>", lambda e, w=widget, t=text: self._schedule(w, t, e), add="+")
        widget.bind("<Leave>", lambda _e, w=widget: self._hide(w), add="+")
        widget.bind("<ButtonPress>", lambda _e, w=widget: self._hide(w), add="+")

    def _schedule(self, widget: tk.Widget, text: str, event) -> None:
        self._cancel_timer()
        self._active_widget = widget
        x = event.x_root + 14
        y = event.y_root + 18
        self._after_id = self.root.after(
            self.delay_ms, lambda: self._show(widget, text, x, y)
        )

    def _show(self, widget: tk.Widget, text: str, x: int, y: int) -> None:
        if self._active_widget is not widget:
            return
        self._destroy_tip()

        win = tk.Toplevel(self.root)
        win.wm_overrideredirect(True)
        win.configure(bg=BORDER_SUBTLE)

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        frame = tk.Frame(win, bg="#1D2638", padx=10, pady=7)
        frame.pack(padx=1, pady=1)

        lbl = tk.Label(
            frame,
            text=text,
            bg="#1D2638",
            fg=TEXT_PRIMARY,
            font=("Segoe UI", 9),
            justify=tk.LEFT,
            wraplength=340,
        )
        lbl.pack()

        win.update_idletasks()
        w_req = win.winfo_reqwidth()
        h_req = win.winfo_reqheight()
        pos_x = min(max(8, x), max(8, screen_w - w_req - 12))
        pos_y = min(max(8, y), max(8, screen_h - h_req - 12))
        win.wm_geometry(f"+{pos_x}+{pos_y}")
        self._tip_win = win

    def _hide(self, widget: tk.Widget | None = None) -> None:
        if widget is not None and self._active_widget not in (None, widget):
            return
        self._active_widget = None
        self._cancel_timer()
        self._destroy_tip()

    def _cancel_timer(self) -> None:
        if self._after_id is not None:
            try:
                self.root.after_cancel(self._after_id)
            except Exception:
                pass
            self._after_id = None

    def _destroy_tip(self) -> None:
        if self._tip_win is not None:
            try:
                self._tip_win.destroy()
            except Exception:
                pass
            self._tip_win = None


class ModernButton(tk.Label):
    """Botón limpio con efecto hover sin bordes clásicos de Tkinter."""

    def __init__(
        self,
        parent: tk.Widget,
        text: str,
        command,
        tooltip: str = "",
        tooltip_mgr: TooltipManager | None = None,
        bg: str = ACCENT_SLATE,
        hover_bg: str = ACCENT_SLATE_H,
        fg: str = "#FFFFFF",
        font_size: int = 10,
        padx: int = 14,
        pady: int = 8,
    ) -> None:
        super().__init__(
            parent,
            text=text,
            bg=bg,
            fg=fg,
            font=("Segoe UI", font_size, "bold"),
            padx=padx,
            pady=pady,
            cursor="hand2",
        )
        self._bg = bg
        self._hover_bg = hover_bg
        self._command = command
        self._enabled = True

        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_click)

        if tooltip and tooltip_mgr:
            tooltip_mgr.attach(self, tooltip)

    def _on_enter(self, _event) -> None:
        if self._enabled:
            self.config(bg=self._hover_bg)

    def _on_leave(self, _event) -> None:
        if self._enabled:
            self.config(bg=self._bg)

    def _on_click(self, _event) -> None:
        if self._enabled and callable(self._command):
            self._command()

    def set_enabled(self, enabled: bool) -> None:
        self._enabled = enabled
        if enabled:
            self.config(bg=self._bg, fg="#FFFFFF", cursor="hand2")
        else:
            self.config(bg="#202837", fg="#64748B", cursor="arrow")


class AccountRepairApp:
    def __init__(self, root: tk.Tk, icon_path: str | None = None) -> None:
        self.root = root
        self.lang = "es"
        self.busy = False
        self.buttons: list[ModernButton] = []
        self.tooltips = TooltipManager(root)
        self._last_detected_user = ""

        self.root.geometry("940x730")
        self.root.minsize(790, 600)
        self.root.configure(bg=BG_MAIN)

        if icon_path and os.path.exists(icon_path):
            try:
                self.root.iconbitmap(icon_path)
            except Exception:
                pass

        self._build_ui()
        self.apply_language("es")
        self._check_admin_status()
        self.detect_user_action(silent=True)

    def _t(self, key: str) -> str:
        return TRANSLATIONS[self.lang][key]

    def _make_card(
        self,
        parent: tk.Widget,
        accent_color: str = ACCENT_BLUE,
        pady: tuple[int, int] = (0, 10),
    ) -> tuple[tk.Frame, tk.Frame]:
        """Crea una tarjeta moderna con franja lateral de color suave."""
        outer = tk.Frame(
            parent,
            bg=BG_CARD,
            highlightbackground=BORDER_SUBTLE,
            highlightthickness=1,
        )
        outer.pack(fill=tk.X, pady=pady)

        stripe = tk.Frame(outer, bg=accent_color, width=4)
        stripe.pack(side=tk.LEFT, fill=tk.Y)

        inner = tk.Frame(outer, bg=BG_CARD, padx=14, pady=12)
        inner.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        return outer, inner

    def _switch_tab(self, tab_name: str) -> None:
        self.tooltips._hide()
        if tab_name == "repair":
            self.tab_guide_view.pack_forget()
            self.tab_repair_view.pack(fill=tk.BOTH, expand=True)
            self.tab_btn_repair.config(bg=BG_CARD, fg=ACCENT_BLUE)
            self.tab_btn_guide.config(bg=BG_TAB_INACTIVE, fg=TEXT_MUTED)
        else:
            self.tab_repair_view.pack_forget()
            self.tab_guide_view.pack(fill=tk.BOTH, expand=True)
            self.tab_btn_guide.config(bg=BG_CARD, fg=ACCENT_MINT)
            self.tab_btn_repair.config(bg=BG_TAB_INACTIVE, fg=TEXT_MUTED)

    def _build_ui(self) -> None:
        container = tk.Frame(self.root, bg=BG_MAIN, padx=16, pady=12)
        container.pack(fill=tk.BOTH, expand=True)

        # Encabezado: Título + Firma JUALARD + Selector ES/EN + Badge Admin
        header = tk.Frame(container, bg=BG_MAIN)
        header.pack(fill=tk.X, pady=(0, 10))

        title_block = tk.Frame(header, bg=BG_MAIN)
        title_block.pack(side=tk.LEFT)

        self.lbl_app_title = tk.Label(
            title_block,
            text="",
            bg=BG_MAIN,
            fg=TEXT_PRIMARY,
            font=("Segoe UI", 16, "bold"),
        )
        self.lbl_app_title.pack(anchor=tk.W)

        self.lbl_author = tk.Label(
            title_block,
            text="",
            bg=BG_MAIN,
            fg=ACCENT_BLUE,
            font=("Segoe UI", 9, "bold"),
        )
        self.lbl_author.pack(anchor=tk.W)

        right_hdr = tk.Frame(header, bg=BG_MAIN)
        right_hdr.pack(side=tk.RIGHT)

        lang_box = tk.Frame(
            right_hdr,
            bg=BG_CARD,
            highlightbackground=BORDER_SUBTLE,
            highlightthickness=1,
            padx=3,
            pady=3,
        )
        lang_box.pack(side=tk.LEFT, padx=(0, 8))

        self.lang_btn_es = tk.Label(
            lang_box,
            text="ES",
            bg=ACCENT_BLUE_H,
            fg="#FFFFFF",
            font=("Segoe UI", 8, "bold"),
            padx=8,
            pady=3,
            cursor="hand2",
        )
        self.lang_btn_es.pack(side=tk.LEFT)
        self.lang_btn_es.bind("<Button-1>", lambda _e: self.apply_language("es"))

        self.lang_btn_en = tk.Label(
            lang_box,
            text="EN",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 8, "bold"),
            padx=8,
            pady=3,
            cursor="hand2",
        )
        self.lang_btn_en.pack(side=tk.LEFT)
        self.lang_btn_en.bind("<Button-1>", lambda _e: self.apply_language("en"))

        self.admin_pill = tk.Label(
            right_hdr,
            text="",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=5,
        )
        self.admin_pill.pack(side=tk.LEFT)

        # Barra de pestañas
        tab_bar = tk.Frame(container, bg=BG_MAIN)
        tab_bar.pack(fill=tk.X, pady=(0, 10))

        self.tab_btn_repair = tk.Label(
            tab_bar,
            text="",
            bg=BG_CARD,
            fg=ACCENT_BLUE,
            font=("Segoe UI", 10, "bold"),
            padx=16,
            pady=7,
            cursor="hand2",
        )
        self.tab_btn_repair.pack(side=tk.LEFT, padx=(0, 6))
        self.tab_btn_repair.bind("<Button-1>", lambda _e: self._switch_tab("repair"))

        self.tab_btn_guide = tk.Label(
            tab_bar,
            text="",
            bg=BG_TAB_INACTIVE,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10, "bold"),
            padx=16,
            pady=7,
            cursor="hand2",
        )
        self.tab_btn_guide.pack(side=tk.LEFT)
        self.tab_btn_guide.bind("<Button-1>", lambda _e: self._switch_tab("guide"))

        body_holder = tk.Frame(container, bg=BG_MAIN)
        body_holder.pack(fill=tk.BOTH, expand=True)

        # --- PESTAÑA 1: CONSOLA Y REPARACIÓN ---
        self.tab_repair_view = tk.Frame(body_holder, bg=BG_MAIN)
        self.tab_repair_view.pack(fill=tk.BOTH, expand=True)

        # Tarjeta 1: Cuenta objetivo
        _, card_user = self._make_card(self.tab_repair_view, ACCENT_BLUE, pady=(0, 10))
        self.lbl_card_user = tk.Label(
            card_user,
            text="",
            bg=BG_CARD,
            fg=ACCENT_BLUE,
            font=("Segoe UI", 9, "bold"),
        )
        self.lbl_card_user.pack(anchor=tk.W, pady=(0, 6))

        user_row = tk.Frame(card_user, bg=BG_CARD)
        user_row.pack(fill=tk.X)

        self.lbl_user_input = tk.Label(
            user_row,
            text="",
            bg=BG_CARD,
            fg=TEXT_PRIMARY,
            font=("Segoe UI", 10),
        )
        self.lbl_user_input.pack(side=tk.LEFT, padx=(0, 10))

        input_wrap = tk.Frame(
            user_row,
            bg=BG_INPUT,
            highlightbackground=BORDER_SUBTLE,
            highlightthickness=1,
            padx=6,
            pady=4,
        )
        input_wrap.pack(side=tk.LEFT)

        self.user_entry = tk.Entry(
            input_wrap,
            width=26,
            bg=BG_INPUT,
            fg=TEXT_PRIMARY,
            insertbackground=ACCENT_BLUE,
            relief=tk.FLAT,
            font=("Segoe UI", 10),
        )
        self.user_entry.pack()

        self.btn_detect = ModernButton(
            user_row,
            text="",
            command=lambda: self.detect_user_action(silent=False),
            tooltip_mgr=self.tooltips,
            bg="#1B365D",
            hover_bg="#2563EB",
            font_size=9,
            padx=12,
            pady=6,
        )
        self.btn_detect.pack(side=tk.LEFT, padx=(10, 0))

        self.detected_hint = tk.Label(
            user_row,
            text="",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 9),
        )
        self.detected_hint.pack(side=tk.LEFT, padx=(12, 0))

        # Tarjeta 2: Acciones de diagnóstico y reparación
        _, card_actions = self._make_card(self.tab_repair_view, ACCENT_MINT, pady=(0, 10))
        self.lbl_card_actions = tk.Label(
            card_actions,
            text="",
            bg=BG_CARD,
            fg=ACCENT_MINT,
            font=("Segoe UI", 9, "bold"),
        )
        self.lbl_card_actions.pack(anchor=tk.W, pady=(0, 8))

        row_a = tk.Frame(card_actions, bg=BG_CARD)
        row_a.pack(fill=tk.X, pady=(0, 8))

        self.btn_repair_user = ModernButton(
            row_a,
            text="",
            command=lambda: self._run_async(self.repair_user_full),
            tooltip_mgr=self.tooltips,
            bg=ACCENT_VIOLET_H,
            hover_bg=ACCENT_VIOLET,
            fg="#FFFFFF",
        )
        self.btn_repair_user.pack(side=tk.LEFT, padx=(0, 8))

        self.btn_auto = ModernButton(
            row_a,
            text="",
            command=lambda: self._run_async(self.auto_repair_account),
            tooltip_mgr=self.tooltips,
            bg=ACCENT_BLUE_H,
            hover_bg=ACCENT_BLUE,
            fg="#FFFFFF",
        )
        self.btn_auto.pack(side=tk.LEFT, padx=(0, 8))

        self.btn_diag = ModernButton(
            row_a,
            text="",
            command=lambda: self._run_async(self.diagnose_account),
            tooltip_mgr=self.tooltips,
            bg=ACCENT_MINT_H,
            hover_bg=ACCENT_MINT,
            fg="#FFFFFF",
        )
        self.btn_diag.pack(side=tk.LEFT, padx=(0, 8))

        self.btn_enable = ModernButton(
            row_a,
            text="",
            command=lambda: self._run_async(self.enable_account),
            tooltip_mgr=self.tooltips,
            bg=ACCENT_AMBER_H,
            hover_bg=ACCENT_AMBER,
            fg="#FFFFFF",
        )
        self.btn_enable.pack(side=tk.LEFT)

        row_b = tk.Frame(card_actions, bg=BG_CARD)
        row_b.pack(fill=tk.X)

        self.btn_create = ModernButton(
            row_b,
            text="",
            command=lambda: self._run_async(self.create_local_user),
            tooltip_mgr=self.tooltips,
            bg=ACCENT_SLATE,
            hover_bg=ACCENT_SLATE_H,
            font_size=9,
            padx=12,
            pady=6,
        )
        self.btn_create.pack(side=tk.LEFT, padx=(0, 8))

        self.btn_svc = ModernButton(
            row_b,
            text="",
            command=lambda: self._run_async(self.check_profile_services),
            tooltip_mgr=self.tooltips,
            bg=ACCENT_SLATE,
            hover_bg=ACCENT_SLATE_H,
            font_size=9,
            padx=12,
            pady=6,
        )
        self.btn_svc.pack(side=tk.LEFT, padx=(0, 8))

        self.btn_users = ModernButton(
            row_b,
            text="",
            command=lambda: self._run_async(self.list_users),
            tooltip_mgr=self.tooltips,
            bg=ACCENT_SLATE,
            hover_bg=ACCENT_SLATE_H,
            font_size=9,
            padx=12,
            pady=6,
        )
        self.btn_users.pack(side=tk.LEFT, padx=(0, 8))

        self.btn_sfc = ModernButton(
            row_b,
            text="",
            command=lambda: self._run_async(self.repair_system),
            tooltip_mgr=self.tooltips,
            bg=ACCENT_SLATE,
            hover_bg=ACCENT_SLATE_H,
            font_size=9,
            padx=12,
            pady=6,
        )
        self.btn_sfc.pack(side=tk.LEFT)

        self.buttons = [
            self.btn_detect,
            self.btn_repair_user,
            self.btn_auto,
            self.btn_diag,
            self.btn_enable,
            self.btn_create,
            self.btn_svc,
            self.btn_users,
            self.btn_sfc,
        ]

        # Tarjeta 3: Consola de resultados
        log_outer = tk.Frame(
            self.tab_repair_view,
            bg=BG_CARD,
            highlightbackground=BORDER_SUBTLE,
            highlightthickness=1,
        )
        log_outer.pack(fill=tk.BOTH, expand=True)

        tk.Frame(log_outer, bg=ACCENT_AMBER, width=4).pack(side=tk.LEFT, fill=tk.Y)

        card_log = tk.Frame(log_outer, bg=BG_CARD, padx=14, pady=12)
        card_log.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        log_top = tk.Frame(card_log, bg=BG_CARD)
        log_top.pack(fill=tk.X, pady=(0, 8))

        self.lbl_card_log = tk.Label(
            log_top,
            text="",
            bg=BG_CARD,
            fg=ACCENT_AMBER,
            font=("Segoe UI", 9, "bold"),
        )
        self.lbl_card_log.pack(side=tk.LEFT)

        self.lbl_work_status = tk.Label(
            log_top,
            text="",
            bg=BG_CARD,
            fg=ACCENT_MINT,
            font=("Segoe UI", 9, "bold"),
        )
        self.lbl_work_status.pack(side=tk.LEFT, padx=(12, 0))

        self.btn_clear = ModernButton(
            log_top,
            text="",
            command=self.clear_log,
            tooltip_mgr=self.tooltips,
            bg="#232C3D",
            hover_bg="#323F57",
            font_size=9,
            padx=10,
            pady=4,
        )
        self.btn_clear.pack(side=tk.RIGHT)

        self.btn_save = ModernButton(
            log_top,
            text="",
            command=self.save_report,
            tooltip_mgr=self.tooltips,
            bg="#232C3D",
            hover_bg="#323F57",
            font_size=9,
            padx=10,
            pady=4,
        )
        self.btn_save.pack(side=tk.RIGHT, padx=(0, 6))

        self.log_box = scrolledtext.ScrolledText(
            card_log,
            wrap=tk.WORD,
            bg=BG_LOG,
            fg=TEXT_PRIMARY,
            insertbackground=ACCENT_BLUE,
            selectbackground="#1E3A5F",
            relief=tk.FLAT,
            font=("Consolas", 9),
            padx=10,
            pady=10,
        )
        self.log_box.pack(fill=tk.BOTH, expand=True)

        # --- PESTAÑA 2: GUÍA DETALLADA ---
        self.tab_guide_view = tk.Frame(body_holder, bg=BG_MAIN)
        self._build_guide_tab(self.tab_guide_view)

        # Pie de ventana con firma JUALARD
        footer = tk.Frame(container, bg=BG_MAIN)
        footer.pack(fill=tk.X, pady=(8, 0))
        self.lbl_footer = tk.Label(
            footer,
            text="",
            bg=BG_MAIN,
            fg=TEXT_MUTED,
            font=("Segoe UI", 8),
        )
        self.lbl_footer.pack(side=tk.LEFT)

    def _build_guide_tab(self, parent: tk.Frame) -> None:
        _, outer = self._make_card(parent, ACCENT_MINT, pady=(0, 0))
        outer.master.pack_configure(fill=tk.BOTH, expand=True)

        self.lbl_guide_title = tk.Label(
            outer,
            text="",
            bg=BG_CARD,
            fg=ACCENT_MINT,
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_guide_title.pack(anchor=tk.W, pady=(0, 4))

        self.lbl_guide_sub = tk.Label(
            outer,
            text="",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 9),
        )
        self.lbl_guide_sub.pack(anchor=tk.W, pady=(0, 10))

        self.guide_box = scrolledtext.ScrolledText(
            outer,
            wrap=tk.WORD,
            bg=BG_LOG,
            fg=TEXT_PRIMARY,
            relief=tk.FLAT,
            font=("Segoe UI", 9),
            padx=14,
            pady=12,
        )
        self.guide_box.pack(fill=tk.BOTH, expand=True)
        self.guide_box.tag_config("title", foreground=ACCENT_BLUE, font=("Segoe UI", 10, "bold"))
        self.guide_box.tag_config("label", foreground=ACCENT_AMBER, font=("Segoe UI", 9, "bold"))
        self.guide_box.tag_config("body", foreground=TEXT_PRIMARY, font=("Segoe UI", 9))
        self.guide_box.tag_config("sep", foreground=BORDER_SUBTLE, font=("Segoe UI", 9))
        self._populate_guide_box()

    def _populate_guide_box(self) -> None:
        self.guide_box.config(state=tk.NORMAL)
        self.guide_box.delete("1.0", tk.END)
        items = self._t("guide_items")
        for idx, (title, what_it_does, when_to_use) in enumerate(items):
            self.guide_box.insert(tk.END, f"{title}\n", "title")
            self.guide_box.insert(tk.END, self._t("guide_what"), "label")
            self.guide_box.insert(tk.END, f"{what_it_does}\n", "body")
            self.guide_box.insert(tk.END, self._t("guide_when"), "label")
            self.guide_box.insert(tk.END, f"{when_to_use}\n", "body")
            if idx < len(items) - 1:
                self.guide_box.insert(tk.END, "─" * 78 + "\n\n", "sep")
        self.guide_box.config(state=tk.DISABLED)

    def apply_language(self, lang: str) -> None:
        if lang not in TRANSLATIONS:
            return
        self.lang = lang
        self.root.title(self._t("window_title"))
        self.lbl_app_title.config(text=self._t("app_title"))
        self.lbl_author.config(text=self._t("author_line"))
        self.tab_btn_repair.config(text=self._t("tab_repair"))
        self.tab_btn_guide.config(text=self._t("tab_guide"))
        self.lbl_card_user.config(text=self._t("card_user"))
        self.lbl_user_input.config(text=self._t("user_label"))
        self.btn_detect.config(text=self._t("btn_detect"))
        self.lbl_card_actions.config(text=self._t("card_actions"))
        self.btn_repair_user.config(text=self._t("btn_repair_user"))
        self.btn_auto.config(text=self._t("btn_auto"))
        self.btn_diag.config(text=self._t("btn_diag"))
        self.btn_enable.config(text=self._t("btn_enable"))
        self.btn_create.config(text=self._t("btn_create"))
        self.btn_svc.config(text=self._t("btn_svc"))
        self.btn_users.config(text=self._t("btn_users"))
        self.btn_sfc.config(text=self._t("btn_sfc"))
        self.lbl_card_log.config(text=self._t("card_log"))
        self.btn_save.config(text=self._t("btn_save"))
        self.btn_clear.config(text=self._t("btn_clear"))
        self.lbl_footer.config(text=self._t("footer"))
        self.lbl_guide_title.config(text=self._t("guide_header"))
        self.lbl_guide_sub.config(text=self._t("guide_sub"))

        if lang == "es":
            self.lang_btn_es.config(bg=ACCENT_BLUE_H, fg="#FFFFFF")
            self.lang_btn_en.config(bg=BG_CARD, fg=TEXT_MUTED)
        else:
            self.lang_btn_en.config(bg=ACCENT_BLUE_H, fg="#FFFFFF")
            self.lang_btn_es.config(bg=BG_CARD, fg=TEXT_MUTED)

        if self._last_detected_user:
            self.detected_hint.config(
                text=self._t("detected_ok").format(user=self._last_detected_user),
                fg=ACCENT_MINT,
            )
        else:
            self.detected_hint.config(text=self._t("detected_init"), fg=TEXT_MUTED)

        self.lbl_work_status.config(
            text=self._t("status_busy") if self.busy else self._t("status_ready"),
            fg=ACCENT_AMBER if self.busy else ACCENT_MINT,
        )

        self.tooltips.attach(self.tab_btn_repair, self._t("tab_repair_tip"))
        self.tooltips.attach(self.tab_btn_guide, self._t("tab_guide_tip"))
        self.tooltips.attach(self.user_entry, self._t("user_entry_tip"))
        self.tooltips.attach(self.btn_detect, self._t("btn_detect_tip"))
        self.tooltips.attach(self.btn_repair_user, self._t("btn_repair_user_tip"))
        self.tooltips.attach(self.btn_auto, self._t("btn_auto_tip"))
        self.tooltips.attach(self.btn_diag, self._t("btn_diag_tip"))
        self.tooltips.attach(self.btn_enable, self._t("btn_enable_tip"))
        self.tooltips.attach(self.btn_create, self._t("btn_create_tip"))
        self.tooltips.attach(self.btn_svc, self._t("btn_svc_tip"))
        self.tooltips.attach(self.btn_users, self._t("btn_users_tip"))
        self.tooltips.attach(self.btn_sfc, self._t("btn_sfc_tip"))
        self.tooltips.attach(self.btn_save, self._t("btn_save_tip"))
        self.tooltips.attach(self.btn_clear, self._t("btn_clear_tip"))

        self._populate_guide_box()

    def detect_user_action(self, silent: bool = False) -> None:
        user = detect_current_user()
        if user and is_valid_username(user):
            self._last_detected_user = user
            self.user_entry.delete(0, tk.END)
            self.user_entry.insert(0, user)
            self.detected_hint.config(
                text=self._t("detected_ok").format(user=user), fg=ACCENT_MINT
            )
            if not silent:
                self.log(self._t("detected_log_ok").format(user=user))
        else:
            self._last_detected_user = ""
            self.detected_hint.config(text=self._t("detected_none"), fg=ACCENT_AMBER)
            if not silent:
                self.log(self._t("detected_log_none"))

    def _set_buttons_state(self, enabled: bool) -> None:
        for btn in self.buttons:
            btn.set_enabled(enabled)

    def _run_async(self, func) -> None:
        if self.busy:
            return
        self.tooltips._hide()
        self.busy = True
        self.lbl_work_status.config(text=self._t("status_busy"), fg=ACCENT_AMBER)
        self._set_buttons_state(False)

        def worker():
            try:
                func()
            finally:
                self.root.after(0, self._finish_async)

        threading.Thread(target=worker, daemon=True).start()

    def _finish_async(self) -> None:
        self.busy = False
        self.lbl_work_status.config(text=self._t("status_ready"), fg=ACCENT_MINT)
        self._set_buttons_state(True)

    def _check_admin_status(self) -> None:
        if is_admin():
            self.admin_pill.config(text=self._t("admin_active"), fg=ACCENT_MINT)
            self.log(self._t("admin_log_ok").format(author=AUTHOR_NAME) + "\n")
        else:
            self.admin_pill.config(text=self._t("admin_inactive"), fg=DANGER_SOFT)
            self.log(self._t("admin_log_warn") + "\n")

    def log(self, text: str) -> None:
        clean = sanitize_display_text(text)

        def _append():
            self.log_box.insert(tk.END, clean + "\n")
            self.log_box.see(tk.END)

        self.root.after(0, _append)

    def clear_log(self) -> None:
        self.log_box.delete("1.0", tk.END)

    def _get_username(self) -> str | None:
        name = self.user_entry.get().strip()
        if not name:
            self.root.after(
                0,
                lambda: messagebox.showwarning(
                    self._t("warn_empty_title"), self._t("warn_empty_msg")
                ),
            )
            return None
        if not is_valid_username(name):
            self.root.after(
                0,
                lambda: messagebox.showwarning(
                    self._t("warn_invalid_title"), self._t("warn_invalid_msg")
                ),
            )
            return None
        return name

    def save_report(self) -> None:
        content = self.log_box.get("1.0", tk.END).strip()
        if not content:
            messagebox.showinfo(self._t("info_nodata_title"), self._t("info_nodata_msg"))
            return
        stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        header_txt = (
            self._t("report_header").format(
                version=APP_VERSION,
                author=AUTHOR_NAME,
                date=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            )
            + ("=" * 60)
            + "\n\n"
        )
        path = filedialog.asksaveasfilename(
            title=self._t("save_dialog_title"),
            defaultextension=".txt",
            initialfile=f"reporte_cuenta_{stamp}.txt",
            filetypes=[("Archivo de texto", "*.txt"), ("Todos los archivos", "*.*")],
        )
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(header_txt + content + "\n")
            messagebox.showinfo(
                self._t("saved_title"), self._t("saved_msg").format(path=path)
            )

    def repair_user_full(self) -> None:
        """Hallazgo y reparación integral de fallos habituales de cuenta local y perfil."""
        user = self._get_username()
        if not user:
            return

        self.log(f"================ 🛠️ REPARAR USUARIO: '{user}' ================")
        fixes_applied = 0
        findings: list[str] = []

        # 1. Revisar existencia y estado de cuenta local
        code_q, out_q = run_cmd(["net", "user", user])
        if code_q != 0:
            findings.append("Cuenta local no encontrada o no legible en SAM local.")
            self.log("[HALLAZGO] Cuenta local no encontrada. Intentando crear cuenta local...")
            code_add, out_add = run_cmd(["net", "user", user, "/add"])
            self.log(out_add if out_add else f"Exit code: {code_add}")
            if code_add == 0:
                fixes_applied += 1
                self.log(f"[REPARADO] Cuenta local '{user}' creada.")
            else:
                self.log(
                    "[AVISO] No se pudo crear la cuenta local (puede requerir cuenta de dominio/red o política)."
                )
        else:
            self.log("[OK] Cuenta local encontrada.")
            if out_q:
                self.log(out_q)

        # 2. Habilitar / desbloquear estado activo de cuenta local
        code_act, out_act = run_cmd(["net", "user", user, "/active:yes"])
        if code_act == 0:
            fixes_applied += 1
            self.log(f"[REPARADO] Estado activo verificado/habilitado para '{user}'.")
        else:
            findings.append("No se pudo aplicar /active:yes (revisar políticas o cuenta de dominio).")
            self.log(out_act if out_act else f"Exit code: {code_act}")

        # 3. Revisar e iniciar servicios clave (ProfSvc y Schedule)
        for svc in ("ProfSvc", "Schedule"):
            _, st_out = run_cmd(["sc", "query", svc])
            if "RUNNING" not in st_out.upper():
                findings.append(f"Servicio {svc} detenido.")
                self.log(f"[HALLAZGO] Servicio {svc} detenido. Iniciando...")
                code_st, start_out = run_cmd(["sc", "start", svc])
                self.log(start_out if start_out else f"Exit code: {code_st}")
                if code_st == 0:
                    fixes_applied += 1
                    self.log(f"[REPARADO] Servicio {svc} iniciado.")
            else:
                self.log(f"[OK] Servicio {svc} en ejecución.")

        # 4. Revisar carpeta de perfil y carpetas relacionadas (.bak / TEMP)
        profile_dir = safe_profile_path(user)
        if profile_dir and os.path.isdir(profile_dir):
            self.log(f"[OK] Carpeta de perfil presente: {profile_dir}")
        else:
            findings.append(f"Sin carpeta de perfil activa en C:\\Users\\{user}.")
            self.log(f"[HALLAZGO] No existe carpeta en C:\\Users\\{user} (se creará al iniciar sesión).")

        related = find_related_profile_folders(user)
        if related:
            self.log("[INFO] Carpetas relacionadas detectadas en C:\\Users:")
            for item in related:
                self.log(f"  - {item}")

        # 5. Revisar eventos recientes del Sistema relacionados con cuentas/perfiles
        ps_cmd = (
            "[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; "
            "Get-WinEvent -LogName System -MaxEvents 12 -ErrorAction SilentlyContinue | "
            "Where-Object { $_.Message -match 'bloque|lock|account|logon|perfil|profile' } | "
            "ForEach-Object { "
            "$fecha = $_.TimeCreated.ToString('dd/MM/yyyy HH:mm:ss'); "
            "$msg = ($_.Message -replace '\\s+', ' ').Trim(); "
            "if ($msg.Length -gt 160) { $msg = $msg.Substring(0, 160) + '...' } "
            "\"[$fecha] ID $($_.Id): $msg\" "
            "}"
        )
        _, ev_out = run_cmd(["powershell", "-NoProfile", "-Command", ps_cmd], timeout=45)
        if ev_out:
            self.log("--- Eventos recientes relevantes (Sistema) ---")
            self.log(ev_out[:2200])

        self.log(
            f"Resumen -> Hallazgos: {len(findings)} | Acciones aplicadas: {fixes_applied}"
        )
        self.log("========================================================\n")

    def list_users(self) -> None:
        self.log("=== 📋 net user ===")
        code, out = run_cmd(["net", "user"])
        self.log(out if out else f"Exit code: {code}")

    def diagnose_account(self) -> None:
        user = self._get_username()
        if not user:
            return
        self.log(f"=== 🔍 '{user}' ===")
        code, out = run_cmd(["net", "user", user])
        self.log(out if out else f"Exit code: {code}")

        profile_dir = safe_profile_path(user)
        if profile_dir and os.path.isdir(profile_dir):
            self.log(f"[OK] {profile_dir}")
        else:
            self.log(f"[INFO] C:\\Users\\{user}")

        ps_cmd = (
            "[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; "
            "Get-WinEvent -LogName System -MaxEvents 12 -ErrorAction SilentlyContinue | "
            "Where-Object { $_.Message -match 'bloque|lock|account|logon|perfil|profile' } | "
            "ForEach-Object { "
            "$fecha = $_.TimeCreated.ToString('dd/MM/yyyy HH:mm:ss'); "
            "$msg = ($_.Message -replace '\\s+', ' ').Trim(); "
            "if ($msg.Length -gt 180) { $msg = $msg.Substring(0, 180) + '...' } "
            "\"[$fecha] ID $($_.Id) ($($_.LevelDisplayName)): $msg\" "
            "}"
        )
        _, ev_out = run_cmd(["powershell", "-NoProfile", "-Command", ps_cmd], timeout=45)
        if ev_out:
            self.log("--- System ---")
            self.log(ev_out[:2500])

    def enable_account(self) -> None:
        user = self._get_username()
        if not user:
            return
        self.log(f"=== 🔓 /active:yes '{user}' ===")
        code, out = run_cmd(["net", "user", user, "/active:yes"])
        self.log(out if out else f"Exit code: {code}")

    def create_local_user(self) -> None:
        user = self._get_username()
        if not user:
            return
        self.log(f"=== ➕ /add '{user}' ===")
        code, out = run_cmd(["net", "user", user, "/add"])
        self.log(out if out else f"Exit code: {code}")
        if code == 0:
            _, out2 = run_cmd(["net", "user", user, "/active:yes"])
            if out2:
                self.log(out2)

    def check_profile_services(self) -> None:
        self.log("=== 🔄 ProfSvc & Schedule ===")
        for svc in ("ProfSvc", "Schedule"):
            _, st_out = run_cmd(["sc", "query", svc])
            self.log(f"--- {svc} ---")
            self.log(st_out)
            if "RUNNING" not in st_out.upper():
                _, start_out = run_cmd(["sc", "start", svc])
                self.log(start_out)

    def auto_repair_account(self) -> None:
        user = self._get_username()
        if not user:
            return
        self.log(f"================ ⚡ '{user}' ================")
        code_q, out_q = run_cmd(["net", "user", user])
        if code_q != 0:
            self.log(out_q)
            code_add, out_add = run_cmd(["net", "user", user, "/add"])
            self.log(out_add)
            if code_add != 0:
                return

        code_act, out_act = run_cmd(["net", "user", user, "/active:yes"])
        self.log(out_act if out_act else f"Exit code: {code_act}")

        _, st_prof = run_cmd(["sc", "query", "ProfSvc"])
        if "RUNNING" not in st_prof.upper():
            _, start_prof = run_cmd(["sc", "start", "ProfSvc"])
            self.log(start_prof)

        profile_dir = safe_profile_path(user)
        if profile_dir and os.path.isdir(profile_dir):
            self.log(f"[OK] {profile_dir}")
        else:
            self.log(f"[INFO] C:\\Users\\{user}")

        self.log("============================================\n")

    def repair_system(self) -> None:
        self.log("=== 🩺 SFC + DISM ===")
        code_sfc, out_sfc = run_cmd(["sfc", "/scannow"], timeout=900)
        self.log(out_sfc if out_sfc else f"SFC code: {code_sfc}")

        code_dism, out_dism = run_cmd(
            ["DISM", "/Online", "/Cleanup-Image", "/RestoreHealth"], timeout=1200
        )
        self.log(out_dism if out_dism else f"DISM code: {code_dism}")
        self.log("====================\n")


def main() -> None:
    enable_dpi_awareness()
    icon_path = ensure_icon_file()

    if not is_admin() and os.name == "nt":
        params = " ".join([f'"{arg}"' for arg in sys.argv])
        ctypes.windll.shell32.ShellExecuteW(
            None, "runas", sys.executable, params, None, 1
        )
        sys.exit(0)

    root = tk.Tk()
    AccountRepairApp(root, icon_path=icon_path)
    root.mainloop()


if __name__ == "__main__":
    main()