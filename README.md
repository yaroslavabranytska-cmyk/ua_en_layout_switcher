# ua_en_layout_switcher
Lightweight macOS keyboard layout fixer for Ukrainian-English bilingual typing. Automatically converts mistyped strings (e.g., "ghbdtn" to "привіт") using deterministic character mapping and n-gram heuristics.

# UA ↔ EN Smart Layout Switcher (macOS Utility)

A lightweight, privacy-first background utility for macOS that detects and automatically corrects text typed in the wrong keyboard layout between **Ukrainian** and **English** (e.g., converting `ghbdtn` → `привіт` or `руддщ` → `hello`).

---

### 1. Problem & Motivation
Bilingual professionals and students constantly switch between Ukrainian and English. Typing full words or sentences before noticing the active input source disrupts workflow and cognitive focus. Existing tools are often bloated, closed-source, or bundled with unwanted language packs. 

This project implements a clean, deterministic **UA ↔ EN layout correction engine** built specifically for the macOS keymap (`ґ`, `є`, `і`, `ї` included).

---

### 2. How It Works (Architecture)
* **`keymap.py` (Deterministic Mapping & Heuristics):** Maps exact physical key positions between standard US QWERTY and macOS Ukrainian layouts. Uses a lightweight n-gram filter (`UA_ON_EN_PATTERNS` / `EN_ON_UA_PATTERNS`) to prevent false positives on valid English or Ukrainian words.
* **`switcher.py` (Event Listener & Buffer):** Monitors keystroke events locally in real time without storing logs or sending data externally. When a word boundary (`Space`) is triggered on a mismatched pattern, it dispatches backspaces and injects the converted string.

---

### 3. Quick Start (macOS)

1. **Install dependency:**
   ```bash
   pip3 install pynput
