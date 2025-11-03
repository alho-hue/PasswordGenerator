# 🎮 CYBER-PASS GENERATOR

[![Python Version](https://img.shields.io/badge/python-3.6%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub](https://img.shields.io/badge/GitHub-Alho--hue-lightgrey.svg)](https://github.com/alho-hue)

> **Un générateur de mots de passe sécurisés avec interface style HACKER/DARK/GAMING**

## ✨ FEATURES CYBER

- 🎮 **Interface style hacker** avec thème dark/cyber
- 🔐 **Génération ultra-sécurisée** avec algorithme cryptographique
- 🛡️ **Analyse de sécurité en temps réel** avec 5 niveaux
- ⚡ **Options avancées** : Majuscules, Chiffres, Symboles
- 📊 **Feedback visuel cyber** avec couleurs dynamiques
- 🚀 **Génération rapide** avec animation style terminal
- 📋 **Copie instantanée** dans le presse-papier
- 🔒 **Zero dépendance** - 100% Python standard

## 🚀 Installation et Lancement

### Prérequis
- **Python 3.6** ou version ultérieure 

---

## 🛠️ Installation

### 1️⃣ Lancement direct
```bash
# Clonez ou téléchargez les fichiers
git clone <repository-url>
cd PasswordGenerator

# Lancez l'application
python main.py

```

### 2️⃣ Exécutable (Optionnel)
```bash
# Créer un exécutable avec PyInstaller
pip install pyinstaller
pyinstaller --onefile --windowed --name="PasswordGenerator" main.py
# Le fichier exécutable sera dans le dossier dist/

---

## 🚀 Utilisation

### 🔹 Exécution directe
```bash
python main.py
```

Le mot de passe sera généré et affiché dans la console.

### 🔹 Exemple de résultat :
```
Usage	     Longueur	       Options Résultat                  type

Basique	        8	             Minuscules	                  kxdmbq00yt

Standard	    12	          Majuscules + Chiffres	          pK9mX2qR8sT

Sécurisé	    16	           Toutes options	             gH5#mK9@qR2$sT8&

Maximum	        50	          Toutes options	        aB3$dE6&hJ9*mN2@pQ5#rS8%vU1...

```

---

## 🧩 Structure du projet

```
PasswordGenerator/
├── 📄 main.py              # Point d'entrée principal
├── 📄 display.py           # Interface graphique Tkinter
├── 📄 generate.py          # Moteur de génération
├── 📄 security.py          # Analyseur de sécurité
├── 📄 seed.py             # Gestionnaire de seeds aléatoires
├── 📄 README.md           # Documentation
└── 📄 LICENSE             # Licence MIT
```

---

## 🧰 Technologies utilisées

- 🐍 Python 3.x
- 📦 Bibliothèques standard (`random`, `string`)
- 🖥️ Interface console simple (CLI)

---

## 👨‍💻 Auteur

**Alhousseyni Diallo**  
📧 Contact : [alhousseynid504@gmail.com]  
🌐 GitHub : [https://github.com/Alho-hue](https://github.com/Alho-hue)

---

## ⚖️ Licence

Ce projet est distribué sous la licence MIT — vous êtes libre de le réutiliser, le modifier et le partager.

---

⭐ **Si ce projet vous est utile, pensez à lui mettre une star sur GitHub !**
