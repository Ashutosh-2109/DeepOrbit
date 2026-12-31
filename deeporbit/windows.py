import ctypes
import sys
from ctypes import wintypes


def foreground_title() -> str:
    if sys.platform != "win32":
        raise OSError("Window inspection requires Windows")
    ui = ctypes.WinDLL("user32")
    ui.GetForegroundWindow.restype = wintypes.HWND
    ui.GetWindowTextW.argtypes = (wintypes.HWND, wintypes.LPWSTR, ctypes.c_int)
    hwnd = ui.GetForegroundWindow()
    buf = ctypes.create_unicode_buffer(4096)
    if not hwnd or not ui.GetWindowTextW(hwnd, buf, len(buf)):
        raise OSError("No readable foreground title")
    if ui.GetForegroundWindow() != hwnd:
        raise OSError("Focus changed during inspection")
    return buf.value
