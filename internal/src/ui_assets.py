from __future__ import annotations

import base64
import ctypes
import io
import sys
from pathlib import Path
from tkinter import PhotoImage

from PIL import Image, ImageDraw

WINDOWS_APP_USER_MODEL_ID = "ClintRamey.ImageDrop"
ICON_BACKGROUND = (33, 91, 79, 255)


def set_windows_app_identity() -> None:
    """Give the process a stable Windows taskbar identity before Tk creates a window."""
    if sys.platform != "win32":
        return
    try:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(WINDOWS_APP_USER_MODEL_ID)
    except Exception:
        # Windows identity is cosmetic; failure must never prevent conversion.
        pass


def _image_drop_icon(size: int) -> Image.Image:
    """Provisional geometric photo mark, replacing inherited personal artwork."""
    image = Image.new("RGBA", (256, 256), ICON_BACKGROUND)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((42, 48, 214, 208), radius=18, outline="white", width=12)
    draw.ellipse((145, 77, 173, 105), fill="white")
    draw.polygon(((58, 185), (105, 125), (140, 164), (163, 143), (199, 185)), fill="white")
    return image.resize((size, size), Image.Resampling.LANCZOS)


def apply_window_icon(window) -> None:
    """Use the photo mark for the title bar and taskbar without affecting startup."""
    try:
        buffer = io.BytesIO()
        _image_drop_icon(128).save(buffer, format="PNG")
        encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
        icon = PhotoImage(data=encoded)
        window.iconphoto(True, icon)
        window._image_drop_icon = icon
    except Exception:
        # Icon rendering is cosmetic and should never prevent the converter from opening.
        pass


def write_windows_icon(destination: str | Path) -> Path:
    """Generate the multi-size .ico used by PyInstaller and Inno Setup."""
    target = Path(destination)
    target.parent.mkdir(parents=True, exist_ok=True)
    _image_drop_icon(256).save(
        target,
        format="ICO",
        sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
    )
    return target
