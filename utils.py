"""
Utility helpers: logging, colors, and shared constants.
"""

import os
import sys
from datetime import datetime


# ──────────────────────────────────────────────
#  Terminal Colors (cross-platform safe)
# ──────────────────────────────────────────────

class Colors:
    """ANSI escape codes for terminal colors."""

    _enabled = True

    @classmethod
    def _init(cls):
        """Enable ANSI on Windows 10+ and detect dumb terminals."""
        if os.name == "nt":
            try:
                import ctypes
                kernel32 = ctypes.windll.kernel32
                kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
            except Exception:
                cls._enabled = False
        if not sys.stdout.isatty():
            cls._enabled = False

    # Colors (will be overridden to "" if disabled)
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"


# Initialize on import
Colors._init()
if not Colors._enabled:
    for attr in ["RESET", "BOLD", "DIM", "RED", "GREEN", "YELLOW",
                 "BLUE", "MAGENTA", "CYAN", "WHITE"]:
        setattr(Colors, attr, "")


# ──────────────────────────────────────────────
#  Logger
# ──────────────────────────────────────────────

class Logger:
    """Simple, colourful console logger."""

    def __init__(self, module_name: str = "DevToolBox"):
        self.module = module_name

    def _timestamp(self) -> str:
        return datetime.now().strftime("%H:%M:%S")

    def info(self, msg: str):
        print(f"  {Colors.GREEN}[✔ {self._timestamp()}]{Colors.RESET} "
              f"{Colors.DIM}({self.module}){Colors.RESET} {msg}")

    def warn(self, msg: str):
        print(f"  {Colors.YELLOW}[⚠ {self._timestamp()}]{Colors.RESET} "
              f"{Colors.DIM}({self.module}){Colors.RESET} {msg}")

    def error(self, msg: str):
        print(f"  {Colors.RED}[✖ {self._timestamp()}]{Colors.RESET} "
              f"{Colors.DIM}({self.module}){Colors.RESET} {msg}")

    def step(self, msg: str):
        print(f"  {Colors.CYAN}[→ {self._timestamp()}]{Colors.RESET} "
              f"{Colors.DIM}({self.module}){Colors.RESET} {msg}")


# ──────────────────────────────────────────────
#  Banner
# ──────────────────────────────────────────────

def banner() -> str:
    """Return the ASCII art banner."""
    c = Colors
    return f"""
{c.CYAN}  ╔══════════════════════════════════════════════════════════╗
  ║   ____            _____           _ ____                ║
  ║  |  _ \\  _____   |_   _|__   ___ | | __ )  _____  __   ║
  ║  | | | |/ _ \\ \\ / /| |/ _ \\ / _ \\| |  _ \\ / _ \\ \\/ /   ║
  ║  | |_| |  __/\\ V / | | (_) | (_) | | |_) | (_) >  <    ║
  ║  |____/ \\___| \\_/  |_|\\___/ \\___/|_|____/ \\___/_/\\_\\   ║
  ║                                                          ║
  ║  Cross-Platform System Admin & Dev Toolkit   v1.0.0      ║
  ╚══════════════════════════════════════════════════════════╝{c.RESET}"""


# ──────────────────────────────────────────────
#  Helpers
# ──────────────────────────────────────────────

def format_bytes(size: int) -> str:
    """Convert bytes to a human-readable string."""
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if abs(size) < 1024.0:
            return f"{size:.1f} {unit}"
        size /= 1024.0
    return f"{size:.1f} PB"
