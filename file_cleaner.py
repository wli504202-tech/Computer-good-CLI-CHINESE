"""
Module A: 自動化檔案清理器  Automated File Cleaner
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
- Clean system temp directories
- Clean any user-specified directory
- Delete files by extension pattern
"""

import os
import sys
import shutil
import tempfile
from pathlib import Path
from typing import List

from modules.utils import Logger, Colors, format_bytes


class FileCleaner:
    """Automated file and cache cleaner with cross-platform support."""

    def __init__(self):
        self.logger = Logger("Cleaner")
        self._total_freed = 0
        self._total_deleted = 0

    # ──────────────────────────────────────
    #  Public API
    # ──────────────────────────────────────

    def clean_system_temp(self):
        """Clean the OS-level temp directory."""
        temp_dir = tempfile.gettempdir()
        self.logger.step(f"系統暫存目錄: {temp_dir}")
        self._clean_contents(temp_dir)
        self._report()

    def clean_directory(self, path: str):
        """Remove all contents inside a directory (keeps the root folder)."""
        target = Path(path).resolve()

        if not target.exists():
            self.logger.error(f"路徑不存在: {target}")
            return
        if not target.is_dir():
            self.logger.error(f"不是資料夾: {target}")
            return

        self.logger.step(f"清理目標: {target}")
        self._clean_contents(str(target))
        self._report()

    def delete_by_extensions(self, path: str, extensions: List[str]):
        """Delete files matching given extensions under a directory tree."""
        target = Path(path).resolve()

        if not target.exists():
            self.logger.error(f"路徑不存在: {target}")
            return
        if not target.is_dir():
            self.logger.error(f"不是資料夾: {target}")
            return

        # Normalise extensions to include leading dot
        exts = set()
        for ext in extensions:
            e = ext.strip()
            if not e.startswith("."):
                e = "." + e
            exts.add(e.lower())

        self.logger.step(f"掃描 {target}，刪除副檔名: {', '.join(exts)}")

        self._total_freed = 0
        self._total_deleted = 0

        for root, _dirs, files in os.walk(target):
            for fname in files:
                fpath = Path(root) / fname
                if fpath.suffix.lower() in exts:
                    self._safe_delete_file(fpath)

        self._report()

    # ──────────────────────────────────────
    #  Internal helpers
    # ──────────────────────────────────────

    def _clean_contents(self, directory: str):
        """Remove all files and sub-directories inside *directory*."""
        self._total_freed = 0
        self._total_deleted = 0

        for entry in os.listdir(directory):
            entry_path = os.path.join(directory, entry)
            try:
                if os.path.isfile(entry_path) or os.path.islink(entry_path):
                    size = self._file_size(entry_path)
                    os.unlink(entry_path)
                    self._total_freed += size
                    self._total_deleted += 1
                elif os.path.isdir(entry_path):
                    size = self._dir_size(entry_path)
                    shutil.rmtree(entry_path, ignore_errors=False)
                    self._total_freed += size
                    self._total_deleted += 1
            except PermissionError:
                self.logger.warn(f"權限不足，跳過: {entry_path}")
            except OSError as e:
                self.logger.warn(f"無法刪除 {entry_path}: {e}")

    def _safe_delete_file(self, fpath: Path):
        """Delete a single file with error handling."""
        try:
            size = fpath.stat().st_size
            fpath.unlink()
            self._total_freed += size
            self._total_deleted += 1
        except PermissionError:
            self.logger.warn(f"權限不足，跳過: {fpath}")
        except FileNotFoundError:
            pass
        except OSError as e:
            self.logger.warn(f"無法刪除 {fpath}: {e}")

    @staticmethod
    def _file_size(path: str) -> int:
        try:
            return os.path.getsize(path)
        except OSError:
            return 0

    @staticmethod
    def _dir_size(path: str) -> int:
        total = 0
        try:
            for root, _dirs, files in os.walk(path):
                for f in files:
                    fp = os.path.join(root, f)
                    try:
                        total += os.path.getsize(fp)
                    except OSError:
                        pass
        except OSError:
            pass
        return total

    def _report(self):
        """Print cleanup summary."""
        freed = format_bytes(self._total_freed)
        self.logger.info(
            f"清理完成！已刪除 {Colors.BOLD}{self._total_deleted}{Colors.RESET} "
            f"個項目，釋放 {Colors.BOLD}{freed}{Colors.RESET} 空間。"
        )
