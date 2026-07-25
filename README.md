# 🧰 DevToolBox

> **跨平台系統管理與開發者工具箱**
> Cross-Platform System Admin & Developer Toolkit

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)]()
[![License](https://img.shields.io/badge/License-MIT-green)]()

---

## ✨ 特色 Features

| 模組 | 功能 |
|------|------|
| 🧹 **File Cleaner** | 自動清理系統暫存、指定目錄、特定副檔名檔案 |
| 📦 **Backup Manager** | 一鍵將目錄打包為帶時間戳記的 `.zip` 備份 |
| 🖥️ **System Info** | 顯示 OS / CPU / Memory / Disk 完整資訊面板 |
| 🚀 **Quick Launch** | 快速開啟瀏覽器、檔案管理器、終端機 |
| ℹ️ **About System** | 關於系統、創作者資訊、回報與建議連結 |

- ✅ **零第三方依賴** — 純 Python 標準庫實作
- ✅ **雙操作模式** — 互動式選單 + CLI 命令列參數
- ✅ **跨平台** — Windows / macOS / Linux 全面支援
- ✅ **OOP 模組化架構** — 清晰分層、易於擴展

---

## 📁 專案結構

```
DevToolBox/
├── main.py                 # 主程式入口
├── modules/
│   ├── __init__.py         # 模組包初始化
│   ├── utils.py            # 共用工具（Logger, Colors, helpers）
│   ├── file_cleaner.py     # 模組 A：檔案清理器
│   ├── backup_manager.py   # 模組 B：備份管理器
│   ├── system_info.py      # 模組 C：系統資訊 & 快捷啟動
│   └── about.py            # 模組 D：關於系統 & 創作者資訊
├── .gitignore
├── README.md
├── readme.txt
├── TUTORIAL.md             # 模組開發教學（Markdown）
└── tutorial.txt            # 模組開發教學（純文字）
```

---

## 🚀 安裝與執行

### 系統需求

- Python **3.10** 或以上版本
- 無需安裝任何第三方套件

### 執行方式

```bash
# 複製專案
git clone https://github.com/your-username/DevToolBox.git
cd DevToolBox

# 互動式模式（推薦）
python main.py

# CLI 命令列模式
python main.py --help
```

---

## 📖 CLI 使用範例

### 檔案清理

```bash
# 清理系統暫存資料夾
python main.py clean --temp

# 清理指定資料夾
python main.py clean --dir /path/to/folder

# 刪除指定資料夾中的 .log 和 .tmp 檔案
python main.py clean --dir /path/to/folder --ext .log .tmp
```

### 目錄備份

```bash
# 備份資料夾到當前目錄
python main.py backup /path/to/source

# 備份到指定位置
python main.py backup /path/to/source --dest /path/to/backups
```

### 系統資訊

```bash
python main.py sysinfo
```

### 快捷啟動

```bash
# 開啟網址
python main.py launch --url https://github.com

# 開啟檔案管理器
python main.py launch --files

# 開啟終端機
python main.py launch --terminal
```

### 關於系統

```bash
python main.py about
```

---

## 🧑‍💻 開發與擴展

新增功能模組只需三步：

1. 在 `modules/` 下建立新的 `.py` 檔案
2. 撰寫功能類別，參考現有模組結構
3. 在 `main.py` 的選單與 argparse 中註冊新指令

📖 **詳細教學請參閱 [TUTORIAL.md](TUTORIAL.md) 或 [tutorial.txt](tutorial.txt)**

---

## 👤 創作者 Creator

| 項目 | 內容 |
|------|------|
| **發布者** | wli504202-tech |
| **GitHub** | [github.com/wli504202-tech](https://github.com/wli504202-tech) |
| **回報與建議** | [Issues 頁面](https://github.com/wli504202-tech/DevToolBox/issues) |
| **捐贈支持** | 🚧 Coming Soon |

---

## 📄 License

MIT License — 可自由使用、修改與發布。
