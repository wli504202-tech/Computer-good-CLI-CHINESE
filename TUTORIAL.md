# 📚 DevToolBox 模組開發教學

> **如何新增自訂功能模組**
> How to Add Custom Modules

本教學將手把手教你如何為 DevToolBox 新增自訂功能模組。

---

## 📋 目錄

1. [專案結構概覽](#1-專案結構概覽)
2. [步驟一：建立模組檔案](#2-步驟一建立模組檔案)
3. [步驟二：撰寫功能類別](#3-步驟二撰寫功能類別)
4. [步驟三：註冊到主選單](#4-步驟三註冊到主選單)
5. [步驟四：新增 CLI 命令](#5-步驟四新增-cli-命令)
6. [完整範例：新增「網路工具」模組](#6-完整範例新增網路工具模組)
7. [常見問題](#7-常見問題)

---

## 1. 專案結構概覽

```
DevToolBox/
├── main.py                  ← 主程式（選單 + CLI）
├── modules/
│   ├── __init__.py          ← 模組包初始化
│   ├── utils.py             ← 共用工具（Logger, Colors）
│   ├── file_cleaner.py      ← 模組 A
│   ├── backup_manager.py    ← 模組 B
│   ├── system_info.py       ← 模組 C
│   ├── about.py             ← 模組 D
│   └── your_module.py       ← 🆕 你的新模組
```

---

## 2. 步驟一：建立模組檔案

在 `modules/` 資料夾中建立新的 Python 檔案：

```bash
# 範例：建立網路工具模組
touch modules/network_tools.py
```

或直接在編輯器中建立檔案。

---

## 3. 步驟二：撰寫功能類別

### 基本模板

```python
"""
Module E: 你的模組名稱  Your Module Name
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
- 功能描述 1
- 功能描述 2
"""

from modules.utils import Logger, Colors


class YourModuleName:
    """模組說明文字。"""

    def __init__(self):
        self.logger = Logger("YourModule")  # 日誌前綴

    def your_function_1(self):
        """功能 1 的說明。"""
        try:
            # 你的邏輯
            self.logger.step("正在執行功能 1...")
            
            # 做一些事情
            result = "Hello World"
            
            self.logger.info(f"完成！結果: {result}")
        except Exception as e:
            self.logger.error(f"發生錯誤: {e}")

    def your_function_2(self, param1: str, param2: int = 10):
        """功能 2 的說明，帶參數。"""
        try:
            self.logger.step(f"執行功能 2，參數: {param1}, {param2}")
            # 你的邏輯
            self.logger.info("功能 2 執行完成！")
        except Exception as e:
            self.logger.error(f"發生錯誤: {e}")
```

### Logger 使用說明

```python
from modules.utils import Logger

logger = Logger("ModuleName")

logger.info("成功訊息，綠色 ✔")      # [✔ HH:MM:SS] (ModuleName) ...
logger.warn("警告訊息，黃色 ⚠")      # [⚠ HH:MM:SS] (ModuleName) ...
logger.error("錯誤訊息，紅色 ✖")     # [✖ HH:MM:SS] (ModuleName) ...
logger.step("進度訊息，青色 →")      # [→ HH:MM:SS] (ModuleName) ...
```

### Colors 使用說明

```python
from modules.utils import Colors

print(f"{Colors.RED}紅色文字{Colors.RESET}")
print(f"{Colors.GREEN}綠色文字{Colors.RESET}")
print(f"{Colors.YELLOW}黃色文字{Colors.RESET}")
print(f"{Colors.CYAN}青色文字{Colors.RESET}")
print(f"{Colors.BOLD}粗體文字{Colors.RESET}")
print(f"{Colors.DIM}淡色文字{Colors.RESET}")
```

---

## 4. 步驟三：註冊到主選單

打開 `main.py`，進行以下修改：

### 4.1 匯入模組

找到檔案開頭的 import 區塊，加入你的模組：

```python
# 原有的
from modules.file_cleaner import FileCleaner
from modules.backup_manager import BackupManager
from modules.system_info import SystemInfoPanel
from modules.about import AboutPanel

# 新增這行
from modules.your_module import YourModuleName
```

### 4.2 初始化實例

在 `InteractiveMenu` 類別的 `__init__` 方法中：

```python
def __init__(self):
    self.logger = Logger("Menu")
    self.cleaner = FileCleaner()
    self.backup = BackupManager()
    self.sysinfo = SystemInfoPanel()
    self.about = AboutPanel()
    
    # 新增這行
    self.your_module = YourModuleName()
```

### 4.3 新增選單選項

在 `show_main_menu` 方法中，找到選單列印區塊，加入新選項：

```python
print(f"{Colors.CYAN}  │  [5] ℹ️   關於系統                      │{Colors.RESET}")
print(f"{Colors.CYAN}  │         About System                    │{Colors.RESET}")

# 新增這兩行
print(f"{Colors.CYAN}  │  [6] 🌐  你的功能名稱                  │{Colors.RESET}")
print(f"{Colors.CYAN}  │         Your Feature Name               │{Colors.RESET}")

print(f"{Colors.CYAN}  │  [0] ❌  離開                          │{Colors.RESET}")
```

### 4.4 處理選項輸入

在選單的 if-elif 判斷中加入：

```python
elif choice == "5":
    self._menu_about()
    
# 新增這個
elif choice == "6":
    self._menu_your_module()
    
elif choice == "0":
```

### 4.5 建立子選單方法

在 `InteractiveMenu` 類別中新增方法：

```python
def _menu_your_module(self):
    """Your module sub-menu."""
    self._clear()
    print(f"\n{Colors.BOLD}  🌐 你的功能名稱  Your Feature{Colors.RESET}")
    print(f"  {'─' * 40}")
    print(f"  [1] 功能一  Function 1")
    print(f"  [2] 功能二  Function 2")
    print(f"  [0] 返回    Back")
    print()

    choice = input(f"{Colors.YELLOW}  👉 選擇: {Colors.RESET}").strip()

    if choice == "1":
        self.your_module.your_function_1()
    elif choice == "2":
        param = input(f"  📝 請輸入參數: ").strip()
        self.your_module.your_function_2(param)

    input(f"\n{Colors.DIM}  按 Enter 繼續...{Colors.RESET}")
```

---

## 5. 步驟四：新增 CLI 命令

### 5.1 新增命令解析器

在 `build_parser()` 函數中，找到其他命令定義的區塊，加入：

```python
# ── your_command ──
your_parser = sub.add_parser("yourcommand", help="你的功能說明")
your_parser.add_argument("--option1", type=str, help="選項 1 說明")
your_parser.add_argument("--option2", type=int, default=10, help="選項 2 說明")
your_parser.add_argument("--flag", action="store_true", help="布林開關")
```

### 5.2 處理命令執行

在 `run_cli()` 函數中加入：

```python
# 在函數開頭初始化
your_module = YourModuleName()

# 在 if-elif 判斷中加入
elif args.command == "yourcommand":
    if args.flag:
        your_module.your_function_1()
    else:
        your_module.your_function_2(args.option1, args.option2)
```

---

## 6. 完整範例：新增「網路工具」模組

以下是一個完整的範例，新增一個可以 ping 主機的網路工具模組。

### 6.1 建立 `modules/network_tools.py`

```python
"""
Module E: 網路工具  Network Tools
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
- Ping 主機連線測試
- 顯示本機 IP 資訊
"""

import subprocess
import socket
import platform

from modules.utils import Logger, Colors


class NetworkTools:
    """Network diagnostic utilities."""

    def __init__(self):
        self.logger = Logger("Network")

    def ping_host(self, host: str, count: int = 4):
        """Ping a host and show results."""
        try:
            self.logger.step(f"正在 Ping {host}...")
            
            # 跨平台 ping 參數
            param = "-n" if platform.system() == "Windows" else "-c"
            
            result = subprocess.run(
                ["ping", param, str(count), host],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0:
                print(f"\n{Colors.GREEN}{result.stdout}{Colors.RESET}")
                self.logger.info(f"Ping {host} 成功！")
            else:
                print(f"\n{Colors.RED}{result.stderr}{Colors.RESET}")
                self.logger.error(f"Ping {host} 失敗。")
                
        except subprocess.TimeoutExpired:
            self.logger.error("Ping 逾時。")
        except FileNotFoundError:
            self.logger.error("找不到 ping 命令。")
        except Exception as e:
            self.logger.error(f"發生錯誤: {e}")

    def show_local_ip(self):
        """Display local IP address."""
        try:
            self.logger.step("取得本機 IP 資訊...")
            
            hostname = socket.gethostname()
            local_ip = socket.gethostbyname(hostname)
            
            print(f"\n  {Colors.BOLD}主機名稱:{Colors.RESET} {hostname}")
            print(f"  {Colors.BOLD}本機 IP:{Colors.RESET}  {local_ip}")
            
            self.logger.info("IP 資訊取得成功！")
            
        except Exception as e:
            self.logger.error(f"無法取得 IP: {e}")
```

### 6.2 修改 `main.py`（簡化版）

```python
# 1. 在檔案開頭加入 import
from modules.network_tools import NetworkTools

# 2. 在 InteractiveMenu.__init__ 加入
self.network = NetworkTools()

# 3. 在選單加入選項 [6]
print(f"{Colors.CYAN}  │  [6] 🌐  網路工具                      │{Colors.RESET}")

# 4. 處理選項
elif choice == "6":
    self._menu_network()

# 5. 新增子選單方法
def _menu_network(self):
    self._clear()
    print(f"\n{Colors.BOLD}  🌐 網路工具  Network Tools{Colors.RESET}")
    print(f"  [1] Ping 主機")
    print(f"  [2] 顯示本機 IP")
    print(f"  [0] 返回")
    
    choice = input(f"{Colors.YELLOW}  👉 選擇: {Colors.RESET}").strip()
    
    if choice == "1":
        host = input("  🌐 輸入主機名稱或 IP: ").strip()
        if host:
            self.network.ping_host(host)
    elif choice == "2":
        self.network.show_local_ip()
    
    input(f"\n{Colors.DIM}  按 Enter 繼續...{Colors.RESET}")

# 6. CLI 命令（在 build_parser 中）
net_parser = sub.add_parser("network", help="網路工具")
net_parser.add_argument("--ping", type=str, metavar="HOST", help="Ping 主機")
net_parser.add_argument("--ip", action="store_true", help="顯示本機 IP")

# 7. CLI 執行（在 run_cli 中）
network = NetworkTools()

elif args.command == "network":
    if args.ping:
        network.ping_host(args.ping)
    elif args.ip:
        network.show_local_ip()
```

### 6.3 使用新模組

```bash
# 互動模式
python main.py
# → 選擇 [6] 網路工具

# CLI 模式
python main.py network --ping google.com
python main.py network --ip
```

---

## 7. 常見問題

### Q1: 為什麼我的模組無法 import？

**A:** 確認以下幾點：
- 檔案放在 `modules/` 資料夾內
- 檔案名稱是 `.py` 結尾
- `modules/__init__.py` 檔案存在
- import 語法正確（類別名稱大小寫）

### Q2: 顏色在 Windows 上不顯示？

**A:** DevToolBox 已處理 Windows ANSI 相容性。如果仍有問題：
- 確保使用 Windows 10 以上版本
- 在 Windows Terminal 或 PowerShell 7 中執行
- 舊版 cmd.exe 可能不支援

### Q3: 如何處理需要 sudo/管理員權限的操作？

**A:** 使用 try-except 捕捉 `PermissionError`：

```python
try:
    # 需要權限的操作
    os.remove("/some/protected/file")
except PermissionError:
    self.logger.error("需要管理員權限！請以 sudo 執行。")
```

### Q4: 如何新增跨平台支援？

**A:** 使用 `platform.system()` 判斷：

```python
import platform

system = platform.system()

if system == "Windows":
    # Windows 專用邏輯
elif system == "Darwin":
    # macOS 專用邏輯
else:
    # Linux/其他
```

---

## 🎉 恭喜！

你已經學會如何為 DevToolBox 新增自訂模組！

如有任何問題，歡迎到 [GitHub Issues](https://github.com/wli504202-tech/DevToolBox/issues) 提問。

---

*Happy Coding! 🚀*
