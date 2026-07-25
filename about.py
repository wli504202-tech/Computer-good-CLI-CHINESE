"""
Module D: 關於系統  About System
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
- 顯示創作者資訊
- 開啟專案資料夾
- 回報與建議連結
"""

import os
import platform
import subprocess
import webbrowser
from pathlib import Path

from modules.utils import Logger, Colors


class AboutPanel:
    """Display about information and creator details."""

    def __init__(self):
        self.logger = Logger("About")
        self.project_root = Path(__file__).parent.parent.resolve()
        
        # ── 創作者資訊設定 ──
        self.creator = "wli504202-tech"
        self.github_url = "https://github.com/wli504202-tech"
        self.feedback_url = "https://github.com/wli504202-tech/DevToolBox/issues"
        self.version = "1.0.0"

    def display_about_panel(self):
        """Display the full about panel."""
        c = Colors

        print(f"""
{c.CYAN}  ╔══════════════════════════════════════════════════════════╗
  ║               📋 關於系統  About System                   ║
  ╚══════════════════════════════════════════════════════════╝{c.RESET}

  {c.BOLD}🛠️  DevToolBox{c.RESET}
  {c.DIM}    跨平台系統管理與開發者工具箱{c.RESET}
  {c.DIM}    Cross-Platform System Admin & Dev Toolkit{c.RESET}

  ══════════════════════════════════════════════════════════
  
  {c.BOLD}📦 版本 Version:{c.RESET}      v{self.version}
  
  {c.BOLD}📁 專案位置:{c.RESET}          {self.project_root}

  ══════════════════════════════════════════════════════════

  {c.YELLOW}                    ↓ 自己製作 ↓{c.RESET}

  ══════════════════════════════════════════════════════════

  {c.BOLD}👤 創作者介紹  Creator Info{c.RESET}
  ──────────────────────────────────────────────────────────
  
     {c.CYAN}發布者 Publisher:{c.RESET}
     {c.BOLD}{self.creator}{c.RESET}
     
     {c.CYAN}GitHub:{c.RESET}
     {self.github_url}
  
  ──────────────────────────────────────────────────────────

  {c.BOLD}📬 回報與建議  Feedback{c.RESET}
  ──────────────────────────────────────────────────────────
  
     如有任何問題、建議或功能請求，
     歡迎前往 GitHub Issues 頁面留言！
     
     {c.GREEN}=> 請點擊選項 [2] 打開回報頁面{c.RESET}
  
  ──────────────────────────────────────────────────────────

  {c.BOLD}💰 捐贈支持  Donation{c.RESET}
  ──────────────────────────────────────────────────────────
  
     {c.DIM}[ 🚧 未開發 - Coming Soon ]{c.RESET}
     
     感謝您的支持！未來將開放捐贈管道。
  
  ══════════════════════════════════════════════════════════
""")

    def show_about_menu(self):
        """Display about sub-menu with interactive options."""
        while True:
            self._clear()
            self.display_about_panel()

            print(f"{Colors.CYAN}  ┌─────────────────────────────────────────┐{Colors.RESET}")
            print(f"{Colors.CYAN}  │           操作選項  Options             │{Colors.RESET}")
            print(f"{Colors.CYAN}  ├─────────────────────────────────────────┤{Colors.RESET}")
            print(f"{Colors.CYAN}  │  [1] 📂  打開專案資料夾                │{Colors.RESET}")
            print(f"{Colors.CYAN}  │         Open Project Folder             │{Colors.RESET}")
            print(f"{Colors.CYAN}  │  [2] 💬  打開回報與建議頁面            │{Colors.RESET}")
            print(f"{Colors.CYAN}  │         Open Feedback Page              │{Colors.RESET}")
            print(f"{Colors.CYAN}  │  [3] 🌐  打開 GitHub 頁面              │{Colors.RESET}")
            print(f"{Colors.CYAN}  │         Open GitHub Profile             │{Colors.RESET}")
            print(f"{Colors.CYAN}  │  [4] 💰  捐贈支持（未開發）            │{Colors.RESET}")
            print(f"{Colors.CYAN}  │         Donate (Coming Soon)            │{Colors.RESET}")
            print(f"{Colors.CYAN}  │  [0] ⬅️   返回主選單                    │{Colors.RESET}")
            print(f"{Colors.CYAN}  │         Back to Main Menu               │{Colors.RESET}")
            print(f"{Colors.CYAN}  └─────────────────────────────────────────┘{Colors.RESET}")
            print()

            choice = input(f"{Colors.YELLOW}  👉 請選擇 (Enter option): {Colors.RESET}").strip()

            if choice == "1":
                self.open_project_folder()
                input(f"\n{Colors.DIM}  按 Enter 繼續...{Colors.RESET}")
            elif choice == "2":
                self.open_feedback_page()
                input(f"\n{Colors.DIM}  按 Enter 繼續...{Colors.RESET}")
            elif choice == "3":
                self.open_github_profile()
                input(f"\n{Colors.DIM}  按 Enter 繼續...{Colors.RESET}")
            elif choice == "4":
                self._show_donation_message()
                input(f"\n{Colors.DIM}  按 Enter 繼續...{Colors.RESET}")
            elif choice == "0":
                break
            else:
                self.logger.warn("無效選項，請重新輸入。 Invalid option.")
                input(f"\n{Colors.DIM}  按 Enter 繼續...{Colors.RESET}")

    def open_project_folder(self):
        """Open the project folder in file manager."""
        target = str(self.project_root)
        system = platform.system()

        try:
            if system == "Windows":
                os.startfile(target)
            elif system == "Darwin":
                subprocess.Popen(["open", target])
            else:
                subprocess.Popen(["xdg-open", target])
            self.logger.info(f"已開啟專案資料夾: {target}")
        except FileNotFoundError:
            self.logger.error("找不到檔案管理器程式。")
        except Exception as e:
            self.logger.error(f"無法開啟資料夾: {e}")

    def open_feedback_page(self):
        """Open the feedback/issues page in browser."""
        try:
            webbrowser.open(self.feedback_url)
            self.logger.info(f"已開啟回報頁面: {self.feedback_url}")
        except Exception as e:
            self.logger.error(f"無法開啟瀏覽器: {e}")

    def open_github_profile(self):
        """Open the creator's GitHub profile."""
        try:
            webbrowser.open(self.github_url)
            self.logger.info(f"已開啟 GitHub 頁面: {self.github_url}")
        except Exception as e:
            self.logger.error(f"無法開啟瀏覽器: {e}")

    def _show_donation_message(self):
        """Show donation coming soon message."""
        print(f"""
{Colors.YELLOW}  ╔══════════════════════════════════════════════════════════╗
  ║                 💰 捐贈支持  Donation                     ║
  ╠══════════════════════════════════════════════════════════╣
  ║                                                          ║
  ║      🚧  此功能尚未開發  Coming Soon  🚧                 ║
  ║                                                          ║
  ║      感謝您願意支持本專案！                              ║
  ║      Thank you for your willingness to support!          ║
  ║                                                          ║
  ║      未來將開放以下捐贈管道：                            ║
  ║      • GitHub Sponsors                                   ║
  ║      • Ko-fi                                             ║
  ║      • PayPal                                            ║
  ║                                                          ║
  ║      敬請期待！Stay tuned!                               ║
  ║                                                          ║
  ╚══════════════════════════════════════════════════════════╝{Colors.RESET}
""")

    @staticmethod
    def _clear():
        """Clear terminal screen."""
        os.system("cls" if os.name == "nt" else "clear")
