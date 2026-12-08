import colorsys
import ctypes
import glob
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import tkinter as tk
import webbrowser

IS_WIN = sys.platform == "win32"

if IS_WIN:
    import winreg
    from ctypes import wintypes

    class MEMORYSTATUSEX(ctypes.Structure):
        _fields_ = [
            ("dwLength", wintypes.DWORD),
            ("dwMemoryLoad", wintypes.DWORD),
            ("ullTotalPhys", ctypes.c_uint64),
            ("ullAvailPhys", ctypes.c_uint64),
            ("ullTotalPageFile", ctypes.c_uint64),
            ("ullAvailPageFile", ctypes.c_uint64),
            ("ullTotalVirtual", ctypes.c_uint64),
            ("ullAvailVirtual", ctypes.c_uint64),
            ("sullAvailExtendedVirtual", ctypes.c_uint64),
        ]

    class FILETIME(ctypes.Structure):
        _fields_ = [("dwLowDateTime", wintypes.DWORD), ("dwHighDateTime", wintypes.DWORD)]

    _kernel32 = ctypes.WinDLL("kernel32")
    _user32 = ctypes.WinDLL("user32")
    _shell32 = ctypes.WinDLL("shell32")
    _psapi = ctypes.WinDLL("psapi")
    _kernel32.GetTickCount64.restype = ctypes.c_uint64

BASE_DIR = os.path.dirname(sys.executable if getattr(sys, "frozen", False) else os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "0xTenka0p_optimizer_config.json")

WEBSITE_URL = "https://tenka0p-hub.netlify.app"
GITHUB_URL = "https://github.com/demonus93-jpg/0xTenka0p-auto-clicker"

# Palette
BG = "#080a0f"
CARD = "#101420"
CARD_BORDER = "#232a3e"
INPUT_BG = "#171d2e"
BTN_BG = "#1b2236"
BTN_HOVER = "#252f4a"
TEXT = "#f3f4f6"
TEXT_DIM = "#8a94b2"
GREEN = "#22c55e"
RED = "#ef4444"
YELLOW = "#facc15"

TRANSLATIONS = {
    "en": {
        "btn_admin": "🛡  Restart as Admin (Unlock All)",
        "btn_admin_ok": "🛡  Running as Administrator",

        "subtitle": "SYSTEM, CLEANER, FFLAGS & GAMING BOOSTER",
        "tab_monitor": "Monitor", "tab_cleaner": "Cleaner", "tab_fflags": "FFlags",
        "tab_gaming": "Gaming", "tab_startup": "Startup", "tab_lang": "Lang", "tab_about": "Apps",
        "sec_mon": "LIVE SYSTEM MONITOR", "sec_quick": "QUICK BOOST",
        "sec_clean": "DEEP JUNK CLEANER", "sec_fflags": "ROBLOX FFLAGS EDITOR",
        "sec_ff_custom": "CUSTOM FFLAGS (JSON)",
        "sec_game": "POWER & GAMING TWEAKS", "sec_net": "NETWORK & LATENCY",
        "sec_start": "USER STARTUP APPS (HKCU)", "sec_tools": "WINDOWS SYSTEM TOOLS",
        "sec_lang": "INTERFACE LANGUAGE", "sec_about": "0XTENKA0P OFFICIAL APPS",
        "sec_prefs": "OPTIMIZER SETTINGS",
        "btn_opt_all": "⚡  One-Click Optimize All",
        "btn_trim_ram": "Trim Background RAM (Free Memory)",
        "btn_flush_dns_q": "Flush DNS & Refresh Network",
        "btn_clean_q": "Clean Temp + Roblox Logs",
        "lbl_temp": "Windows Temp", "lbl_roblox": "Roblox Logs & Cache",
        "lbl_browser": "Browser Cache", "lbl_shaders": "DX / GPU Shader Cache",
        "lbl_prefetch": "Windows Prefetch", "lbl_bin": "Empty Recycle Bin",
        "btn_scan": "Scan Junk Size", "btn_clean": "Clean Selected",
        "ff_fps": "FPS Cap (empty = off)", "ff_postfx": "Disable PostFX / Blur",
        "ff_shadows": "Disable Shadows (FPS)", "ff_gray": "Gray Sky (Clear View)",
        "ff_lowtex": "Low Texture Quality", "ff_nograss": "Disable Grass (FPS)",
        "ff_lowfrm": "Lowest Quality Level (Max FPS)", "ff_lowlight": "Classic Low Lighting",
        "btn_ff_apply": "Apply FFlags", "btn_ff_reset": "Reset FFlags",
        "btn_launch_rbx": "▶  Launch Roblox (Apply FFlags)",
        "btn_pwr_high": "Power Plan: High Performance",
        "btn_pwr_ult": "Power Plan: Ultimate Performance",
        "btn_pwr_bal": "Power Plan: Balanced (Default)",
        "btn_gm_on": "Enable Windows Game Mode",
        "btn_dvr_off": "Disable Xbox Game Bar / DVR (FPS Boost)",
        "btn_mouse_raw": "Disable Mouse Accel (1:1 Aim)",
        "btn_dns": "Flush DNS Cache (ipconfig /flushdns)",
        "btn_arp": "Clear ARP Cache (arp -d *)",
        "btn_ip": "Release & Renew IP (ipconfig /renew)",
        "btn_refresh": "Refresh", "btn_remove": "Remove Selected", "btn_taskmgr": "Task Manager",
        "btn_diskcln": "Disk Cleanup", "btn_resmon": "Resource Mon", "btn_visfx": "Visual FX",
        "about_desc": "Official 0xTenka0p Apps Suite (Auto Clicker & Optimizer)\nBuilt for Roblox: Booga Booga (Reborn) and Windows gaming.",
        "btn_open_site": "🌐  Open Website (tenka0p-hub.netlify.app)",
        "btn_open_gh": "💻  Open GitHub Repository",
        "pref_snow": "Background Snow Animation",
        "pref_topmost": "Always On Top",
        "pref_autoboost": "Auto-Trim RAM on Startup",
        "ready_log": "Ready. Select an optimization or click Optimize All.",
    },
    "ru": {
        "btn_admin": "🛡  Запустить от имени Администратора",
        "btn_admin_ok": "🛡  Права Администратора активны",

        "subtitle": "ОПТИМИЗАТОР СИСТЕМЫ, FFLAGS И ИГР",
        "tab_monitor": "Монитор", "tab_cleaner": "Очистка", "tab_fflags": "FFlags",
        "tab_gaming": "Игры", "tab_startup": "Запуск", "tab_lang": "Язык", "tab_about": "О нас",
        "sec_mon": "ТОЧНЫЙ МОНИТОРИНГ СИСТЕМЫ", "sec_quick": "БЫСТРОЕ УСКОРЕНИЕ",
        "sec_clean": "ГЛУБОКАЯ ОЧИСТКА МУСОРА", "sec_fflags": "РЕДАКТОР ROBLOX FFLAGS",
        "sec_ff_custom": "СВОИ FFLAGS (JSON)",
        "sec_game": "ПИТАНИЕ И ИГРОВЫЕ ТВИКИ", "sec_net": "СЕТЬ И ПИНГ",
        "sec_start": "АВТОЗАГРУЗКА (HKCU)", "sec_tools": "СИСТЕМНЫЕ УТИЛИТЫ WINDOWS",
        "sec_lang": "ЯЗЫК ИНТЕРФЕЙСА", "sec_about": "НАШИ ПРИЛОЖЕНИЯ 0XTENKA0P",
        "sec_prefs": "НАСТРОЙКИ ПРОГРАММЫ",
        "btn_opt_all": "⚡  Оптимизировать всё в 1 клик",
        "btn_trim_ram": "Очистить фоновую RAM память",
        "btn_flush_dns_q": "Сбросить DNS и обновить сеть",
        "btn_clean_q": "Очистить Temp + логи Roblox",
        "lbl_temp": "Windows Temp", "lbl_roblox": "Логи и кэш Roblox",
        "lbl_browser": "Кэш браузеров", "lbl_shaders": "Кэш шейдеров DX / GPU",
        "lbl_prefetch": "Кэш Windows Prefetch", "lbl_bin": "Очистить Корзину",
        "btn_scan": "Проверить размер", "btn_clean": "Очистить выбранное",
        "ff_fps": "Лимит FPS (пусто = выкл)", "ff_postfx": "Убрать PostFX / размытие",
        "ff_shadows": "Отключить тени (+FPS)", "ff_gray": "Серое небо (Clear Sky)",
        "ff_lowtex": "Низкие текстуры", "ff_nograss": "Отключить траву (+FPS)",
        "ff_lowfrm": "Минимальный рендер (Max FPS)", "ff_lowlight": "Упрощённое освещение",
        "btn_ff_apply": "Применить FFlags", "btn_ff_reset": "Сбросить FFlags",
        "btn_launch_rbx": "▶  Запустить Roblox (с FFlags)",
        "btn_pwr_high": "Питание: Высокая производительность",
        "btn_pwr_ult": "Питание: Максимальная производительность",
        "btn_pwr_bal": "Питание: Сбалансированная",
        "btn_gm_on": "Включить Игровой режим Windows",
        "btn_dvr_off": "Отключить Xbox Game Bar / DVR (+FPS)",
        "btn_mouse_raw": "Убрать акселерацию мыши (1:1)",
        "btn_dns": "Сбросить DNS (ipconfig /flushdns)",
        "btn_arp": "Очистить ARP-кэш (arp -d *)",
        "btn_ip": "Обновить IP-адрес (ipconfig /renew)",
        "btn_refresh": "Обновить", "btn_remove": "Удалить", "btn_taskmgr": "Диспетчер",
        "btn_diskcln": "Очистка диска", "btn_resmon": "Монитор рес.", "btn_visfx": "Эффекты",
        "about_desc": "Официальная линейка приложений 0xTenka0p (Auto Clicker и Optimizer)\nСоздано для Roblox: Booga Booga (Reborn) и оптимизации Windows.",
        "btn_open_site": "🌐  Открыть наш сайт (tenka0p-hub.netlify.app)",
        "btn_open_gh": "💻  Открыть наш GitHub",
        "pref_snow": "Падающий снег на фоне",
        "pref_topmost": "Поверх всех окон",
        "pref_autoboost": "Очищать RAM при запуске",
        "ready_log": "Готово. Выбери нужное действие или нажми Оптимизировать всё.",
    },
    "uk": {
        "btn_admin": "🛡  Запустити від Адміністратора",
        "btn_admin_ok": "🛡  Права Адміністратора активні",

        "subtitle": "ОПТИМІЗАТОР СИСТЕМИ, FFLAGS ТА ІГОР",
        "tab_monitor": "Монітор", "tab_cleaner": "Очистка", "tab_fflags": "FFlags",
        "tab_gaming": "Ігри", "tab_startup": "Запуск", "tab_lang": "Мова", "tab_about": "Про нас",
        "sec_mon": "ТОЧНИЙ МОНІТОРИНГ СИСТЕМИ", "sec_quick": "ШВИДКЕ ПРИСКОРЕННЯ",
        "sec_clean": "ГЛИБОКЕ ОЧИЩЕННЯ СМІТТЯ", "sec_fflags": "РЕДАКТОР ROBLOX FFLAGS",
        "sec_ff_custom": "ВЛАСНІ FFLAGS (JSON)",
        "sec_game": "ЖИВЛЕННЯ ТА ІГРОВІ ТВІКИ", "sec_net": "МЕРЕЖА ТА ПІНГ",
        "sec_start": "АВТОЗАВАНТАЖЕННЯ (HKCU)", "sec_tools": "СИСТЕМНІ УТИЛІТИ WINDOWS",
        "sec_lang": "МОВА ІНТЕРФЕЙСУ", "sec_about": "НАШІ ПРОГРАМИ 0XTENKA0P",
        "sec_prefs": "НАЛАШТУВАННЯ ПРОГРАМИ",
        "btn_opt_all": "⚡  Оптимізувати все в 1 клік",
        "btn_trim_ram": "Очистити фонову RAM пам'ять",
        "btn_flush_dns_q": "Скинути DNS та оновити мережу",
        "btn_clean_q": "Очистити Temp + логи Roblox",
        "lbl_temp": "Windows Temp", "lbl_roblox": "Логи та кеш Roblox",
        "lbl_browser": "Кеш браузерів", "lbl_shaders": "Кеш шейдерів DX / GPU",
        "lbl_prefetch": "Кеш Windows Prefetch", "lbl_bin": "Очистити Кошик",
        "btn_scan": "Сканувати розмір", "btn_clean": "Очистити обране",
        "ff_fps": "Ліміт FPS (пусто = вимк)", "ff_postfx": "Прибрати PostFX / блюр",
        "ff_shadows": "Вимкнути тіні (+FPS)", "ff_gray": "Сіре небо (Clear Sky)",
        "ff_lowtex": "Низькі текстури", "ff_nograss": "Вимкнути траву (+FPS)",
        "ff_lowfrm": "Мінімальний рендер (Max FPS)", "ff_lowlight": "Спрощене освітлення",
        "btn_ff_apply": "Застосувати FFlags", "btn_ff_reset": "Скинути FFlags",
        "btn_launch_rbx": "▶  Запустити Roblox (з FFlags)",
        "btn_pwr_high": "Живлення: Висока продуктивність",
        "btn_pwr_ult": "Живлення: Максимальна продуктивність",
        "btn_pwr_bal": "Живлення: Збалансована",
        "btn_gm_on": "Увімкнути Ігровий режим Windows",
        "btn_dvr_off": "Вимкнути Xbox Game Bar / DVR (+FPS)",
        "btn_mouse_raw": "Прибрати акселерацію миші (1:1)",
        "btn_dns": "Скинути DNS (ipconfig /flushdns)",
        "btn_arp": "Очистити ARP-кеш (arp -d *)",
        "btn_ip": "Оновити IP-адресу (ipconfig /renew)",
        "btn_refresh": "Оновити", "btn_remove": "Видалити", "btn_taskmgr": "Диспетчер",
        "btn_diskcln": "Очищення диска", "btn_resmon": "Монітор рес.", "btn_visfx": "Ефекти",
        "about_desc": "Офіційні програми 0xTenka0p (Auto Clicker та Optimizer)\nСтворено для Roblox: Booga Booga (Reborn) та оптимізації Windows.",
        "btn_open_site": "🌐  Відкрити наш сайт (tenka0p-hub.netlify.app)",
        "btn_open_gh": "💻  Відкрити наш GitHub",
        "pref_snow": "Сніг на фоні",
        "pref_topmost": "Поверх усіх вікон",
        "pref_autoboost": "Очищати RAM при запуску",
        "ready_log": "Готово. Обери дію або натисни Оптимізувати все.",
    },
    "ja": {
        "btn_admin": "🛡  管理者として再起動",
        "btn_admin_ok": "🛡  管理者権限で実行中",

        "subtitle": "システム・FFLAGS・ゲーム最適化",
        "tab_monitor": "監視", "tab_cleaner": "掃除", "tab_fflags": "FFlags",
        "tab_gaming": "ゲーム", "tab_startup": "起動", "tab_lang": "言語", "tab_about": "アプリ",
        "sec_mon": "システムモニター", "sec_quick": "クイックブースト",
        "sec_clean": "ジャンククリーナー", "sec_fflags": "ROBLOX FFLAGS",
        "sec_ff_custom": "カスタム FFLAGS (JSON)",
        "sec_game": "電源＆ゲーム設定", "sec_net": "ネットワーク＆遅延",
        "sec_start": "スタートアップ (HKCU)", "sec_tools": "WINDOWSツール",
        "sec_lang": "表示言語", "sec_about": "0XTENKA0P 公式アプリ",
        "sec_prefs": "設定",
        "btn_opt_all": "⚡  ワンクリック最適化",
        "btn_trim_ram": "バックグラウンドRAMを解放",
        "btn_flush_dns_q": "DNSフラッシュ＆通信更新",
        "btn_clean_q": "TempとRobloxログを削除",
        "lbl_temp": "Windows Temp", "lbl_roblox": "Robloxログ",
        "lbl_browser": "ブラウザキャッシュ", "lbl_shaders": "GPUシェーダーキャッシュ",
        "lbl_prefetch": "Prefetchキャッシュ", "lbl_bin": "ごみ箱を空にする",
        "btn_scan": "サイズをスキャン", "btn_clean": "選択項目を削除",
        "ff_fps": "FPS上限 (空欄=無制限)", "ff_postfx": "PostFX / ブラー無効",
        "ff_shadows": "影を無効化 (+FPS)", "ff_gray": "グレースカイ",
        "ff_lowtex": "低テクスチャ品質", "ff_nograss": "草を非表示 (+FPS)",
        "ff_lowfrm": "最低描画品質 (Max FPS)", "ff_lowlight": "軽量ライティング",
        "btn_ff_apply": "FFlagsを適用", "btn_ff_reset": "FFlagsをリセット",
        "btn_launch_rbx": "▶  Robloxを起動 (FFlags適用)",
        "btn_pwr_high": "電源プラン: 高パフォーマンス",
        "btn_pwr_ult": "電源プラン: 究極のパフォーマンス",
        "btn_pwr_bal": "電源プラン: バランス",
        "btn_gm_on": "Windowsゲームモードを有効化",
        "btn_dvr_off": "Xbox Game Bar / DVRを無効化",
        "btn_mouse_raw": "マウス加速を無効化 (1:1)",
        "btn_dns": "DNSキャッシュ削除 (ipconfig /flushdns)",
        "btn_arp": "ARPキャッシュ削除 (arp -d *)",
        "btn_ip": "IPアドレス更新 (ipconfig /renew)",
        "btn_refresh": "更新", "btn_remove": "削除", "btn_taskmgr": "タスクMgr",
        "btn_diskcln": "ディスク清掃", "btn_resmon": "リソース", "btn_visfx": "視覚効果",
        "about_desc": "0xTenka0p 公式アプリ (Auto Clicker & Optimizer)\nRoblox: Booga Booga (Reborn) と Windows 最適化向け。",
        "btn_open_site": "🌐  公式サイト (tenka0p-hub.netlify.app)",
        "btn_open_gh": "💻  GitHub リポジトリ",
        "pref_snow": "背景の雪アニメーション",
        "pref_topmost": "常に最前面に表示",
        "pref_autoboost": "起動時にRAMを解放",
        "ready_log": "準備完了。最適化メニューを選択してください。",
    },
    "zh": {
        "btn_admin": "🛡  以管理员身份重启",
        "btn_admin_ok": "🛡  已获取管理员权限",

        "subtitle": "系统、FFLAGS 与游戏加速优化器",
        "tab_monitor": "监控", "tab_cleaner": "清理", "tab_fflags": "FFlags",
        "tab_gaming": "游戏", "tab_startup": "启动项", "tab_lang": "语言", "tab_about": "关于",
        "sec_mon": "实时系统监控", "sec_quick": "一键加速",
        "sec_clean": "深度垃圾清理", "sec_fflags": "ROBLOX FFLAGS 编辑器",
        "sec_ff_custom": "自定义 FFLAGS (JSON)",
        "sec_game": "电源与游戏优化", "sec_net": "网络与延迟",
        "sec_start": "用户启动项 (HKCU)", "sec_tools": "WINDOWS 系统工具",
        "sec_lang": "界面语言", "sec_about": "0XTENKA0P 官方应用",
        "sec_prefs": "软件设置",
        "btn_opt_all": "⚡  一键全面优化",
        "btn_trim_ram": "释放后台内存 (RAM)",
        "btn_flush_dns_q": "刷新 DNS 与网络缓存",
        "btn_clean_q": "清理 Temp 与 Roblox 日志",
        "lbl_temp": "系统临时文件", "lbl_roblox": "Roblox 日志与缓存",
        "lbl_browser": "浏览器缓存", "lbl_shaders": "DX / GPU 着色器缓存",
        "lbl_prefetch": "Windows 预读取", "lbl_bin": "清空回收站",
        "btn_scan": "扫描垃圾大小", "btn_clean": "清理选中项",
        "ff_fps": "FPS 上限 (留空=关闭)", "ff_postfx": "关闭 PostFX / 模糊",
        "ff_shadows": "关闭阴影 (+FPS)", "ff_gray": "灰白天空 (清晰视野)",
        "ff_lowtex": "低纹理质量", "ff_nograss": "关闭草地 (+FPS)",
        "ff_lowfrm": "最低渲染质量 (Max FPS)", "ff_lowlight": "经典低光照",
        "btn_ff_apply": "应用 FFlags", "btn_ff_reset": "重置 FFlags",
        "btn_launch_rbx": "▶  启动 Roblox (应用 FFlags)",
        "btn_pwr_high": "电源计划: 高性能",
        "btn_pwr_ult": "电源计划: 卓越性能",
        "btn_pwr_bal": "电源计划: 平衡",
        "btn_gm_on": "启用 Windows 游戏模式",
        "btn_dvr_off": "禁用 Xbox Game Bar / DVR",
        "btn_mouse_raw": "关闭鼠标加速 (1:1 瞄准)",
        "btn_dns": "刷新 DNS (ipconfig /flushdns)",
        "btn_arp": "清除 ARP 缓存 (arp -d *)",
        "btn_ip": "续订 IP 地址 (ipconfig /renew)",
        "btn_refresh": "刷新", "btn_remove": "移除", "btn_taskmgr": "任务管理器",
        "btn_diskcln": "磁盘清理", "btn_resmon": "资源监视", "btn_visfx": "视觉效果",
        "about_desc": "0xTenka0p 官方应用套装 (Auto Clicker & Optimizer)\n专为 Roblox: Booga Booga (Reborn) 与 Windows 优化打造。",
        "btn_open_site": "🌐  打开官网 (tenka0p-hub.netlify.app)",
        "btn_open_gh": "💻  打开 GitHub 仓库",
        "pref_snow": "背景飘雪特效",
        "pref_topmost": "窗口置顶",
        "pref_autoboost": "启动时自动释放 RAM",
        "ready_log": "就绪。请选择优化功能或点击一键优化。",
    },
    "sg": {
        "btn_admin": "🛡  Run as Admin (Unlock All)",
        "btn_admin_ok": "🛡  Admin Mode Active",

        "subtitle": "SYSTEM, CLEANER, FFLAGS & GAMING (SG)",
        "tab_monitor": "Monitor", "tab_cleaner": "Cleaner", "tab_fflags": "FFlags",
        "tab_gaming": "Gaming", "tab_startup": "Startup", "tab_lang": "Lang", "tab_about": "Apps",
        "sec_mon": "LIVE SYSTEM MONITOR", "sec_quick": "QUICK BOOST",
        "sec_clean": "DEEP JUNK CLEANER", "sec_fflags": "ROBLOX FFLAGS EDITOR",
        "sec_ff_custom": "CUSTOM FFLAGS (JSON)",
        "sec_game": "POWER & GAMING TWEAKS", "sec_net": "NETWORK & PING",
        "sec_start": "USER STARTUP APPS (HKCU)", "sec_tools": "WINDOWS SYSTEM TOOLS",
        "sec_lang": "LANGUAGE (SINGAPORE)", "sec_about": "0XTENKA0P OFFICIAL APPS",
        "sec_prefs": "OPTIMIZER SETTINGS",
        "btn_opt_all": "⚡  One-Click Optimize All",
        "btn_trim_ram": "Clear Background RAM (Free Memory)",
        "btn_flush_dns_q": "Flush DNS & Refresh Network",
        "btn_clean_q": "Clean Temp + Roblox Logs",
        "lbl_temp": "Windows Temp", "lbl_roblox": "Roblox Logs & Cache",
        "lbl_browser": "Browser Cache", "lbl_shaders": "DX / GPU Shader Cache",
        "lbl_prefetch": "Windows Prefetch", "lbl_bin": "Empty Recycle Bin",
        "btn_scan": "Scan Junk Size", "btn_clean": "Clean Selected",
        "ff_fps": "FPS Cap (empty = off)", "ff_postfx": "Off PostFX / Blur",
        "ff_shadows": "Off Shadows (More FPS)", "ff_gray": "Gray Sky (Clear View)",
        "ff_lowtex": "Low Texture Quality", "ff_nograss": "Off Grass (More FPS)",
        "ff_lowfrm": "Lowest Quality (Max FPS)", "ff_lowlight": "Classic Low Lighting",
        "btn_ff_apply": "Apply FFlags", "btn_ff_reset": "Reset FFlags",
        "btn_launch_rbx": "▶  Launch Roblox (With FFlags)",
        "btn_pwr_high": "Power Plan: High Performance",
        "btn_pwr_ult": "Power Plan: Ultimate Performance",
        "btn_pwr_bal": "Power Plan: Balanced",
        "btn_gm_on": "Enable Windows Game Mode",
        "btn_dvr_off": "Off Xbox Game Bar / DVR (More FPS)",
        "btn_mouse_raw": "Off Mouse Accel (1:1 Aim)",
        "btn_dns": "Flush DNS Cache (ipconfig /flushdns)",
        "btn_arp": "Clear ARP Cache (arp -d *)",
        "btn_ip": "Renew IP Address (ipconfig /renew)",
        "btn_refresh": "Refresh", "btn_remove": "Remove", "btn_taskmgr": "Task Mgr",
        "btn_diskcln": "Disk Clean", "btn_resmon": "Res Mon", "btn_visfx": "Visual FX",
        "about_desc": "Official 0xTenka0p Apps Suite (Auto Clicker & Optimizer)\nBuilt for Roblox: Booga Booga (Reborn) & Windows gaming.",
        "btn_open_site": "🌐  Open Website (tenka0p-hub.netlify.app)",
        "btn_open_gh": "💻  Open GitHub Repo",
        "pref_snow": "Background Snow Animation",
        "pref_topmost": "Always On Top",
        "pref_autoboost": "Auto-Trim RAM on Startup",
        "ready_log": "Steady lah! Pick an option or click Optimize All.",
    },
}


def _is_admin() -> bool:
    if not IS_WIN:
        return False
    try:
        return bool(_shell32.IsUserAnAdmin())
    except Exception:
        return False


def _ft_to_int(ft) -> int:
    return (ft.dwHighDateTime << 32) | ft.dwLowDateTime


def _get_cpu_times():
    if not IS_WIN:
        return 0, 0
    try:
        idle, kernel, user = FILETIME(), FILETIME(), FILETIME()
        if _kernel32.GetSystemTimes(ctypes.byref(idle), ctypes.byref(kernel), ctypes.byref(user)):
            return _ft_to_int(idle), _ft_to_int(kernel) + _ft_to_int(user)
    except Exception:
        pass
    return 0, 0


def _get_ram_info():
    if IS_WIN:
        try:
            mem = MEMORYSTATUSEX()
            mem.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
            if _kernel32.GlobalMemoryStatusEx(ctypes.byref(mem)):
                total_gb = mem.ullTotalPhys / (1024 ** 3)
                used_gb = (mem.ullTotalPhys - mem.ullAvailPhys) / (1024 ** 3)
                return mem.dwMemoryLoad, used_gb, total_gb
        except Exception:
            pass
    return 0, 0.0, 0.0


def _get_disk_free_gb():
    try:
        drive = os.environ.get("SystemDrive", "C:") + "\\" if IS_WIN else "/"
        usage = shutil.disk_usage(drive)
        return usage.free / (1024 ** 3), usage.total / (1024 ** 3)
    except Exception:
        return 0.0, 0.0


def _get_process_count() -> int:
    if not IS_WIN:
        return 0
    try:
        pids = (wintypes.DWORD * 2048)()
        cb = wintypes.DWORD()
        if _psapi.EnumProcesses(ctypes.byref(pids), ctypes.sizeof(pids), ctypes.byref(cb)):
            return cb.value // ctypes.sizeof(wintypes.DWORD)
    except Exception:
        pass
    return 0


def _get_uptime_str() -> str:
    if not IS_WIN:
        return "--"
    try:
        sec = int(_kernel32.GetTickCount64() // 1000)
        h, rem = divmod(sec, 3600)
        m, _ = divmod(rem, 60)
        return f"{h}h {m:02d}m"
    except Exception:
        return "--"


def _hsv_hex(h: float, s: float = 0.72, v: float = 0.96) -> str:
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, s, v)
    return f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}"


def _round_rect_pts(x1, y1, x2, y2, r):
    return [
        x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
        x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
        x1, y2, x1, y2 - r, x1, y1 + r, x1, y1,
    ]


class RoundedButton(tk.Canvas):
    def __init__(
        self, parent, text: str = "", width: int = 100, height: int = 34, radius: int = 9,
        bg_parent: str = CARD, fill: str = BTN_BG, hover_fill: str = BTN_HOVER,
        fg: str = TEXT, border: str = CARD_BORDER, font=("Segoe UI", 9, "bold"),
        command=None,
    ):
        super().__init__(
            parent, width=width, height=height, bg=bg_parent,
            highlightthickness=0, cursor="hand2"
        )
        self._btn_w = width
        self._btn_h = height
        self._fill = fill
        self._hover_fill = hover_fill
        self._border = border
        self._command = command
        self._hovered = False

        pts = _round_rect_pts(1, 1, width - 1, height - 1, radius)
        self._rect = self.create_polygon(
            *pts, smooth=True, fill=fill, outline=border if border else fill, width=1
        )
        self._txt = self.create_text(width // 2, height // 2, text=text, fill=fg, font=font)

        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_click)

    def _on_enter(self, _e):
        self._hovered = True
        self.itemconfig(self._rect, fill=self._hover_fill)

    def _on_leave(self, _e):
        self._hovered = False
        self.itemconfig(self._rect, fill=self._fill)

    def _on_click(self, _e):
        if self._command:
            self._command()

    def set_text(self, text: str):
        self.itemconfig(self._txt, text=text)

    def set_style(self, fill: str, hover_fill: str | None = None, fg: str | None = None, border: str | None = None):
        self._fill = fill
        if hover_fill is not None:
            self._hover_fill = hover_fill
        if fg is not None:
            self.itemconfig(self._txt, fill=fg)
        if border is not None:
            self._border = border
        self.itemconfig(
            self._rect,
            fill=self._hover_fill if self._hovered else self._fill,
            outline=self._border if self._border else self._fill,
        )


class PillSwitch(tk.Canvas):
    def __init__(self, parent, var: tk.BooleanVar, bg_parent: str = CARD, accent: str = "#38bdf8", on_change=None):
        super().__init__(
            parent, width=44, height=22, bg=bg_parent,
            highlightthickness=0, cursor="hand2"
        )
        self._var = var
        self._accent = accent
        self._on_change = on_change

        pts = _round_rect_pts(1, 2, 43, 20, 9)
        self._track = self.create_polygon(*pts, smooth=True, fill=BTN_BG, outline=CARD_BORDER, width=1)
        self._knob = self.create_oval(4, 4, 18, 18, fill=TEXT_DIM, outline="")

        self.bind("<Button-1>", self._toggle)
        self.refresh()

    def _toggle(self, _e=None):
        self._var.set(not self._var.get())
        self.refresh()
        if self._on_change:
            self._on_change()

    def set_accent(self, accent: str):
        self._accent = accent
        if self._var.get():
            self.itemconfig(self._track, fill=accent, outline=accent)

    def refresh(self):
        if self._var.get():
            self.itemconfig(self._track, fill=self._accent, outline=self._accent)
            self.coords(self._knob, 26, 4, 40, 18)
            self.itemconfig(self._knob, fill="#ffffff")
        else:
            self.itemconfig(self._track, fill=BTN_BG, outline=CARD_BORDER)
            self.coords(self._knob, 4, 4, 18, 18)
            self.itemconfig(self._knob, fill=TEXT_DIM)


class OptimizerApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("0xTenka0p optimizer")
        self.width = 456
        self.height = 708
        self.root.geometry(f"{self.width}x{self.height}")
        self.root.resizable(False, False)
        self.root.configure(bg=BG)

        self.running = True
        self.busy = False
        self.current_tab = "monitor"
        self.lang = "en"
        self.hue = 0.54
        self.frame_tick = 0
        self.snowflakes = []
        self.switches = []
        self.cards = []
        self.sec_titles = []
        self._i18n_widgets = []

        self._prev_idle, self._prev_total = _get_cpu_times()

        # Monitor vars
        self.cpu_var = tk.StringVar(value="CPU:   --%   |   Procs: --   |   Up: --")
        self.ram_var = tk.StringVar(value="RAM:   --")
        self.disk_var = tk.StringVar(value="Disk:   --   |   Ping: --")
        self.temp_var = tk.StringVar(value="Junk:   Scanning...")
        self.status_var = tk.StringVar(value="READY")

        # Cleaner toggles
        self.cln_temp = tk.BooleanVar(value=True)
        self.cln_roblox = tk.BooleanVar(value=True)
        self.cln_browser = tk.BooleanVar(value=True)
        self.cln_shaders = tk.BooleanVar(value=True)
        self.cln_prefetch = tk.BooleanVar(value=False)
        self.cln_bin = tk.BooleanVar(value=False)
        self.cln_sizes = {
            "temp": tk.StringVar(value="--"),
            "roblox": tk.StringVar(value="--"),
            "browser": tk.StringVar(value="--"),
            "shaders": tk.StringVar(value="--"),
            "prefetch": tk.StringVar(value="--"),
            "bin": tk.StringVar(value=""),
        }

        # FFlags vars
        self.ff_path_var = tk.StringVar(value="Target: Detecting...")
        self.ff_fps_var = tk.StringVar(value="")
        self.ff_postfx = tk.BooleanVar(value=False)
        self.ff_shadows = tk.BooleanVar(value=False)
        self.ff_gray = tk.BooleanVar(value=False)
        self.ff_lowtex = tk.BooleanVar(value=False)
        self.ff_nograss = tk.BooleanVar(value=False)
        self.ff_lowfrm = tk.BooleanVar(value=False)
        self.ff_lowlight = tk.BooleanVar(value=False)

        # Preferences
        self.pref_snow = tk.BooleanVar(value=True)
        self.pref_topmost = tk.BooleanVar(value=False)
        self.pref_autoboost = tk.BooleanVar(value=False)

        self._saved_ff_custom = ""
        self._load_config()
        self._build_ui()
        self._apply_language(self.lang)
        if self._saved_ff_custom:
            self.ff_custom_text.delete("1.0", tk.END)
            self.ff_custom_text.insert("1.0", self._saved_ff_custom)
        self._detect_fflags_target()
        self._bind_autosave()
        self._apply_topmost()
        self._init_snow()
        self._refresh_fast_stats()
        self._refresh_slow_stats()
        self._load_startup_list()
        if self.pref_autoboost.get():
            self._run_task(self._task_trim_ram)
        self._animate()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _load_config(self):
        if not os.path.exists(CONFIG_PATH):
            return
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
            if cfg.get("lang") in TRANSLATIONS:
                self.lang = cfg["lang"]
            self.cln_temp.set(bool(cfg.get("cln_temp", True)))
            self.cln_roblox.set(bool(cfg.get("cln_roblox", True)))
            self.cln_browser.set(bool(cfg.get("cln_browser", True)))
            self.cln_shaders.set(bool(cfg.get("cln_shaders", True)))
            self.cln_prefetch.set(bool(cfg.get("cln_prefetch", False)))
            self.cln_bin.set(bool(cfg.get("cln_bin", False)))
            self.ff_fps_var.set(str(cfg.get("ff_fps", "")))
            self.ff_postfx.set(bool(cfg.get("ff_postfx", False)))
            self.ff_shadows.set(bool(cfg.get("ff_shadows", False)))
            self.ff_gray.set(bool(cfg.get("ff_gray", False)))
            self.ff_lowtex.set(bool(cfg.get("ff_lowtex", False)))
            self.ff_nograss.set(bool(cfg.get("ff_nograss", False)))
            self.ff_lowfrm.set(bool(cfg.get("ff_lowfrm", False)))
            self.ff_lowlight.set(bool(cfg.get("ff_lowlight", False)))
            self._saved_ff_custom = cfg.get("ff_custom", "")
            self.pref_snow.set(bool(cfg.get("pref_snow", True)))
            self.pref_topmost.set(bool(cfg.get("pref_topmost", False)))
            self.pref_autoboost.set(bool(cfg.get("pref_autoboost", False)))
            wx, wy = cfg.get("win_x"), cfg.get("win_y")
            if isinstance(wx, int) and isinstance(wy, int):
                self.root.geometry(f"{self.width}x{self.height}+{wx}+{wy}")
        except Exception:
            pass

    def _save_config(self, *_args):
        custom_txt = ""
        if hasattr(self, "ff_custom_text"):
            custom_txt = self.ff_custom_text.get("1.0", tk.END).strip()
        cfg = {
            "lang": self.lang,
            "cln_temp": self.cln_temp.get(),
            "cln_roblox": self.cln_roblox.get(),
            "cln_browser": self.cln_browser.get(),
            "cln_shaders": self.cln_shaders.get(),
            "cln_prefetch": self.cln_prefetch.get(),
            "cln_bin": self.cln_bin.get(),
            "ff_fps": self.ff_fps_var.get(),
            "ff_postfx": self.ff_postfx.get(),
            "ff_shadows": self.ff_shadows.get(),
            "ff_gray": self.ff_gray.get(),
            "ff_lowtex": self.ff_lowtex.get(),
            "ff_nograss": self.ff_nograss.get(),
            "ff_lowfrm": self.ff_lowfrm.get(),
            "ff_lowlight": self.ff_lowlight.get(),
            "ff_custom": custom_txt,
            "pref_snow": self.pref_snow.get(),
            "pref_topmost": self.pref_topmost.get(),
            "pref_autoboost": self.pref_autoboost.get(),
            "win_x": self.root.winfo_x(),
            "win_y": self.root.winfo_y(),
        }
        try:
            with open(CONFIG_PATH, "w", encoding="utf-8") as f:
                json.dump(cfg, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

    def _bind_autosave(self):
        for var in (
            self.cln_temp, self.cln_roblox, self.cln_browser,
            self.cln_shaders, self.cln_prefetch, self.cln_bin,
            self.ff_fps_var, self.ff_postfx, self.ff_shadows,
            self.ff_gray, self.ff_lowtex, self.ff_nograss,
            self.ff_lowfrm, self.ff_lowlight,
            self.pref_snow, self.pref_topmost, self.pref_autoboost,
        ):
            var.trace_add("write", self._save_config)

    def _reg_i18n(self, widget, key: str):
        self._i18n_widgets.append((widget, key))
        return widget

    def _build_ui(self):
        self.bg_canvas = tk.Canvas(
            self.root, width=self.width, height=self.height,
            bg=BG, highlightthickness=0
        )
        self.bg_canvas.pack(fill="both", expand=True)

        self.outer_border = self.bg_canvas.create_rectangle(
            5, 5, self.width - 5, self.height - 5,
            outline="#38bdf8", width=2
        )

        # Header
        header = tk.Frame(self.bg_canvas, bg=BG)
        self.bg_canvas.create_window(self.width // 2, 30, window=header)

        self.lbl_title = tk.Label(
            header, text="⚡ 0xTenka0p optimizer",
            bg=BG, fg="#38bdf8", font=("Segoe UI", 14, "bold")
        )
        self.lbl_title.pack()
        self.lbl_subtitle = self._reg_i18n(
            tk.Label(header, text="", bg=BG, fg=TEXT_DIM, font=("Segoe UI", 7, "bold")),
            "subtitle"
        )
        self.lbl_subtitle.pack()

        # Tab Bar (7 tabs)
        self.tab_bar = tk.Frame(
            self.bg_canvas, bg=CARD,
            highlightbackground="#38bdf8", highlightthickness=1
        )
        self.bg_canvas.create_window(self.width // 2, 74, window=self.tab_bar, width=424, height=38)

        self.tab_btns = {}
        for key, i18n_key in (
            ("monitor", "tab_monitor"),
            ("cleaner", "tab_cleaner"),
            ("fflags", "tab_fflags"),
            ("gaming", "tab_gaming"),
            ("startup", "tab_startup"),
            ("lang", "tab_lang"),
            ("about", "tab_about"),
        ):
            b = RoundedButton(
                self.tab_bar, text="", width=56, height=30, radius=7,
                bg_parent=CARD, font=("Segoe UI", 7, "bold"),
                command=lambda k=key: self._switch_tab(k)
            )
            b.pack(side="left", padx=2, pady=3)
            self._reg_i18n(b, i18n_key)
            self.tab_btns[key] = b

        # Shared Bottom Log Bar
        self.log_card = tk.Frame(
            self.bg_canvas, bg=CARD,
            highlightbackground="#38bdf8", highlightthickness=1
        )
        self.bg_canvas.create_window(self.width // 2, 666, window=self.log_card, width=424, height=44)
        self.cards.append(self.log_card)

        self.log_lbl = tk.Label(
            self.log_card, text="", bg=CARD, fg=TEXT_DIM, font=("Segoe UI", 8), anchor="w", padx=12
        )
        self.log_lbl.pack(fill="both", expand=True)

        # ---- TAB 1: MONITOR ----
        self.win_mon = self._make_tab_card(202)
        self._card_header(self.win_mon, "sec_mon", with_status=True)
        for var in (self.cpu_var, self.ram_var, self.disk_var, self.temp_var):
            tk.Label(
                self.win_mon, textvariable=var, bg=CARD, fg=TEXT,
                font=("Segoe UI", 9, "bold"), anchor="w"
            ).pack(fill="x", padx=16, pady=3)
        tk.Frame(self.win_mon, bg=CARD, height=10).pack()

        self.win_quick = self._make_tab_card(458)
        self._card_header(self.win_quick, "sec_quick")
        self.btn_boost_all = self._reg_i18n(
            RoundedButton(
                self.win_quick, text="", width=392, height=40, radius=10,
                bg_parent=CARD, fill="#38bdf8", hover_fill="#0ea5e9",
                command=lambda: self._run_task(self._task_optimize_all)
            ),
            "btn_opt_all"
        )
        self.btn_boost_all.pack(padx=16, pady=(4, 8))

        for i18n_key, fn in (
            ("btn_trim_ram", self._task_trim_ram),
            ("btn_flush_dns_q", self._task_flush_dns),
            ("btn_clean_q", self._task_clean_quick),
        ):
            b = self._reg_i18n(
                RoundedButton(
                    self.win_quick, text="", width=392, height=34, radius=8,
                    bg_parent=CARD, fill=BTN_BG, hover_fill=BTN_HOVER, border=CARD_BORDER,
                    font=("Segoe UI", 9, "bold"),
                    command=lambda f=fn: self._run_task(f)
                ),
                i18n_key
            )
            b.pack(padx=16, pady=4)
        self.btn_admin = self._reg_i18n(
            RoundedButton(
                self.win_quick, text="", width=392, height=34, radius=8,
                bg_parent=CARD, fill=BTN_BG, hover_fill=BTN_HOVER,
                fg=GREEN if _is_admin() else YELLOW, border=CARD_BORDER,
                font=("Segoe UI", 9, "bold"),
                command=self._restart_as_admin
            ),
            "btn_admin_ok" if _is_admin() else "btn_admin"
        )
        self.btn_admin.pack(padx=16, pady=(4, 0))
        tk.Frame(self.win_quick, bg=CARD, height=12).pack()

        # ---- TAB 2: CLEANER ----
        self.win_clean = self._make_tab_card(322)
        self._card_header(self.win_clean, "sec_clean")

        for i18n_key, size_key, var in (
            ("lbl_temp", "temp", self.cln_temp),
            ("lbl_roblox", "roblox", self.cln_roblox),
            ("lbl_browser", "browser", self.cln_browser),
            ("lbl_shaders", "shaders", self.cln_shaders),
            ("lbl_prefetch", "prefetch", self.cln_prefetch),
            ("lbl_bin", "bin", self.cln_bin),
        ):
            r = self._row(self.win_clean, i18n_key, width=25)
            tk.Label(
                r, textvariable=self.cln_sizes[size_key], bg=CARD, fg=TEXT_DIM,
                font=("Segoe UI", 8, "bold"), width=9, anchor="e"
            ).pack(side="left", padx=(0, 8))
            self._switch(r, var).pack(side="right")

        clean_btns = tk.Frame(self.win_clean, bg=CARD)
        clean_btns.pack(fill="x", padx=16, pady=(12, 14))
        self._reg_i18n(
            RoundedButton(
                clean_btns, text="", width=190, height=36, radius=9,
                bg_parent=CARD, fill=BTN_BG, hover_fill=BTN_HOVER, border=CARD_BORDER,
                command=lambda: self._run_task(self._task_scan_junk)
            ),
            "btn_scan"
        ).pack(side="left", padx=(0, 8))
        self.btn_clean_now = self._reg_i18n(
            RoundedButton(
                clean_btns, text="", width=190, height=36, radius=9,
                bg_parent=CARD, fill="#38bdf8", hover_fill="#0ea5e9",
                command=lambda: self._run_task(self._task_clean_selected)
            ),
            "btn_clean"
        )
        self.btn_clean_now.pack(side="left")

        # ---- TAB 3: ROBLOX FFLAGS ----
        self.win_fflags = self._make_tab_card(244)
        self._card_header(self.win_fflags, "sec_fflags")

        tk.Label(
            self.win_fflags, textvariable=self.ff_path_var, bg=CARD, fg=TEXT_DIM,
            font=("Segoe UI", 8), anchor="w"
        ).pack(fill="x", padx=16, pady=(0, 2))

        r_fps = self._row(self.win_fflags, "ff_fps", width=28, pady=4)
        tk.Entry(
            r_fps, textvariable=self.ff_fps_var, width=8, bg=INPUT_BG, fg=TEXT,
            insertbackground=TEXT, relief="flat", font=("Segoe UI", 9),
            justify="center", highlightbackground=CARD_BORDER,
            highlightcolor="#38bdf8", highlightthickness=1
        ).pack(side="right")

        for i18n_key, var in (
            ("ff_postfx", self.ff_postfx),
            ("ff_shadows", self.ff_shadows),
            ("ff_gray", self.ff_gray),
            ("ff_lowtex", self.ff_lowtex),
            ("ff_nograss", self.ff_nograss),
            ("ff_lowfrm", self.ff_lowfrm),
            ("ff_lowlight", self.ff_lowlight),
        ):
            r = self._row(self.win_fflags, i18n_key, width=30, pady=3)
            self._switch(r, var).pack(side="right")
        tk.Frame(self.win_fflags, bg=CARD, height=6).pack()

        self.win_fflags_custom = self._make_tab_card(526)
        self._card_header(self.win_fflags_custom, "sec_ff_custom")
        self.ff_custom_text = tk.Text(
            self.win_fflags_custom, height=4, bg=INPUT_BG, fg=TEXT,
            insertbackground=TEXT, relief="flat", font=("Consolas", 8),
            highlightbackground=CARD_BORDER, highlightcolor="#38bdf8", highlightthickness=1
        )
        self.ff_custom_text.pack(fill="x", padx=16, pady=(0, 8))
        self.ff_custom_text.insert("1.0", "{\n}")

        ff_btns = tk.Frame(self.win_fflags_custom, bg=CARD)
        ff_btns.pack(fill="x", padx=16, pady=(0, 8))
        self.btn_ff_apply = self._reg_i18n(
            RoundedButton(
                ff_btns, text="", width=190, height=34, radius=9,
                bg_parent=CARD, fill="#38bdf8", hover_fill="#0ea5e9",
                command=lambda: self._run_task(self._task_apply_fflags)
            ),
            "btn_ff_apply"
        )
        self.btn_ff_apply.pack(side="left", padx=(0, 8))
        self._reg_i18n(
            RoundedButton(
                ff_btns, text="", width=190, height=34, radius=9,
                bg_parent=CARD, fill=BTN_BG, hover_fill=BTN_HOVER, fg=RED, border=CARD_BORDER,
                command=lambda: self._run_task(self._task_reset_fflags)
            ),
            "btn_ff_reset"
        ).pack(side="left")

        self.btn_launch_rbx = self._reg_i18n(
            RoundedButton(
                self.win_fflags_custom, text="", width=388, height=34, radius=9,
                bg_parent=CARD, fill="#22c55e", hover_fill="#16a34a",
                command=lambda: self._run_task(self._task_launch_roblox)
            ),
            "btn_launch_rbx"
        )
        self.btn_launch_rbx.pack(padx=16, pady=(0, 10))

        # ---- TAB 4: GAMING & NET ----
        self.win_game = self._make_tab_card(244)
        self._card_header(self.win_game, "sec_game")

        for i18n_key, fn in (
            ("btn_pwr_high", lambda: self._set_power_plan("high")),
            ("btn_pwr_ult", lambda: self._set_power_plan("ultimate")),
            ("btn_pwr_bal", lambda: self._set_power_plan("balanced")),
            ("btn_gm_on", lambda: self._set_game_mode(True)),
            ("btn_dvr_off", lambda: self._set_game_dvr(False)),
            ("btn_mouse_raw", self._task_disable_mouse_accel),
        ):
            self._reg_i18n(
                RoundedButton(
                    self.win_game, text="", width=392, height=32, radius=8,
                    bg_parent=CARD, fill=BTN_BG, hover_fill=BTN_HOVER, border=CARD_BORDER,
                    font=("Segoe UI", 8, "bold"),
                    command=lambda f=fn: self._run_task(f)
                ),
                i18n_key
            ).pack(padx=16, pady=3)
        tk.Frame(self.win_game, bg=CARD, height=10).pack()

        self.win_net = self._make_tab_card(498)
        self._card_header(self.win_net, "sec_net")
        for i18n_key, fn in (
            ("btn_dns", self._task_flush_dns),
            ("btn_arp", self._task_clear_arp),
            ("btn_ip", self._task_renew_ip),
        ):
            self._reg_i18n(
                RoundedButton(
                    self.win_net, text="", width=392, height=32, radius=8,
                    bg_parent=CARD, fill=BTN_BG, hover_fill=BTN_HOVER, border=CARD_BORDER,
                    font=("Segoe UI", 8, "bold"),
                    command=lambda f=fn: self._run_task(f)
                ),
                i18n_key
            ).pack(padx=16, pady=4)
        tk.Frame(self.win_net, bg=CARD, height=10).pack()

        # ---- TAB 5: STARTUP & TOOLS ----
        self.win_start = self._make_tab_card(280)
        self._card_header(self.win_start, "sec_start")

        self.startup_list = tk.Listbox(
            self.win_start, bg=INPUT_BG, fg=TEXT, bd=0, height=9,
            highlightbackground=CARD_BORDER, highlightthickness=1,
            font=("Consolas", 8), selectbackground="#38bdf8", selectforeground="#000000"
        )
        self.startup_list.pack(fill="x", padx=16, pady=(4, 10))

        st_btns = tk.Frame(self.win_start, bg=CARD)
        st_btns.pack(fill="x", padx=16, pady=(0, 12))
        self._reg_i18n(
            RoundedButton(
                st_btns, text="", width=124, height=32, radius=8,
                bg_parent=CARD, fill=BTN_BG, hover_fill=BTN_HOVER, border=CARD_BORDER,
                font=("Segoe UI", 8, "bold"), command=self._load_startup_list
            ),
            "btn_refresh"
        ).pack(side="left", padx=(0, 6))
        self._reg_i18n(
            RoundedButton(
                st_btns, text="", width=132, height=32, radius=8,
                bg_parent=CARD, fill=BTN_BG, hover_fill=BTN_HOVER, fg=RED, border=CARD_BORDER,
                font=("Segoe UI", 8, "bold"), command=self._remove_selected_startup
            ),
            "btn_remove"
        ).pack(side="left", padx=(0, 6))
        self._reg_i18n(
            RoundedButton(
                st_btns, text="", width=124, height=32, radius=8,
                bg_parent=CARD, fill=BTN_BG, hover_fill=BTN_HOVER, border=CARD_BORDER,
                font=("Segoe UI", 8, "bold"), command=lambda: self._launch_tool("taskmgr")
            ),
            "btn_taskmgr"
        ).pack(side="left")

        self.win_tools = self._make_tab_card(508)
        self._card_header(self.win_tools, "sec_tools")
        t_row = tk.Frame(self.win_tools, bg=CARD)
        t_row.pack(fill="x", padx=16, pady=(4, 14))
        for i18n_key, cmd in (
            ("btn_diskcln", "cleanmgr"),
            ("btn_resmon", "resmon"),
            ("btn_visfx", "SystemPropertiesPerformance.exe"),
        ):
            self._reg_i18n(
                RoundedButton(
                    t_row, text="", width=126, height=34, radius=8,
                    bg_parent=CARD, fill=BTN_BG, hover_fill=BTN_HOVER, border=CARD_BORDER,
                    font=("Segoe UI", 8, "bold"), command=lambda c=cmd: self._launch_tool(c)
                ),
                i18n_key
            ).pack(side="left", padx=(0, 6))

        # ---- TAB 6: LANGUAGES ----
        self.win_lang = self._make_tab_card(294)
        self._card_header(self.win_lang, "sec_lang")

        self.lang_btns = {}
        lang_choices = [
            ("ru", "Русский (Russian)"),
            ("uk", "Українська (Ukrainian)"),
            ("ja", "日本語 (Japanese)"),
            ("zh", "中文 (Chinese)"),
            ("sg", "Singaporean (SG)"),
            ("en", "English (Default)"),
        ]
        for code, title in lang_choices:
            b = RoundedButton(
                self.win_lang, text=title, width=392, height=36, radius=9,
                bg_parent=CARD, fill=BTN_BG, hover_fill=BTN_HOVER, border=CARD_BORDER,
                font=("Segoe UI", 9, "bold"),
                command=lambda c=code: self._select_language(c)
            )
            b.pack(padx=16, pady=4)
            self.lang_btns[code] = b
        tk.Frame(self.win_lang, bg=CARD, height=12).pack()

        # ---- TAB 7: ABOUT & PREFS ----
        self.win_about = self._make_tab_card(224)
        self._card_header(self.win_about, "sec_about")

        self.lbl_about_desc = self._reg_i18n(
            tk.Label(
                self.win_about, text="", bg=CARD, fg=TEXT_DIM,
                font=("Segoe UI", 9), justify="left", anchor="w"
            ),
            "about_desc"
        )
        self.lbl_about_desc.pack(fill="x", padx=16, pady=(2, 12))

        self.btn_open_site = self._reg_i18n(
            RoundedButton(
                self.win_about, text="", width=392, height=38, radius=9,
                bg_parent=CARD, fill="#38bdf8", hover_fill="#0ea5e9",
                command=lambda: webbrowser.open(WEBSITE_URL)
            ),
            "btn_open_site"
        )
        self.btn_open_site.pack(padx=16, pady=(0, 8))

        self._reg_i18n(
            RoundedButton(
                self.win_about, text="", width=392, height=34, radius=8,
                bg_parent=CARD, fill=BTN_BG, hover_fill=BTN_HOVER, border=CARD_BORDER,
                command=lambda: webbrowser.open(GITHUB_URL)
            ),
            "btn_open_gh"
        ).pack(padx=16, pady=(0, 14))

        self.win_prefs = self._make_tab_card(450)
        self._card_header(self.win_prefs, "sec_prefs")
        for i18n_key, var, cb in (
            ("pref_snow", self.pref_snow, self._toggle_snow),
            ("pref_topmost", self.pref_topmost, self._apply_topmost),
            ("pref_autoboost", self.pref_autoboost, None),
        ):
            r = self._row(self.win_prefs, i18n_key, width=30)
            self._switch(r, var, on_change=cb).pack(side="right")
        tk.Frame(self.win_prefs, bg=CARD, height=12).pack()

        self._switch_tab("monitor")

    def _select_language(self, code: str):
        self.lang = code
        self._save_config()
        self._apply_language(code)

    def _apply_language(self, code: str):
        tr = TRANSLATIONS.get(code, TRANSLATIONS["en"])
        for w, key in self._i18n_widgets:
            txt = tr.get(key, key)
            if isinstance(w, RoundedButton):
                w.set_text(txt)
            else:
                w.configure(text=txt)
        self.log_lbl.configure(text=tr["ready_log"], fg=TEXT_DIM)

    def _apply_topmost(self):
        try:
            self.root.attributes("-topmost", bool(self.pref_topmost.get()))
        except Exception:
            pass

    def _toggle_snow(self):
        state = "normal" if self.pref_snow.get() else "hidden"
        for flake in self.snowflakes:
            self.bg_canvas.itemconfigure(flake[0], state=state)

    def _make_tab_card(self, y_pos: int) -> tk.Frame:
        card = tk.Frame(
            self.bg_canvas, bg=CARD,
            highlightbackground="#38bdf8", highlightthickness=1
        )
        win_id = self.bg_canvas.create_window(self.width // 2, y_pos, window=card, width=424)
        card._canvas_win_id = win_id
        self.cards.append(card)
        return card

    def _card_header(self, parent, i18n_key: str, with_status: bool = False):
        top = tk.Frame(parent, bg=CARD)
        top.pack(fill="x", padx=16, pady=(10, 4))
        lbl = self._reg_i18n(
            tk.Label(top, text="", bg=CARD, fg="#38bdf8", font=("Segoe UI", 8, "bold")),
            i18n_key
        )
        lbl.pack(side="left")
        self.sec_titles.append(lbl)
        if with_status:
            self.lbl_status = tk.Label(top, textvariable=self.status_var, bg=CARD, fg=GREEN, font=("Segoe UI", 8, "bold"))
            self.lbl_status.pack(side="right")

    def _row(self, parent, i18n_key: str, width: int = 18, pady: int = 6) -> tk.Frame:
        row = tk.Frame(parent, bg=CARD)
        row.pack(fill="x", padx=16, pady=pady)
        lbl = self._reg_i18n(
            tk.Label(row, text="", bg=CARD, fg=TEXT, font=("Segoe UI", 9), width=width, anchor="w"),
            i18n_key
        )
        lbl.pack(side="left")
        right = tk.Frame(row, bg=CARD)
        right.pack(side="left", fill="x", expand=True)
        return right

    def _switch(self, parent, var: tk.BooleanVar, on_change=None) -> PillSwitch:
        sw = PillSwitch(parent, var, bg_parent=CARD, accent=_hsv_hex(self.hue, 0.70, 0.86), on_change=on_change)
        self.switches.append(sw)
        return sw

    def _switch_tab(self, tab: str):
        self.current_tab = tab
        mapping = {
            "monitor": (self.win_mon, self.win_quick),
            "cleaner": (self.win_clean,),
            "fflags": (self.win_fflags, self.win_fflags_custom),
            "gaming": (self.win_game, self.win_net),
            "startup": (self.win_start, self.win_tools),
            "lang": (self.win_lang,),
            "about": (self.win_about, self.win_prefs),
        }
        all_cards = (
            self.win_mon, self.win_quick, self.win_clean, self.win_fflags,
            self.win_fflags_custom, self.win_game, self.win_net,
            self.win_start, self.win_tools, self.win_lang, self.win_about, self.win_prefs
        )
        visible = set(mapping.get(tab, ()))
        for c in all_cards:
            self.bg_canvas.itemconfigure(c._canvas_win_id, state="normal" if c in visible else "hidden")

    # ---------------- Task Runner ----------------
    def _set_log(self, msg: str, color: str = TEXT_DIM):
        self.root.after(0, lambda: self.log_lbl.configure(text=msg, fg=color))

    def _set_status(self, msg: str, color: str = GREEN):
        self.root.after(0, lambda: (self.lbl_status.configure(fg=color), self.status_var.set(msg)))

    def _run_task(self, fn):
        if self.busy:
            return
        self.busy = True
        self._set_status("WORKING...", YELLOW)
        threading.Thread(target=self._task_wrapper, args=(fn,), daemon=True).start()

    def _task_wrapper(self, fn):
        try:
            fn()
            self._set_status("DONE", GREEN)
        except Exception as e:
            self._set_log(f"Error: {e}", RED)
            self._set_status("ERROR", RED)
        finally:
            self.busy = False

    # ---------------- Cleaner & System Actions ----------------
    @staticmethod
    def _dir_size(path: str) -> int:
        total = 0
        if not os.path.isdir(path):
            return 0
        try:
            for r, _d, files in os.walk(path):
                for f in files:
                    try:
                        total += os.path.getsize(os.path.join(r, f))
                    except Exception:
                        pass
        except Exception:
            pass
        return total

    @staticmethod
    def _clean_dir(path: str) -> tuple[int, int]:
        freed, removed = 0, 0
        if not os.path.isdir(path):
            return 0, 0
        for root_dir, dirs, files in os.walk(path, topdown=False):
            for name in files:
                fp = os.path.join(root_dir, name)
                try:
                    sz = os.path.getsize(fp)
                    os.remove(fp)
                    freed += sz
                    removed += 1
                except Exception:
                    pass
            for name in dirs:
                try:
                    os.rmdir(os.path.join(root_dir, name))
                except Exception:
                    pass
        return freed, removed

    def _get_cleaner_paths(self) -> dict[str, list[str]]:
        local = os.environ.get("LOCALAPPDATA", "")
        roaming = os.environ.get("APPDATA", "")
        sysroot = os.environ.get("SystemRoot", "C:\\Windows")
        return {
            "temp": [tempfile.gettempdir()],
            "roblox": [
                p for p in (
                    os.path.join(local, "Roblox", "logs"),
                    os.path.join(local, "Roblox", "http"),
                    os.path.join(local, "Roblox", "Downloads"),
                    os.path.join(local, "Temp", "Roblox"),
                    os.path.join(local, "Voidstrap", "Logs"),
                    os.path.join(local, "Bloxstrap", "Logs"),
                ) if os.path.isdir(p)
            ],
            "browser": [
                p for p in (
                    os.path.join(local, "Google", "Chrome", "User Data", "Default", "Cache"),
                    os.path.join(local, "Google", "Chrome", "User Data", "Default", "Code Cache"),
                    os.path.join(local, "Microsoft", "Edge", "User Data", "Default", "Cache"),
                    os.path.join(local, "Microsoft", "Edge", "User Data", "Default", "Code Cache"),
                    os.path.join(local, "BraveSoftware", "Brave-Browser", "User Data", "Default", "Cache"),
                    os.path.join(roaming, "Opera Software", "Opera Stable", "Cache"),
                ) if os.path.isdir(p)
            ],
            "shaders": [
                p for p in (
                    os.path.join(local, "D3DSCache"),
                    os.path.join(local, "NVIDIA", "DXCache"),
                    os.path.join(local, "NVIDIA", "GLCache"),
                    os.path.join(local, "AMD", "DxCache"),
                ) if os.path.isdir(p)
            ],
            "prefetch": [os.path.join(sysroot, "Prefetch")],
        }

    def _task_scan_junk(self):
        self._set_log("Scanning junk folders...")
        paths = self._get_cleaner_paths()
        grand = 0
        for key, plist in paths.items():
            sz = sum(self._dir_size(p) for p in plist)
            grand += sz
            mb_txt = f"{sz / (1024 ** 2):.1f} MB"
            self.root.after(0, lambda k=key, t=mb_txt: self.cln_sizes[k].set(t))
        self._set_log(f"Total cleanable junk: {grand / (1024 ** 2):.1f} MB", TEXT)

    def _task_clean_selected(self):
        self._set_log("Cleaning selected targets...")
        paths = self._get_cleaner_paths()
        toggles = {
            "temp": self.cln_temp.get(),
            "roblox": self.cln_roblox.get(),
            "browser": self.cln_browser.get(),
            "shaders": self.cln_shaders.get(),
            "prefetch": self.cln_prefetch.get(),
        }
        freed, cnt = 0, 0
        for key, active in toggles.items():
            if active:
                for p in paths[key]:
                    f, c = self._clean_dir(p)
                    freed += f
                    cnt += c
        if self.cln_bin.get() and IS_WIN:
            try:
                _shell32.SHEmptyRecycleBinW(None, None, 0x00000007)
            except Exception:
                pass
        self._task_scan_junk()
        self._set_log(f"Cleaned {cnt} files ({freed / (1024 ** 2):.1f} MB freed).", GREEN)

    def _task_clean_quick(self):
        self._set_log("Cleaning Temp, Shaders & Roblox logs...")
        paths = self._get_cleaner_paths()
        freed, cnt = 0, 0
        for key in ("temp", "roblox", "shaders"):
            for p in paths[key]:
                f, c = self._clean_dir(p)
                freed += f
                cnt += c
        self._set_log(f"Freed {freed / (1024 ** 2):.1f} MB ({cnt} files).", GREEN)

    def _task_trim_ram(self):
        if not IS_WIN:
            self._set_log("RAM trim is Windows-only.", RED)
            return
        self._set_log("Trimming idle process memory...")
        _, used_before, _ = _get_ram_info()
        self_pid = os.getpid()
        pids = (wintypes.DWORD * 2048)()
        cb_needed = wintypes.DWORD()
        trimmed = 0
        if _psapi.EnumProcesses(ctypes.byref(pids), ctypes.sizeof(pids), ctypes.byref(cb_needed)):
            count = cb_needed.value // ctypes.sizeof(wintypes.DWORD)
            for i in range(count):
                pid = pids[i]
                if pid <= 4 or pid == self_pid:
                    continue
                h = _kernel32.OpenProcess(0x0100 | 0x0400, False, pid)
                if h:
                    try:
                        if _psapi.EmptyWorkingSet(h):
                            trimmed += 1
                    finally:
                        _kernel32.CloseHandle(h)
        _, used_after, _ = _get_ram_info()
        freed_mb = max(0.0, (used_before - used_after) * 1024.0)
        self._set_log(f"Trimmed {trimmed} processes ({freed_mb:.1f} MB RAM freed).", GREEN)

    def _run_cmd(self, args: list[str]):
        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        enc = "oem" if IS_WIN else "utf-8"
        return subprocess.run(
            args, creationflags=flags, capture_output=True,
            text=True, encoding=enc, errors="ignore", check=False
        )

    def _task_flush_dns(self):
        if not IS_WIN:
            return
        res = self._run_cmd(["ipconfig", "/flushdns"])
        if res.returncode == 0:
            self._set_log("DNS cache flushed.", GREEN)
        else:
            self._set_log("DNS flush failed (try Run as Admin).", RED)

    def _task_clear_arp(self):
        if not IS_WIN:
            return
        res = self._run_cmd(["arp", "-d", "*"])
        if res.returncode == 0:
            self._set_log("ARP cache cleared.", GREEN)
        else:
            self._set_log("ARP clear needs Admin! Click 'Restart as Admin'.", RED)

    def _task_renew_ip(self):
        if not IS_WIN:
            return
        self._set_log("Renewing IP address...")
        res = self._run_cmd(["ipconfig", "/renew"])
        if res.returncode == 0:
            self._set_log("IP address renewed.", GREEN)
        else:
            self._set_log("IP renew failed or no active DHCP adapter.", YELLOW)

    def _set_power_plan(self, mode: str):
        if not IS_WIN:
            return
        guids = {
            "high": "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c",
            "balanced": "381b4222-f694-41f0-9685-ff5bb260df2e",
            "ultimate": "e9a42b02-d5df-448d-aa00-03f14749eb61",
        }
        if mode in ("ultimate", "high"):
            self._run_cmd(["powercfg", "-duplicatescheme", guids[mode]])
        res = self._run_cmd(["powercfg", "/setactive", guids[mode]])
        if res.returncode == 0:
            self._set_log(f"Power plan switched to {mode.title()}.", GREEN)
        else:
            self._set_log(f"Power plan '{mode}' unavailable (try Admin or Modern Standby).", YELLOW)

    def _set_game_mode(self, enable: bool):
        if not IS_WIN:
            return
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\GameBar") as k:
            winreg.SetValueEx(k, "AutoGameModeEnabled", 0, winreg.REG_DWORD, 1 if enable else 0)
        self._set_log(f"Windows Game Mode {'enabled' if enable else 'disabled'}.", GREEN)

    def _set_game_dvr(self, enable: bool):
        if not IS_WIN:
            return
        val = 1 if enable else 0
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\GameDVR") as k:
            winreg.SetValueEx(k, "AppCaptureEnabled", 0, winreg.REG_DWORD, val)
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"System\GameConfigStore") as k:
            winreg.SetValueEx(k, "GameDVR_Enabled", 0, winreg.REG_DWORD, val)
        self._set_log(f"Xbox Game Bar / DVR {'restored' if enable else 'disabled for FPS'}.", GREEN)

    def _task_disable_mouse_accel(self):
        if not IS_WIN:
            return
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Mouse") as k:
            winreg.SetValueEx(k, "MouseSpeed", 0, winreg.REG_SZ, "0")
            winreg.SetValueEx(k, "MouseThreshold1", 0, winreg.REG_SZ, "0")
            winreg.SetValueEx(k, "MouseThreshold2", 0, winreg.REG_SZ, "0")
        mouse_params = (ctypes.c_int * 3)(0, 0, 0)
        _user32.SystemParametersInfoW(0x0004, 0, mouse_params, 3)
        self._set_log("Mouse acceleration disabled instantly (1:1 Raw Aim).", GREEN)

    def _task_optimize_all(self):
        self._task_clean_quick()
        self._task_flush_dns()
        self._set_power_plan("high")
        self._task_trim_ram()
        self._set_log("Full optimization complete!", GREEN)

    # ---------------- Roblox FFlags ----------------
    @staticmethod
    def _as_bool(val, default=False) -> bool:
        if isinstance(val, bool):
            return val
        if isinstance(val, str):
            return val.strip().lower() in ("true", "1", "yes")
        if isinstance(val, (int, float)):
            return val != 0
        return default

    @staticmethod
    def _as_int(val, default=None):
        try:
            return int(val)
        except Exception:
            return default

    def _find_fflags_paths(self) -> list[str]:
        local = os.environ.get("LOCALAPPDATA", "")
        targets = []
        for strap in ("Voidstrap", "Bloxstrap"):
            strap_dir = os.path.join(local, strap)
            if os.path.isdir(strap_dir):
                targets.append(os.path.join(strap_dir, "Modifications", "ClientSettings", "ClientAppSettings.json"))
                for exe in glob.glob(os.path.join(strap_dir, "Versions", "version-*", "RobloxPlayerBeta.exe")):
                    targets.append(os.path.join(os.path.dirname(exe), "ClientSettings", "ClientAppSettings.json"))
        for root_dir in (
            os.path.join(local, "Roblox", "Versions"),
            os.path.join(os.environ.get("ProgramFiles(x86)", ""), "Roblox", "Versions"),
            os.path.join(os.environ.get("ProgramFiles", ""), "Roblox", "Versions"),
        ):
            if root_dir and os.path.isdir(root_dir):
                for exe in glob.glob(os.path.join(root_dir, "version-*", "RobloxPlayerBeta.exe")):
                    targets.append(os.path.join(os.path.dirname(exe), "ClientSettings", "ClientAppSettings.json"))
        return list(dict.fromkeys(targets))

    def _detect_fflags_target(self):
        self._ff_targets = self._find_fflags_paths()
        if not self._ff_targets:
            self.ff_path_var.set("Target: Roblox folder not found")
            return
        first = self._ff_targets[0]
        short = first.replace(os.environ.get("LOCALAPPDATA", ""), "%LOCALAPPDATA%")
        self.ff_path_var.set(f"Target: {short[:48]}")
        for p in self._ff_targets:
            if os.path.isfile(p):
                try:
                    with open(p, "r", encoding="utf-8") as f:
                        data = json.load(f)
                    if "DFIntTaskSchedulerTargetFps" in data:
                        self.ff_fps_var.set(str(data["DFIntTaskSchedulerTargetFps"]))
                    self.ff_postfx.set(
                        self._as_bool(data.get("FFlagDisablePostFx", False))
                        or self._as_int(data.get("FIntDebugForceMSAASamples")) == 0
                    )
                    self.ff_shadows.set(
                        self._as_int(data.get("FIntRenderShadowIntensity")) == 0
                        or self._as_bool(data.get("DFFlagDebugPauseVoxelizer", False))
                    )
                    self.ff_gray.set(self._as_bool(data.get("FFlagDebugSkyGray", False)))
                    self.ff_lowtex.set(self._as_int(data.get("DFIntTextureQualityOverride")) == 0)
                    self.ff_nograss.set(self._as_int(data.get("FIntFRMMinGrassDistance")) == 0)
                    self.ff_lowfrm.set(self._as_int(data.get("DFIntDebugFRMQualityLevelOverride")) == 1)
                    self.ff_lowlight.set(
                        self._as_bool(data.get("FFlagDebugGraphicsPreferD3D11", False))
                        or ("FFlagDebugForceFutureIsBrightPhase3" in data and not self._as_bool(data.get("FFlagDebugForceFutureIsBrightPhase3")))
                    )

                    preset_keys = {
                        "DFIntTaskSchedulerTargetFps", "FFlagDisablePostFx",
                        "FIntDebugForceMSAASamples", "FIntRenderShadowIntensity",
                        "DFFlagDebugPauseVoxelizer", "FFlagDebugSkyGray",
                        "DFIntTextureQualityOverride", "DFFlagTextureQualityOverrideEnabled",
                        "FIntFRMMinGrassDistance", "FIntFRMMaxGrassDistance",
                        "FIntGrassMovementReducedMotionFactor",
                        "DFIntDebugFRMQualityLevelOverride", "DFFlagDisableDPIScale",
                        "FFlagDebugGraphicsPreferD3D11",
                        "FFlagDebugForceFutureIsBrightPhase3", "FFlagDebugForceFutureIsBrightPhase2",
                    }
                    custom = {k: v for k, v in data.items() if k not in preset_keys}
                    if custom or not self._saved_ff_custom:
                        self.ff_custom_text.delete("1.0", tk.END)
                        self.ff_custom_text.insert("1.0", json.dumps(custom, indent=2))
                    break
                except Exception:
                    pass

    def _task_apply_fflags(self):
        targets = self._find_fflags_paths()
        if not targets:
            self._set_log("Roblox / Voidstrap / Bloxstrap folder not found.", RED)
            return

        raw_custom = self.ff_custom_text.get("1.0", tk.END).strip()
        flags = {}
        if raw_custom:
            try:
                parsed = json.loads(raw_custom)
                if not isinstance(parsed, dict):
                    raise ValueError("JSON must be an object {...}")
                flags.update(parsed)
            except Exception as e:
                self._set_log(f"Invalid Custom JSON: {e}", RED)
                return

        fps_raw = self.ff_fps_var.get().strip()
        if fps_raw.isdigit() and int(fps_raw) > 0:
            flags["DFIntTaskSchedulerTargetFps"] = int(fps_raw)
        if self.ff_postfx.get():
            flags["FFlagDisablePostFx"] = True
            flags["FIntDebugForceMSAASamples"] = 0
        if self.ff_shadows.get():
            flags["DFFlagDebugPauseVoxelizer"] = True
            flags["FIntRenderShadowIntensity"] = 0
        if self.ff_gray.get():
            flags["FFlagDebugSkyGray"] = True
        if self.ff_lowtex.get():
            flags["DFIntTextureQualityOverride"] = 0
            flags["DFFlagTextureQualityOverrideEnabled"] = True
        if self.ff_nograss.get():
            flags["FIntFRMMinGrassDistance"] = 0
            flags["FIntFRMMaxGrassDistance"] = 0
            flags["FIntGrassMovementReducedMotionFactor"] = 0
        if self.ff_lowfrm.get():
            flags["DFIntDebugFRMQualityLevelOverride"] = 1
            flags["DFFlagDisableDPIScale"] = True
        if self.ff_lowlight.get():
            flags["FFlagDebugGraphicsPreferD3D11"] = True
            flags["FFlagDebugForceFutureIsBrightPhase3"] = False
            flags["FFlagDebugForceFutureIsBrightPhase2"] = False

        for path in targets:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                json.dump(flags, f, indent=2)
        self._set_log(f"Applied {len(flags)} FFlags to {len(targets)} Roblox path(s).", GREEN)

    def _task_reset_fflags(self):
        targets = self._find_fflags_paths()
        removed = 0
        for path in targets:
            if os.path.isfile(path):
                try:
                    os.remove(path)
                    removed += 1
                except Exception:
                    pass
        self.root.after(0, lambda: (
            self.ff_fps_var.set(""),
            self.ff_postfx.set(False),
            self.ff_shadows.set(False),
            self.ff_gray.set(False),
            self.ff_lowtex.set(False),
            self.ff_nograss.set(False),
            self.ff_lowfrm.set(False),
            self.ff_lowlight.set(False),
            self.ff_custom_text.delete("1.0", tk.END),
            self.ff_custom_text.insert("1.0", "{\n}"),
        ))
        self._set_log(f"Reset FFlags (removed {removed} file(s)).", GREEN)

    def _task_launch_roblox(self):
        self._task_apply_fflags()
        if not IS_WIN:
            return
        local = os.environ.get("LOCALAPPDATA", "")
        candidates = [
            os.path.join(local, "Voidstrap", "Voidstrap.exe"),
            os.path.join(local, "Bloxstrap", "Bloxstrap.exe"),
        ]
        exes = (
            glob.glob(os.path.join(local, "Roblox", "Versions", "version-*", "RobloxPlayerLauncher.exe"))
            + glob.glob(os.path.join(local, "Roblox", "Versions", "version-*", "RobloxPlayerBeta.exe"))
        )
        exes.sort(key=os.path.getmtime, reverse=True)
        candidates.extend(exes)

        launched = False
        for exe in candidates:
            if os.path.isfile(exe):
                subprocess.Popen([exe], cwd=os.path.dirname(exe))
                launched = True
                break
        if not launched:
            os.startfile("roblox://")
        self._set_log("FFlags applied & Roblox launched!", GREEN)

    def _restart_as_admin(self):
        if not IS_WIN:
            return
        if _is_admin():
            self._set_log("Already running with Administrator rights.", GREEN)
            return
        try:
            params = "" if getattr(sys, "frozen", False) else subprocess.list2cmdline([os.path.abspath(__file__)])
            ret = _shell32.ShellExecuteW(None, "runas", sys.executable, params, BASE_DIR, 1)
            if ret > 32:
                self._on_close()
            else:
                self._set_log("Admin elevation cancelled.", RED)
        except Exception as e:
            self._set_log(f"Admin error: {e}", RED)

    # ---------------- Startup & Tools ----------------
    def _load_startup_list(self):
        self.startup_list.delete(0, tk.END)
        self._startup_keys = []
        if not IS_WIN:
            self.startup_list.insert(tk.END, "Startup list is Windows-only.")
            return
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_READ) as k:
                idx = 0
                while True:
                    try:
                        name, val, _ = winreg.EnumValue(k, idx)
                        self._startup_keys.append(name)
                        self.startup_list.insert(tk.END, f"{name} -> {val[:45]}")
                        idx += 1
                    except OSError:
                        break
        except Exception:
            pass
        if not self._startup_keys:
            self.startup_list.insert(tk.END, "(No user startup entries found)")

    def _remove_selected_startup(self):
        if not IS_WIN:
            return
        sel = self.startup_list.curselection()
        if not sel or sel[0] >= len(self._startup_keys):
            return
        name = self._startup_keys[sel[0]]
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE) as k:
                winreg.DeleteValue(k, name)
            self._set_log(f"Removed '{name}' from user startup.", GREEN)
            self._load_startup_list()
        except Exception as e:
            self._set_log(f"Failed: {e}", RED)

    def _launch_tool(self, cmd: str):
        if not IS_WIN:
            return
        try:
            subprocess.Popen([cmd], shell=True)
        except Exception as e:
            self._set_log(f"Launch error: {e}", RED)

    # ---------------- Monitor & Snow Animation ----------------
    def _refresh_fast_stats(self):
        if not self.running:
            return
        idle, tot = _get_cpu_times()
        dt_tot = tot - self._prev_total
        dt_idl = idle - self._prev_idle
        cpu_pct = 0.0
        if dt_tot > 0:
            cpu_pct = max(0.0, min(100.0, 100.0 * (1.0 - dt_idl / dt_tot)))
        self._prev_idle, self._prev_total = idle, tot

        procs = _get_process_count()
        up = _get_uptime_str()
        self.cpu_var.set(f"CPU:   {cpu_pct:4.1f}%   |   Procs: {procs}   |   Up: {up}")

        pct, used_gb, total_gb = _get_ram_info()
        self.ram_var.set(f"RAM:   {pct}%   ({used_gb:.2f} / {total_gb:.1f} GB)")
        self.root.after(1000, self._refresh_fast_stats)

    def _refresh_slow_stats(self):
        if not self.running:
            return
        free_gb, tot_disk = _get_disk_free_gb()

        def bg_scan():
            ping_txt = "--"
            if IS_WIN:
                try:
                    res = self._run_cmd(["ping", "-n", "1", "-w", "900", "1.1.1.1"])
                    m = re.search(r"(?:time|время|час)\s*[=<]\s*([^\s]+)", res.stdout, re.IGNORECASE)
                    if m:
                        ping_txt = m.group(1)
                except Exception:
                    pass

            paths = self._get_cleaner_paths()
            total = 0
            for key, plist in paths.items():
                sz = sum(self._dir_size(p) for p in plist)
                total += sz
                mb_txt = f"{sz / (1024 ** 2):.1f} MB"
                if self.running:
                    self.root.after(0, lambda k=key, t=mb_txt: self.cln_sizes[k].set(t))

            if self.running:
                self.root.after(0, lambda: (
                    self.disk_var.set(f"Disk:  {free_gb:.1f} / {tot_disk:.0f} GB   |   Ping: {ping_txt}"),
                    self.temp_var.set(f"Junk:  {total / (1024 ** 2):.1f} MB cleanable"),
                ))

        threading.Thread(target=bg_scan, daemon=True).start()
        self.root.after(6000, self._refresh_slow_stats)

    def _init_snow(self):
        layers = [
            ("#475569", 1.0, 1.5, 0.4, 0.8),
            ("#94a3b8", 1.5, 2.2, 0.8, 1.3),
            ("#e0f2fe", 2.0, 3.0, 1.2, 1.9),
        ]
        for _ in range(52):
            color, rmin, rmax, vmin, vmax = random.choice(layers)
            x = random.uniform(0, self.width)
            y = random.uniform(0, self.height)
            r = random.uniform(rmin, rmax)
            vy = random.uniform(vmin, vmax)
            phase = random.uniform(0, math.tau)
            item = self.bg_canvas.create_oval(x - r, y - r, x + r, y + r, fill=color, outline="")
            self.snowflakes.append([item, x, y, r, vy, phase])
        self._toggle_snow()

    def _animate(self):
        if not self.running:
            return
        if self.pref_snow.get():
            for flake in self.snowflakes:
                item, x, y, r, vy, phase = flake
                y += vy
                phase += 0.035
                x += math.sin(phase) * 0.4
                if y > self.height + 5:
                    y = -5
                    x = random.uniform(0, self.width)
                flake[1], flake[2], flake[5] = x, y, phase
                self.bg_canvas.coords(item, x - r, y - r, x + r, y + r)

        self.frame_tick += 1
        if self.frame_tick % 2 == 0:
            self.hue = (self.hue + 0.004) % 1.0
            border_col = _hsv_hex(self.hue, 0.68, 0.92)
            accent_col = _hsv_hex(self.hue, 0.70, 0.84)
            accent_hover = _hsv_hex(self.hue, 0.70, 0.96)
            title_col = _hsv_hex((self.hue + 0.06) % 1.0, 0.50, 1.0)

            self.bg_canvas.itemconfig(self.outer_border, outline=border_col)
            self.lbl_title.configure(fg=title_col)
            self.tab_bar.configure(highlightbackground=border_col)

            for card in self.cards:
                card.configure(highlightbackground=border_col)
            for lbl in self.sec_titles:
                lbl.configure(fg=title_col)

            self.btn_boost_all.set_style(fill=accent_col, hover_fill=accent_hover, fg=TEXT, border=accent_col)
            self.btn_clean_now.set_style(fill=accent_col, hover_fill=accent_hover, fg=TEXT, border=accent_col)
            self.btn_ff_apply.set_style(fill=accent_col, hover_fill=accent_hover, fg=TEXT, border=accent_col)
            self.btn_open_site.set_style(fill=accent_col, hover_fill=accent_hover, fg=TEXT, border=accent_col)

            for tname, tbtn in self.tab_btns.items():
                tbtn.set_style(
                    fill=accent_col if self.current_tab == tname else CARD,
                    hover_fill=accent_hover if self.current_tab == tname else BTN_HOVER,
                    fg=TEXT if self.current_tab == tname else TEXT_DIM,
                    border=accent_col if self.current_tab == tname else CARD,
                )

            for lcode, lbtn in self.lang_btns.items():
                lbtn.set_style(
                    fill=accent_col if self.lang == lcode else BTN_BG,
                    hover_fill=accent_hover if self.lang == lcode else BTN_HOVER,
                    fg=TEXT if self.lang == lcode else TEXT_DIM,
                    border=accent_col if self.lang == lcode else CARD_BORDER,
                )

            for sw in self.switches:
                sw.set_accent(accent_col)

        self.root.after(33, self._animate)

    def _on_close(self):
        self.running = False
        self._save_config()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    OptimizerApp(root)
    root.mainloop()