# 📊 entropy-guard

### *Don’t guess your password strength – measure it in bits of entropy.*

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Made with](https://img.shields.io/badge/built%20with-re%20%26%20math-orange)]()

---

## 🎯 What is entropy-guard?

**entropy-guard** is a minimalist, scientific password strength evaluator.  
Instead of vague “medium” or “strong” labels, it gives you:

- 🔢 **Entropy (bits)** – the mathematical measure of password randomness  
- 📋 **Score‑based grade** (Weak → Very Strong) using 5 common rules

No external libraries, no network calls – just you, your terminal, and the laws of information theory.

---

## ✨ Features

| Feature | What it does |
|---------|---------------|
| **Entropy calculation** | `log₂(95^length)` – based on 95 printable ASCII characters |
| **5‑factor scoring** | Length ≥8, uppercase, lowercase, digit, special char |
| **Instant feedback** | Runs in milliseconds |
| **Zero dependencies** | Only uses built‑in `re` and `math` |
| **Works offline** | No API keys, no data sent anywhere |

---

## 📸 Demo

$ python entropy_guard.py
Enter password: qwerty123
strength : Weak
entropy : 52.5 bits

 ---

 ## 🔮 Future ideas
 - Show estimated crack time (milliseconds to centuries)

 - Compare against common password lists (rockyou.txt)

 - Colour‑coded terminal output

 - Accept password as command‑line argument (--password)

 ---

 ## 🧠 How entropy is calculated
 - Entropy (in bits) = log₂(95 ^ length)

 95 = number of possible characters on a standard US keyboard (uppercase, lowercase, digits, special symbols)

 - The exponent is the password length

 - Why this matters: every extra character roughly adds 6.6 bits of entropy (because log₂(95) ≈ 6.57).
 - A password with 70 bits is generally considered secure against brute‑force attacks.



 ## 📄 License
 - MIT © Vansh1405008

 ---
## 🚀 Quick start

### 1. Clone the repository

```bash
git clone https://github.com/Vansh140508/entropy-guard.git
cd entropy-guard
