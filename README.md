# 🔐 Password Generator

[![Python Version](https://img.shields.io/badge/python-3.6%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub](https://img.shields.io/badge/GitHub-Alho--hue-lightgrey.svg)](https://github.com/alho-hue)

> A secure password generator with a clean, minimal desktop interface.

## ✨ Features

- 🎨 **Clean, minimal UI** — light theme, simple and modern
- 🔐 **Secure generation** with cryptographic-grade randomness
- 🛡️ **Real-time security analysis** with 5 strength levels
- ⚙️ **Flexible options**: uppercase, digits, symbols, custom length (8–50)
- 📋 **One-click copy** to clipboard
- 🚀 **Fast generation**
- 🔒 **Zero dependencies** — 100% Python standard library

## 🚀 Installation & Usage

### Requirements
- **Python 3.6** or later

### Run

```bash
git clone https://github.com/alho-hue/PasswordGenerator.git
cd PasswordGenerator
python main.py
```

No installation needed — the app uses only the Python standard library.

### Optional: build an executable

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name="PasswordGenerator" main.py
# The executable will be in the dist/ folder
```

## 🧩 Project structure

```
PasswordGenerator/
├── 📄 main.py        # Entry point
├── 📄 display.py     # Tkinter graphical interface
├── 📄 generate.py    # Password generation engine
├── 📄 security.py    # Password strength analyzer
├── 📄 .gitignore     # Git ignore rules
├── 📄 README.md      # Documentation
└── 📄 LICENSE        # MIT License
```

## 🧰 Tech stack

- 🐍 Python 3.x
- 🖥️ Tkinter (standard library)
- 🔐 `secrets` module for cryptographically secure generation

## 👨‍💻 Author

**Alhousseyni Diallo**  
📧 Contact: [alhousseynid504@gmail.com](mailto:alhousseynid504@gmail.com)  
🌐 GitHub: [https://github.com/Alho-hue](https://github.com/Alho-hue)

## ⚖️ License

This project is distributed under the MIT License — you are free to reuse, modify, and share it.

---

⭐ **If you find this project useful, consider giving it a star on GitHub!**
