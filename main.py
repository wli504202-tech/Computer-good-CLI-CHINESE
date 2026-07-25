#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║          DevToolBox - 跨平台系統管理與開發者工具箱            ║
║          Cross-Platform System Admin & Dev Toolkit           ║
╚══════════════════════════════════════════════════════════════╝

A modular, cross-platform CLI toolkit for developers and sysadmins.
Supports Windows / macOS / Linux.

Author:  DevToolBox Contributors
License: MIT
"""

import argparse
import sys
import os

from modules.file_cleaner import FileCleaner
from modules.backup_manager import BackupManager
from modules.system_info import SystemInfoPanel
from modules.about import AboutPanel
from modules.utils import Logger, Colors, banner

# ──────────────────────────────────────────────
#  Interactive CLI Menu
# ──────────────────────────────────────────────

class InteractiveMenu:
    """Interactive terminal menu for the toolbox."""

    def __init__(self):
        self.logger = Logger("Menu")
        self.cleaner = FileCleaner()
        self.backup = BackupManager()
        self.sysinfo = SystemInfoPanel()
        self.about = AboutPanel()

    def show_main_menu(self):
        """Display the main menu and handle user input."""
        while True:
            print(banner())
            print(f"{Colors.CYAN}  ┌─────────────────────────────────────────┐{Colors.RESET}")
            print(f"{Colors.CYAN}  │         Main Menu  主選單               │{Colors.RESET}")
            print(f"{Colors.CYAN}  ├─────────────────────────────────────────┤{Colors.RESET}")
            print(f"{Colors.CYAN}  │  [1] 🧹  自動化檔案清理器              │{Colors.RESET}")
            print(f"{Colors.CYAN}  │         File Cleaner                    │{Colors.RESET}")
            print(f"{Colors.CYAN}  │  [2] 📦  目錄備份工具                  │{Colors.RESET}")
            print(f"{Colors.CYAN}  │         Backup Manager                  │{Colors.RESET}")
            print(f"{Colors.CYAN}  │  [3] 🖥️   系統資訊面板                  │{Colors.RESET}")
            print(f"{Colors.CYAN}  │         System Info Panel               │{Colors.RESET}")
            print(f"{Colors.CYAN}  │  [4] 🚀  快捷啟動                      │{Colors.RESET}")
            print(f"{Colors.CYAN}  │         Quick Launch                    │{Colors.RESET}")
            print(f"{Colors.CYAN}  │  [5] ℹ️   關於系統                      │{Colors.RESET}")
            print(f"{Colors.CYAN}  │         About System                    │{Colors.RESET}")
            print(f"{Colors.CYAN}  │  [0] ❌  離開                          │{Colors.RESET}")
            print(f"{Colors.CYAN}  │         Exit                            │{Colors.RESET}")
            print(f"{Colors.CYAN}  └─────────────────────────────────────────┘{Colors.RESET}")
            print()

            choice = input(f"{Colors.YELLOW}  👉 請選擇功能 (Enter option): {Colors.RESET}").strip()

            if choice == "1":
                self._menu_cleaner()
            elif choice == "2":
                self._menu_backup()
            elif choice == "3":
                self._menu_sysinfo()
            elif choice == "4":
                self._menu_launcher()
            elif choice == "5":
                self._menu_about()
            elif choice == "0":
                print(f"\n{Colors.GREEN}  👋 感謝使用 DevToolBox，再見！{Colors.RESET}\n")
                sys.exit(0)
            else:
                self.logger.warn("無效選項，請重新輸入。 Invalid option.")
                input(f"\n{Colors.DIM}  按 Enter 繼續...{Colors.RESET}")

    # ── Sub-menus ────────────────────────────

    def _menu_cleaner(self):
        """File cleaner sub-menu."""
        self._clear()
        print(f"\n{Colors.BOLD}  🧹 自動化檔案清理器  File Cleaner{Colors.RESET}")
        print(f"  {'─' * 40}")
        print(f"  [1] 清理系統暫存資料夾  Clean system temp")
        print(f"  [2] 清理指定資料夾      Clean custom folder")
        print(f"  [3] 刪除特定副檔名檔案  Delete by extension")
        print(f"  [0] 返回主選單          Back")
        print()

        choice = input(f"{Colors.YELLOW}  👉 選擇: {Colors.RESET}").strip()

        if choice == "1":
            confirm = input(f"{Colors.RED}  ⚠️  確認清理系統暫存？(y/N): {Colors.RESET}").strip().lower()
            if confirm == "y":
                self.cleaner.clean_system_temp()
            else:
                self.logger.info("已取消操作。 Cancelled.")
        elif choice == "2":
            path = input(f"  📂 請輸入資料夾路徑: ").strip()
            if path:
                confirm = input(f"{Colors.RED}  ⚠️  確認清理 {path}？(y/N): {Colors.RESET}").strip().lower()
                if confirm == "y":
                    self.cleaner.clean_directory(path)
                else:
                    self.logger.info("已取消操作。 Cancelled.")
        elif choice == "3":
            path = input(f"  📂 請輸入目標資料夾路徑: ").strip()
            exts = input(f"  📝 請輸入副檔名 (逗號分隔, e.g. .log,.tmp,.cache): ").strip()
            if path and exts:
                ext_list = [e.strip() for e in exts.split(",")]
                confirm = input(f"{Colors.RED}  ⚠️  確認刪除 {ext_list}？(y/N): {Colors.RESET}").strip().lower()
                if confirm == "y":
                    self.cleaner.delete_by_extensions(path, ext_list)
                else:
                    self.logger.info("已取消操作。 Cancelled.")

        input(f"\n{Colors.DIM}  按 Enter 繼續...{Colors.RESET}")

    def _menu_backup(self):
        """Backup manager sub-menu."""
        self._clear()
        print(f"\n{Colors.BOLD}  📦 目錄備份工具  Backup Manager{Colors.RESET}")
        print(f"  {'─' * 40}")

        source = input(f"  📂 來源資料夾路徑 (Source): ").strip()
        dest = input(f"  💾 備份存放路徑   (Dest, 預設=當前目錄): ").strip()

        if not dest:
            dest = os.getcwd()

        if source:
            self.backup.create_backup(source, dest)
        else:
            self.logger.warn("未提供來源路徑。 No source path provided.")

        input(f"\n{Colors.DIM}  按 Enter 繼續...{Colors.RESET}")

    def _menu_sysinfo(self):
        """System info sub-menu."""
        self._clear()
        self.sysinfo.display_full_panel()
        input(f"\n{Colors.DIM}  按 Enter 繼續...{Colors.RESET}")

    def _menu_launcher(self):
        """Quick launcher sub-menu."""
        self._clear()
        print(f"\n{Colors.BOLD}  🚀 快捷啟動  Quick Launch{Colors.RESET}")
        print(f"  {'─' * 40}")
        print(f"  [1] 開啟瀏覽器 (google.com)")
        print(f"  [2] 開啟瀏覽器 (github.com)")
        print(f"  [3] 開啟檔案管理器  File Manager")
        print(f"  [4] 開啟終端機      Terminal")
        print(f"  [5] 自訂網址        Custom URL")
        print(f"  [0] 返回            Back")
        print()

        choice = input(f"{Colors.YELLOW}  👉 選擇: {Colors.RESET}").strip()

        if choice == "1":
            self.sysinfo.open_url("https://www.google.com")
        elif choice == "2":
            self.sysinfo.open_url("https://github.com")
        elif choice == "3":
            self.sysinfo.open_file_manager()
        elif choice == "4":
            self.sysinfo.open_terminal()
        elif choice == "5":
            url = input(f"  🌐 請輸入網址: ").strip()
            if url:
                self.sysinfo.open_url(url)

        input(f"\n{Colors.DIM}  按 Enter 繼續...{Colors.RESET}")

    def _menu_about(self):
        """About system sub-menu."""
        self._clear()
        self.about.show_about_menu()

    @staticmethod
    def _clear():
        """Clear terminal screen."""
        os.system("cls" if os.name == "nt" else "clear")


# ──────────────────────────────────────────────
#  CLI Argument Parser (argparse)
# ──────────────────────────────────────────────

def build_parser() -> argparse.ArgumentParser:
    """Build and return the argument parser."""
    parser = argparse.ArgumentParser(
        prog="devtoolbox",
        description="DevToolBox — 跨平台系統管理與開發者工具箱",
        epilog="Run without arguments to enter interactive mode.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    sub = parser.add_subparsers(dest="command", help="Available commands")

    # ── clean ──
    clean_parser = sub.add_parser("clean", help="自動化檔案清理 File Cleaner")
    clean_group = clean_parser.add_mutually_exclusive_group(required=True)
    clean_group.add_argument("--temp", action="store_true", help="清理系統暫存資料夾")
    clean_group.add_argument("--dir", type=str, metavar="PATH", help="清理指定資料夾")
    clean_parser.add_argument(
        "--ext", type=str, nargs="+", metavar=".EXT",
        help="僅刪除指定副檔名 (搭配 --dir 使用)"
    )

    # ── backup ──
    backup_parser = sub.add_parser("backup", help="目錄備份 Backup Manager")
    backup_parser.add_argument("source", type=str, help="來源資料夾路徑")
    backup_parser.add_argument(
        "--dest", type=str, default=os.getcwd(),
        help="備份存放路徑 (預設: 當前目錄)"
    )

    # ── sysinfo ──
    sub.add_parser("sysinfo", help="系統資訊面板 System Info Panel")

    # ── launch ──
    launch_parser = sub.add_parser("launch", help="快捷啟動 Quick Launch")
    launch_group = launch_parser.add_mutually_exclusive_group(required=True)
    launch_group.add_argument("--url", type=str, metavar="URL", help="開啟指定網址")
    launch_group.add_argument("--files", action="store_true", help="開啟檔案管理器")
    launch_group.add_argument("--terminal", action="store_true", help="開啟終端機")

    # ── about ──
    sub.add_parser("about", help="關於系統 About System")

    return parser


def run_cli(args: argparse.Namespace):
    """Execute the command specified by CLI arguments."""
    cleaner = FileCleaner()
    backup = BackupManager()
    sysinfo = SystemInfoPanel()
    about = AboutPanel()

    if args.command == "clean":
        if args.temp:
            cleaner.clean_system_temp()
        elif args.dir:
            if args.ext:
                cleaner.delete_by_extensions(args.dir, args.ext)
            else:
                cleaner.clean_directory(args.dir)

    elif args.command == "backup":
        backup.create_backup(args.source, args.dest)

    elif args.command == "sysinfo":
        sysinfo.display_full_panel()

    elif args.command == "launch":
        if args.url:
            sysinfo.open_url(args.url)
        elif args.files:
            sysinfo.open_file_manager()
        elif args.terminal:
            sysinfo.open_terminal()

    elif args.command == "about":
        about.display_about_panel()


# ──────────────────────────────────────────────
#  Entry Point
# ──────────────────────────────────────────────

def main():
    """Application entry point."""
    # If no arguments → interactive mode
    if len(sys.argv) == 1:
        menu = InteractiveMenu()
        try:
            menu.show_main_menu()
        except KeyboardInterrupt:
            print(f"\n\n{Colors.GREEN}  👋 Bye!{Colors.RESET}\n")
            sys.exit(0)
    else:
        parser = build_parser()
        args = parser.parse_args()

        if args.command is None:
            parser.print_help()
            sys.exit(1)

        run_cli(args)


if __name__ == "__main__":
    main()
