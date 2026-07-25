"""
Module B: 目錄備份工具  Directory Backup Manager
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
- Compress any directory into a timestamped .zip archive
- Automatic naming with ISO timestamp
- Progress reporting
"""

import os
import zipfile
from datetime import datetime
from pathlib import Path

from modules.utils import Logger, Colors, format_bytes


class BackupManager:
    """Create timestamped .zip backups of any directory."""

    def __init__(self):
        self.logger = Logger("Backup")

    def create_backup(self, source: str, dest: str = ".") -> str | None:
        """
        Compress *source* directory into a .zip placed in *dest*.

        Returns the path to the created archive, or None on failure.
        """
        src_path = Path(source).resolve()
        dest_path = Path(dest).resolve()

        # ── Validate ──
        if not src_path.exists():
            self.logger.error(f"來源路徑不存在: {src_path}")
            return None
        if not src_path.is_dir():
            self.logger.error(f"來源不是資料夾: {src_path}")
            return None

        # Create dest if needed
        try:
            dest_path.mkdir(parents=True, exist_ok=True)
        except OSError as e:
            self.logger.error(f"無法建立目的地資料夾: {e}")
            return None

        # ── Build archive name ──
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        folder_name = src_path.name or "backup"
        zip_name = f"{folder_name}_backup_{timestamp}.zip"
        zip_path = dest_path / zip_name

        self.logger.step(f"來源: {src_path}")
        self.logger.step(f"目標: {zip_path}")
        self.logger.step("正在壓縮 Compressing...")

        total_files = 0
        total_size = 0

        try:
            with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
                for root, dirs, files in os.walk(src_path):
                    # Skip hidden directories like .git
                    dirs[:] = [d for d in dirs if not d.startswith(".")]

                    for fname in files:
                        fpath = Path(root) / fname
                        arcname = fpath.relative_to(src_path)
                        try:
                            zf.write(fpath, arcname)
                            total_files += 1
                            total_size += fpath.stat().st_size
                        except PermissionError:
                            self.logger.warn(f"權限不足，跳過: {fpath}")
                        except OSError as e:
                            self.logger.warn(f"無法讀取 {fpath}: {e}")

            archive_size = zip_path.stat().st_size

            self.logger.info(
                f"備份完成！Backup complete!\n"
                f"    📁 檔案數量: {Colors.BOLD}{total_files}{Colors.RESET}\n"
                f"    📊 原始大小: {Colors.BOLD}{format_bytes(total_size)}{Colors.RESET}\n"
                f"    📦 壓縮大小: {Colors.BOLD}{format_bytes(archive_size)}{Colors.RESET}\n"
                f"    💾 存放路徑: {Colors.BOLD}{zip_path}{Colors.RESET}"
            )
            return str(zip_path)

        except OSError as e:
            self.logger.error(f"備份失敗: {e}")
            # Cleanup partial file
            if zip_path.exists():
                try:
                    zip_path.unlink()
                except OSError:
                    pass
            return None
