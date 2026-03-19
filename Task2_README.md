
# Task 2: Basic Keylogger Simulation

[cite_start]**Organization:** Arch Technologies [cite: 1]  
**Author:** Saqib Raheem Khan  
**Date:** March 2026

---

## ⚠️ Educational Disclaimer
**This project was created strictly for educational purposes and cybersecurity research.** The code provided demonstrates how keystroke logging works to better understand endpoint vulnerabilities and defense mechanisms. Do not use this tool on any system or network where you do not have explicit, documented permission. 

## 🎯 Project Objective
[cite_start]The goal of this task is to simulate a basic keylogger in a controlled and safe environment to understand how keystroke logging works[cite: 7]. [cite_start]The script is designed to capture user keystrokes locally, log them into a file, and serve as a foundation for analyzing the potential risks associated with such attacks[cite: 8].

## 🛠️ Setup and Installation

### Prerequisites
* Python 3.x
* `pynput` library

### Installation
1. Clone this repository to your local machine:
   ```bash
   git clone <your-repository-url>
   cd <repository-folder>
   
<div align="center">

# 🔐 Task 2: Keystroke Logging
### Technical Study, Risk Analysis & Defense Guide

**ARCH Technologies — Cyber Security Internship | Month 1**

[![Author](https://img.shields.io/badge/Author-Saqib%20Raheem%20Khan-purple?style=for-the-badge)](https://github.com)
[![Type](https://img.shields.io/badge/Type-Security%20Research-red?style=for-the-badge)](.)
[![Status](https://img.shields.io/badge/Status-Complete-green?style=for-the-badge)](.)
[![Educational](https://img.shields.io/badge/Purpose-Educational%20Only-blue?style=for-the-badge)](.)

> A comprehensive technical study of keystroke logging — how it works internally,  
> what risks it poses, and how to detect and defend against it.

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [What Is a Keylogger?](#-what-is-a-keylogger)
- [Types of Keyloggers](#-types-of-keyloggers)
- [How It Works — Internal Mechanics](#-how-it-works--internal-mechanics)
- [Line-by-Line Code Explanation](#-line-by-line-code-explanation)
- [Risk Analysis](#-risk-analysis)
- [Detection Guide](#-detection-guide)
- [Defense & Prevention](#-defense--prevention)
- [Legal Framework](#-legal-framework)
- [Full Documentation](#-full-documentation)
- [Legal & Ethical Notice](#️-legal--ethical-notice)
- [Author](#-author)

---

## 📌 Overview

This repository documents **Task 2** of the ARCH Technologies Cyber Security Month 1 program. Rather than building a working malicious tool, this submission takes the approach of a **security researcher** — understanding the attack deeply enough to defend against it effectively.

The deliverables include:
- This README with full technical explanation
- A detailed Word document (`Task2_Keylogger_Study_SaqibRaheemKhan.docx`) with line-by-line code analysis, risk tables, detection methods, and a legal framework

---

## 🔍 What Is a Keylogger?

A **keylogger** is a surveillance mechanism that records every keystroke made on a keyboard. It sits at the intersection of OS internals and cybersecurity, and understanding it is fundamental for any security professional.

**Data a keylogger can capture:**

| Data Type | Examples |
|---|---|
| Login Credentials | Email passwords, banking PINs, SSH keys |
| Private Communications | Chat messages, emails, search queries |
| Financial Data | Credit card numbers, CVV, account numbers |
| Personal Information | National ID, addresses, phone numbers |
| Corporate Secrets | Source code, internal documents, API keys |
| Authentication Tokens | 2FA codes (if typed), recovery codes |

> ⚠️ **HTTPS does NOT protect against keyloggers.** Encryption protects data in transit — a keylogger captures data *before* it is encrypted, at the moment of typing.

---

## 🗂️ Types of Keyloggers

### Software-Based

**1. API-Level Keyloggers**  
Use OS APIs (e.g., `SetWindowsHookEx` on Windows with `WH_KEYBOARD_LL` hook) to intercept keyboard events system-wide. A callback fires for every keypress anywhere on the system.

**2. Form Grabbing**  
Hook into browser or application form submission events and capture completed fields (username + password) before encryption.

**3. Kernel-Level / Rootkit**  
Operate as kernel modules or device drivers. Intercept keystrokes at the lowest OS layer — invisible to most antivirus tools, survive reboots.

**4. Acoustic Keyloggers**  
Each key produces a unique sound. Machine learning applied to audio recordings can reconstruct typed content with high accuracy — *zero software installed*.

**5. Electromagnetic**  
Keyboards emit weak EM signals. Specialized radio equipment captures these from meters away and decodes keystrokes (van Eck phreaking).

### Hardware-Based

| Type | Description |
|---|---|
| PS/2 / USB Inline Device | Plugs between keyboard and computer; stores keystrokes internally |
| Wireless Keyboard Sniffer | Captures and decodes radio transmissions from wireless keyboards |
| Acoustic Device | Microphone placed near keyboard; records keystroke sounds |
| Firmware Keylogger | Malicious BIOS/UEFI firmware; logs before OS boots |

---

## ⚙️ How It Works — Internal Mechanics

### The Keystroke Journey

```
Physical Key Press
       │
       ▼
USB / PS2 Controller  ──────────────── [Hardware keylogger intercepts here]
       │
       ▼
Kernel / Device Driver  ─────────────  [Kernel-level keylogger intercepts here]
       │
       ▼
OS Message Queue (WM_KEYDOWN)  ──────  [API-level keylogger intercepts here]
       │
       ▼
Application renders character on screen
```

A software keylogger inserts itself into this chain and receives a copy of every key event — transparently, without the user knowing.

---

## 📝 Line-by-Line Code Explanation

Below is conceptual pseudocode demonstrating the API hooking mechanism. This is for educational understanding — not a runnable malicious tool.

```python
# ─────────────────────────────────────────────────────────────
# CONCEPTUAL PSEUDOCODE — EDUCATIONAL STUDY ONLY
# ─────────────────────────────────────────────────────────────

from pynput import keyboard          # Line 1
import datetime                       # Line 2

LOG_FILE = 'keystrokes.log'          # Line 3

def on_press(key):                   # Line 4
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')  # Line 5
    try:                             # Line 6
        char = key.char             # Line 7
    except AttributeError:          # Line 8
        char = f'[{key.name}]'      # Line 9
    with open(LOG_FILE, 'a') as f:  # Line 10
        f.write(f'{timestamp}  {char}\n')  # Line 11

def on_release(key):                 # Line 12
    if key == keyboard.Key.esc:      # Line 13
        return False                 # Line 14

with keyboard.Listener(              # Line 15
    on_press=on_press,               # Line 16
    on_release=on_release            # Line 17
) as listener:                       # Line 18
    listener.join()                  # Line 19
```

### Explanation of Every Line

| Line | Code | Explanation |
|---|---|---|
| 1 | `from pynput import keyboard` | Imports the keyboard module from pynput. This library interfaces with the OS keyboard event system — using Xlib/evdev on Linux and Win32 `SetWindowsHookEx` on Windows. It installs a system-wide listener. |
| 2 | `import datetime` | Imports Python's built-in datetime module to timestamp every keystroke with the exact date and time it was pressed. |
| 3 | `LOG_FILE = 'keystrokes.log'` | Defines the log file path. In malicious deployment this is typically hidden in a system directory; here it is explicit for clarity. |
| 4 | `def on_press(key):` | Defines a callback function. The OS calls this function automatically every time any key is pressed. The parameter `key` is a pynput Key object. |
| 5 | `timestamp = datetime.datetime.now()...` | Records the exact moment of the keypress as a formatted string (e.g., `2024-03-19 14:23:05`). |
| 6–7 | `try: char = key.char` | Attempts to get the printable character. For regular keys (letters, numbers, symbols), `key.char` returns the actual character like `'a'`, `'1'`, or `'@'`. |
| 8–9 | `except AttributeError: char = f'[{key.name}]'` | Special keys (Shift, Ctrl, Enter, Tab, Backspace) have no `.char` attribute. The `AttributeError` is caught and the key's name is logged in brackets instead: `[shift]`, `[enter]`. |
| 10 | `with open(LOG_FILE, 'a') as f:` | Opens the log file in **append mode** (`'a'`). Each new keystroke is added to the end without overwriting previous entries. The `with` statement ensures the file is closed properly. |
| 11 | `f.write(f'{timestamp}  {char}\n')` | Writes the formatted entry (timestamp + key) to the file. Over time this builds a complete keystroke history. |
| 12 | `def on_release(key):` | A second callback that fires when a key is **released** — used here as a stop mechanism. |
| 13–14 | `if key == keyboard.Key.esc: return False` | Checks if the Escape key was released. Returning `False` stops the listener — essential for controlled testing environments. |
| 15–18 | `with keyboard.Listener(...) as listener:` | Creates the Listener object and registers both callbacks. The Listener installs itself as a system-wide keyboard hook through the OS API. |
| 19 | `listener.join()` | Blocks the main thread, keeping the program alive until the Listener stops (i.e., until `on_release` returns `False`). Without this the program exits immediately. |

---

## 📊 Risk Analysis

### Attack Vectors

| Attack Vector | Description | Risk Level |
|---|---|---|
| Phishing Email | Malicious attachment triggers download and silent installation | 🔴 CRITICAL |
| Trojanized Software | Keylogger bundled inside seemingly legitimate application | 🔴 HIGH |
| Drive-by Download | Visiting malicious website auto-downloads keylogger | 🔴 HIGH |
| Physical Access | Hardware keylogger plugged in while person is away | 🟡 MEDIUM |
| Exploiting Vulnerability | Unpatched software flaw used to install remotely | 🔴 CRITICAL |

### Impact

- 💸 **Financial Loss** — Stolen banking credentials lead to direct monetary theft
- 🪪 **Identity Theft** — Captured personal data enables impersonation and fraud
- 🏢 **Corporate Espionage** — Trade secrets and source code exposed
- 🔑 **Account Takeover** — Email, social media, cloud accounts compromised
- ⚖️ **Legal Consequences** — Criminal prosecution for attacker; breach liability for victim

---

## 🔎 Detection Guide

### Signs of a Software Keylogger
- Unusual CPU/memory usage by unknown background processes
- Hard drive activity when no applications are running
- Slow performance without obvious cause
- Antivirus alerts about unknown programs accessing the network
- Unfamiliar processes in Task Manager / Process Monitor
- Unexpected outbound network connections

### Detection Commands (Linux)

```bash
# Check for suspicious processes writing to log files
sudo lsof | grep -i 'key\|log' | grep REG

# Check for unexpected outbound connections
ss -tulnp
netstat -an | grep ESTABLISHED

# Scan for rootkits
sudo rkhunter --check
sudo chkrootkit
```

### Detection Commands (Windows PowerShell)

```powershell
# Check startup programs for suspicious entries
Get-CimInstance Win32_StartupCommand | Select-Object Name, Command, Location

# List processes with hook-related modules
Get-Process | Where-Object { $_.Modules.ModuleName -like '*hook*' }
```

---

## 🛡️ Defense & Prevention

### For Individual Users
1. Keep OS and all software fully patched at all times
2. Use a reputable antivirus with real-time protection enabled
3. Never download software from untrusted sources
4. Be cautious with email attachments — verify sender identity first
5. **Use a password manager** — auto-fill defeats keystroke capture entirely
6. Enable Multi-Factor Authentication (MFA) on all accounts
7. Use a virtual keyboard for sensitive inputs on shared/public computers
8. Physically inspect USB ports on shared machines before use

### For Organizations
1. Deploy Endpoint Detection and Response (EDR) across all workstations
2. Enforce least-privilege access — no default admin rights for users
3. Implement application whitelisting to block unauthorized software
4. Monitor network traffic for anomalous outbound data
5. Conduct regular security awareness training (phishing is the top vector)
6. Use hardware security modules (HSMs) for cryptographic key storage
7. Perform regular penetration tests to find vulnerabilities proactively
8. Maintain an incident response plan for credential theft scenarios

---

## ⚖️ Legal Framework

| Scenario | Legal Status | Key Requirement |
|---|---|---|
| Your own system | ✅ Legal | You own the device |
| Authorized penetration testing | ✅ Legal | Written authorization required |
| Employer monitoring employees | ⚠️ Varies | Policy disclosure + consent |
| Another person's system without consent | ❌ ILLEGAL | Criminal offense everywhere |

**Relevant Laws:**
- **CFAA** — Computer Fraud and Abuse Act (USA)
- **ECPA** — Electronic Communications Privacy Act (USA)
- **Computer Misuse Act 1990** (UK)
- **PECA 2016** — Pakistan Electronic Crimes Act (Pakistan)

---

## 📄 Full Documentation

A complete, professionally formatted Word document is included in this repository:

📎 **`Task2_Keylogger_Study_SaqibRaheemKhan.docx`**

It contains:
- Full technical breakdown with tables and diagrams
- Complete line-by-line code explanation
- Risk assessment with threat actor profiles
- Detection tools and techniques
- Defense guide for individuals and organizations
- Legal framework and case studies

---

## 🗂️ Repository Structure

```
task2-keystroke-logging/
│
├── README.md                              ← This file (full documentation)
└── Task2_Keylogger_Study_SaqibRaheemKhan.docx  ← Detailed Word report
```

---

## 🛡️ Legal & Ethical Notice

```
╔══════════════════════════════════════════════════════════════╗
║  ⚠️  IMPORTANT — READ BEFORE USE                             ║
╠══════════════════════════════════════════════════════════════╣
║  This repository is produced STRICTLY for:                   ║
║    • Educational purposes                                    ║
║    • Cybersecurity awareness and defense                     ║
║    • ARCH Technologies Internship Program (M-1)             ║
║                                                              ║
║  No working malicious code is present in this repository.   ║
║  All code shown is conceptual pseudocode for understanding  ║
║  the mechanism — not for deployment or misuse.              ║
║                                                              ║
║  Unauthorized keystroke logging is ILLEGAL under:           ║
║    • CFAA (USA)  • Computer Misuse Act (UK)                 ║
║    • PECA 2016 (Pakistan)  • And most global jurisdictions  ║
╚══════════════════════════════════════════════════════════════╝
```

---

## 👤 Author

<div align="center">

**Saqib Raheem Khan**  
*Cyber Security Intern | ARCH Technologies — Month 1*

[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=for-the-badge&logo=github)](https://github.com/YOUR_USERNAME)

---

*ARCH Technologies — Sharpening your hidden skills for a brighter future*

</div>
