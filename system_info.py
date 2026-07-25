"""
Module C: 系統資訊面板與快捷啟動  System Info Panel & Quick Launcher
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
- OS info, CPU, memory overview
- Quick-launch browser, file manager, terminal
"""

import os
import sys
import platform
import subprocess
import webbrowser
from pathlib import Path
from datetime import datetime

from modules.utils import Logger, Colors, format_bytes


class SystemInfoPanel:
    """Display system information and provide quick-launch shortcuts."""

    def __init__(self):
        self.logger = Logger("SysInfo")

    # ──────────────────────────────────────
    #  System Information
    # ──────────────────────────────────────

    def get_os_info(self) -> dict:
        """Return basic OS information."""
        info = {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine(),
            "processor": platform.processor() or "N/A",
            "python": platform.python_version(),
            "hostname": platform.node(),
        }
        return info

    def get_cpu_info(self) -> dict:
        """Return CPU info (cross-platform, stdlib only)."""
        info = {
            "logical_cores": os.cpu_count() or "N/A",
        }

        # Try to get load average (Unix)
        try:
            load = os.getloadavg()
            info["load_avg_1m"] = f"{load[0]:.2f}"
            info["load_avg_5m"] = f"{load[1]:.2f}"
            info["load_avg_15m"] = f"{load[2]:.2f}"
        except (OSError, AttributeError):
            info["load_avg_1m"] = "N/A (Windows)"

        return info

    def get_memory_info(self) -> dict:
        """Return memory info using platform-specific commands."""
        mem = {"total": "N/A", "available": "N/A", "used": "N/A"}

        system = platform.system()

        try:
            if system == "Linux":
                mem = self._parse_linux_meminfo()
            elif system == "Darwin":
                mem = self._parse_macos_meminfo()
            elif system == "Windows":
                mem = self._parse_windows_meminfo()
        except Exception:
            pass

        return mem

    def get_disk_info(self) -> dict:
        """Return disk usage for the root/current drive."""
        try:
            usage = os.statvfs("/") if os.name != "nt" else None
            if usage:
                total = usage.f_frsize * usage.f_blocks
                free = usage.f_frsize * usage.f_bavail
                used = total - free
                return {
                    "total": format_bytes(total),
                    "used": format_bytes(used),
                    "free": format_bytes(free),
                    "percent": f"{(used / total) * 100:.1f}%",
                }
            else:
                # Windows fallback
                import ctypes
                free_bytes = ctypes.c_ulonglong(0)
                total_bytes = ctypes.c_ulonglong(0)
                ctypes.windll.kernel32.GetDiskFreeSpaceExW(
                    "C:\\", None, ctypes.pointer(total_bytes),
                    ctypes.pointer(free_bytes)
                )
                total = total_bytes.value
                free = free_bytes.value
                used = total - free
                return {
                    "total": format_bytes(total),
                    "used": format_bytes(used),
                    "free": format_bytes(free),
                    "percent": f"{(used / total) * 100:.1f}%",
                }
        except Exception:
            return {"total": "N/A", "used": "N/A", "free": "N/A", "percent": "N/A"}

    # ──────────────────────────────────────
    #  Display
    # ──────────────────────────────────────

    def display_full_panel(self):
        """Print a formatted system information panel."""
        os_info = self.get_os_info()
        cpu_info = self.get_cpu_info()
        mem_info = self.get_memory_info()
        disk_info = self.get_disk_info()

        c = Colors
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print(f"""
{c.CYAN}  ┌──────────────────────────────────────────────────────┐
  │          🖥️  System Information Panel                 │
  │          系統資訊面板                                 │
  └──────────────────────────────────────────────────────┘{c.RESET}

  {c.BOLD}📅 時間 Time:{c.RESET}       {now}

  {c.BOLD}🖥️  作業系統 OS:{c.RESET}
     System:         {os_info['system']} {os_info['release']}
     Version:        {os_info['version'][:60]}
     Machine:        {os_info['machine']}
     Hostname:       {os_info['hostname']}
     Python:         {os_info['python']}

  {c.BOLD}⚙️  處理器 CPU:{c.RESET}
     Processor:      {os_info['processor'][:60]}
     Logical Cores:  {cpu_info['logical_cores']}
     Load Avg (1m):  {cpu_info['load_avg_1m']}

  {c.BOLD}🧠 記憶體 Memory:{c.RESET}
     Total:          {mem_info.get('total', 'N/A')}
     Used:           {mem_info.get('used', 'N/A')}
     Available:      {mem_info.get('available', 'N/A')}

  {c.BOLD}💽 磁碟 Disk (root):{c.RESET}
     Total:          {disk_info['total']}
     Used:           {disk_info['used']} ({disk_info['percent']})
     Free:           {disk_info['free']}
""")

    # ──────────────────────────────────────
    #  Quick Launchers
    # ──────────────────────────────────────

    def open_url(self, url: str):
        """Open a URL in the default browser."""
        try:
            if not url.startswith(("http://", "https://")):
                url = "https://" + url
            webbrowser.open(url)
            self.logger.info(f"已開啟瀏覽器: {url}")
        except Exception as e:
            self.logger.error(f"無法開啟瀏覽器: {e}")

    def open_file_manager(self, path: str = "."):
        """Open the native file manager at the given path."""
        target = str(Path(path).resolve())
        system = platform.system()

        try:
            if system == "Windows":
                os.startfile(target)
            elif system == "Darwin":
                subprocess.Popen(["open", target])
            else:
                subprocess.Popen(["xdg-open", target])
            self.logger.info(f"已開啟檔案管理器: {target}")
        except FileNotFoundError:
            self.logger.error("找不到檔案管理器程式。")
        except Exception as e:
            self.logger.error(f"無法開啟檔案管理器: {e}")

    def open_terminal(self):
        """Open a new terminal window."""
        system = platform.system()

        try:
            if system == "Windows":
                subprocess.Popen(["cmd", "/c", "start", "cmd"], shell=True)
            elif system == "Darwin":
                subprocess.Popen(["open", "-a", "Terminal"])
            else:
                # Try common Linux terminals in order
                for term in ("gnome-terminal", "konsole", "xfce4-terminal",
                             "xterm", "alacritty", "kitty"):
                    if self._command_exists(term):
                        subprocess.Popen([term])
                        self.logger.info(f"已開啟終端機: {term}")
                        return
                self.logger.error("找不到已安裝的終端機程式。")
                return
            self.logger.info("已開啟終端機。")
        except Exception as e:
            self.logger.error(f"無法開啟終端機: {e}")

    # ──────────────────────────────────────
    #  Internal helpers
    # ──────────────────────────────────────

    @staticmethod
    def _command_exists(cmd: str) -> bool:
        """Check if a command exists on the system PATH."""
        from shutil import which
        return which(cmd) is not None

    @staticmethod
    def _parse_linux_meminfo() -> dict:
        """Parse /proc/meminfo on Linux."""
        mem = {}
        with open("/proc/meminfo", "r") as f:
            for line in f:
                parts = line.split()
                if parts[0] == "MemTotal:":
                    mem["total"] = format_bytes(int(parts[1]) * 1024)
                elif parts[0] == "MemAvailable:":
                    mem["available"] = format_bytes(int(parts[1]) * 1024)
                elif parts[0] == "MemFree:":
                    mem_free_kb = int(parts[1])

        total_line = mem.get("total", "N/A")
        avail_line = mem.get("available", "N/A")

        # Compute "used" if we have numbers
        try:
            with open("/proc/meminfo", "r") as f:
                data = {}
                for line in f:
                    parts = line.split()
                    key = parts[0].rstrip(":")
                    data[key] = int(parts[1]) * 1024
            used = data["MemTotal"] - data.get("MemAvailable", data.get("MemFree", 0))
            mem["used"] = format_bytes(used)
        except Exception:
            mem["used"] = "N/A"

        return mem

    @staticmethod
    def _parse_macos_meminfo() -> dict:
        """Use sysctl and vm_stat on macOS."""
        mem = {}
        try:
            total = subprocess.check_output(
                ["sysctl", "-n", "hw.memsize"], text=True
            ).strip()
            mem["total"] = format_bytes(int(total))

            vm = subprocess.check_output(["vm_stat"], text=True)
            lines = vm.strip().split("\n")
            page_size = 16384  # default
            for line in lines:
                if "page size" in line.lower():
                    page_size = int("".join(c for c in line if c.isdigit()))
                    break

            pages = {}
            for line in lines[1:]:
                if ":" in line:
                    key, val = line.split(":")
                    val = val.strip().rstrip(".")
                    try:
                        pages[key.strip()] = int(val)
                    except ValueError:
                        pass

            free_pages = pages.get("Pages free", 0) + pages.get("Pages speculative", 0)
            mem["available"] = format_bytes(free_pages * page_size)
            mem["used"] = format_bytes((int(total)) - free_pages * page_size)
        except Exception:
            mem = {"total": "N/A", "available": "N/A", "used": "N/A"}
        return mem

    @staticmethod
    def _parse_windows_meminfo() -> dict:
        """Use wmic on Windows."""
        mem = {}
        try:
            result = subprocess.check_output(
                ["wmic", "OS", "get",
                 "TotalVisibleMemorySize,FreePhysicalMemory",
                 "/VALUE"],
                text=True, stderr=subprocess.DEVNULL
            )
            data = {}
            for line in result.strip().split("\n"):
                if "=" in line:
                    k, v = line.strip().split("=", 1)
                    data[k] = int(v) * 1024  # KB → bytes

            total = data.get("TotalVisibleMemorySize", 0)
            free = data.get("FreePhysicalMemory", 0)
            mem["total"] = format_bytes(total)
            mem["available"] = format_bytes(free)
            mem["used"] = format_bytes(total - free)
        except Exception:
            mem = {"total": "N/A", "available": "N/A", "used": "N/A"}
        return mem
