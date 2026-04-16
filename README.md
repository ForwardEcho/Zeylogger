# 🔐 Python Keylogger — Telegram Exfiltration Tool

> ⚠️ **Disclaimer:** This tool is built strictly for **educational purposes** and **authorized penetration testing** only.  
> Unauthorized use against systems you do not own or have explicit permission to test is **illegal and unethical**.  
> Use responsibly. Hack ethically.

---

## 📌 Overview

A lightweight Python-based keylogger that captures keystrokes and exfiltrates them in real-time via **Telegram Bot API**. Built for controlled lab environments, security research, and understanding post-exploitation data collection techniques.

---

## ✨ Features

- ⌨️ Real-time keystroke capture using `pynput`
- 📨 Instant exfiltration via **Telegram Bot**
- 📁 Local logging to file (`logs/keylog.txt`)
- 🔒 Credentials managed securely via `.env` (never hardcoded)
- 🛑 Graceful exit on `ESC` key

---

## 📂 Project Structure

```
Keylogger/
├── lib/
│   └── telegram.py       # Telegram sender module
├── logs/
│   └── keylog.txt        # Local keystroke log (auto-generated)
├── .env                  # Configuration (API token & Chat ID)
├── .gitignore            # Excludes .env & logs from git
├── main.py               # Entry point
└── README.md
```

---

## ⚙️ Configuration

All sensitive credentials are stored in `.env` — **never hardcode them in your script**.

Create a `.env` file in the root directory:

```env
TELEGRAM_API=your_bot_token_here
CHAT_ID=your_chat_id_here
```

| Variable | Description |
|---|---|
| `TELEGRAM_API` | Your Telegram Bot token (from [@BotFather](https://t.me/BotFather)) |
| `CHAT_ID` | Your Telegram Chat ID where keystrokes will be sent |

> 💡 **How to get your `CHAT_ID`:** Message [@userinfobot](https://t.me/userinfobot) on Telegram — it will reply with your Chat ID instantly.

---

## 🚀 Setup & Running

### 1. Clone the repo
```bash
git clone https://github.com/ForwardEcho/Zeylogger.git
cd Zeylogger
```

### 2. Install dependencies
```bash
pip install pynput python-dotenv requests
```

### 3. Configure `.env`
```bash
cp .env.example .env
# Edit .env with your TELEGRAM_API and CHAT_ID
```

### 4. Run
```bash
python main.py
```

> Press `ESC` to stop the keylogger.

---

## 🛡️ How It Works

```
Keystroke → pynput listener → buffer accumulation
    → on SPACE/ENTER → log to file + send via Telegram
    → on BACKSPACE   → remove last char from buffer
    → on ESC         → terminate listener
```

---

## 📋 Requirements

| Package | Purpose |
|---|---|
| `pynput` | Keyboard event listener |
| `python-dotenv` | Load config from `.env` |
| `requests` | HTTP calls to Telegram API |

---

## 🔒 Security Notes

- `.env` is listed in `.gitignore` — **never push it to GitHub**
- Logs in `/logs` are also excluded from version control
- Always run in an **isolated VM or lab environment**
- Only use against machines you **own or have written permission** to test

---

## 📜 License

For educational use only. No warranty provided.  
**The author is not responsible for any misuse of this tool.**
