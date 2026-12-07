# Coding: utf-8
# Coding by Alho-hue
# GitHub: https://github.com/alho-hue
# Licensed code MIT License
# App: PasswordGenerator

import tkinter as tk
from tkinter import ttk, messagebox
from generate import PasswordGenerator
from security import PasswordSecurity


class PasswordGeneratorApp:
    def __init__(self):
        self.setup_variables()
        self.setup_ui()

    def setup_variables(self):
        """Initialise les variables de l'application"""
        self.uppercase = False
        self.numbers = False
        self.symbols = False
        self.password = ""
        self.password_length = 16

    def setup_ui(self):
        """Crée la fenêtre principale"""
        self.root = tk.Tk()
        self.root.title("Password Generator")
        self.root.geometry("520x560")
        self.root.resizable(False, False)
        self.root.configure(bg="#f5f6fa")

        self.setup_styles()
        self.create_widgets()
        self.center_window()

    def setup_styles(self):
        """Configure le thème clair et minimaliste"""
        style = ttk.Style(self.root)
        style.theme_use("clam")

        bg = "#f5f6fa"
        card = "#ffffff"
        text = "#2d3436"
        muted = "#636e72"
        accent = "#0984e3"
        accent_hover = "#0872c4"
        border = "#dfe6e9"

        style.configure("TFrame", background=bg)
        style.configure("Card.TFrame", background=card)
        style.configure("TLabel", background=bg, foreground=text,
                        font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 20, "bold"),
                        foreground=text, background=bg)
        style.configure("Subtitle.TLabel", font=("Segoe UI", 10),
                        foreground=muted, background=bg)
        style.configure("CardTitle.TLabel", font=("Segoe UI", 11, "bold"),
                        foreground=text, background=card)
        style.configure("Muted.TLabel", font=("Segoe UI", 9),
                        foreground=muted, background=card)

        style.configure("Accent.TButton", font=("Segoe UI", 11, "bold"),
                        background=accent, foreground="#ffffff",
                        borderwidth=0, padding=(20, 10))
        style.map("Accent.TButton",
                  background=[("active", accent_hover), ("pressed", accent_hover)])

        style.configure("Ghost.TButton", font=("Segoe UI", 10),
                        background=card, foreground=text, borderwidth=1,
                        padding=(12, 7))
        style.map("Ghost.TButton",
                  background=[("active", "#f1f2f6")])

        style.configure("TCheckbutton", background=card, foreground=text,
                        font=("Segoe UI", 10))
        style.map("TCheckbutton",
                  background=[("active", card)])

        style.configure("TSpinbox", fieldbackground="#ffffff",
                        foreground=text, arrowcolor=text,
                        bordercolor=border, lightcolor=border,
                        darkcolor=border)

    def center_window(self):
        """Centre la fenêtre sur l'écran"""
        self.root.update_idletasks()
        width, height = self.root.winfo_width(), self.root.winfo_height()
        x = (self.root.winfo_screenwidth() - width) // 2
        y = (self.root.winfo_screenheight() - height) // 2
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def create_widgets(self):
        """Crée tous les widgets de l'interface"""
        # En-tête
        header = ttk.Frame(self.root)
        header.pack(fill=tk.X, padx=30, pady=(30, 20))

        ttk.Label(header, text="Password Generator",
                  style="Title.TLabel").pack(anchor="w")
        ttk.Label(header, text="Generate strong passwords in a few clicks",
                  style="Subtitle.TLabel").pack(anchor="w", pady=(4, 0))

        # Carte de configuration
        card = ttk.Frame(self.root, style="Card.TFrame", padding=20)
        card.pack(fill=tk.X, padx=30)

        ttk.Label(card, text="Options", style="CardTitle.TLabel").pack(anchor="w")

        options = ttk.Frame(card)
        options.pack(fill=tk.X, pady=(12, 0))

        self.uppercase_var = tk.BooleanVar(value=self.uppercase)
        ttk.Checkbutton(options, text="Uppercase (A-Z)",
                        variable=self.uppercase_var,
                        command=self.toggle_uppercase).pack(side=tk.LEFT, padx=(0, 18))

        self.numbers_var = tk.BooleanVar(value=self.numbers)
        ttk.Checkbutton(options, text="Digits (0-9)",
                        variable=self.numbers_var,
                        command=self.toggle_numbers).pack(side=tk.LEFT, padx=(0, 18))

        self.symbols_var = tk.BooleanVar(value=self.symbols)
        ttk.Checkbutton(options, text="Symbols (!@#)",
                        variable=self.symbols_var,
                        command=self.toggle_symbols).pack(side=tk.LEFT)

        # Longueur
        length_frame = ttk.Frame(card)
        length_frame.pack(fill=tk.X, pady=(16, 0))

        ttk.Label(length_frame, text="Length",
                  style="Muted.TLabel").pack(anchor="w")

        length_row = ttk.Frame(length_frame)
        length_row.pack(fill=tk.X, pady=(6, 0))

        self.length_var = tk.StringVar(value=str(self.password_length))
        spinbox = ttk.Spinbox(length_row, from_=8, to=50,
                              textvariable=self.length_var, width=6)
        spinbox.pack(side=tk.LEFT)
        ttk.Label(length_row, text="  characters",
                  style="Muted.TLabel").pack(side=tk.LEFT, pady=(6, 0))

        # Bouton générer
        ttk.Button(self.root, text="Generate password",
                   style="Accent.TButton",
                   command=self.generate_password).pack(pady=20)

        # Carte de résultat
        result_card = ttk.Frame(self.root, style="Card.TFrame", padding=20)
        result_card.pack(fill=tk.X, padx=30)

        ttk.Label(result_card, text="Password",
                  style="CardTitle.TLabel").pack(anchor="w")

        display_frame = tk.Frame(result_card, bg="#ffffff",
                                 highlightbackground="#dfe6e9",
                                 highlightthickness=1)
        display_frame.pack(fill=tk.X, pady=(10, 8))

        self.password_label = tk.Label(
            display_frame,
            text="No password generated",
            font=("Consolas", 14),
            fg="#b2bec3",
            bg="#ffffff",
            anchor="w",
            padx=14,
            pady=12,
            wraplength=400
        )
        self.password_label.pack(fill=tk.X)

        actions = ttk.Frame(result_card)
        actions.pack(fill=tk.X)

        ttk.Button(actions, text="Copy",
                   style="Ghost.TButton",
                   command=self.copy_password).pack(side=tk.LEFT)
        ttk.Button(actions, text="Clear",
                   style="Ghost.TButton",
                   command=self.clear_password).pack(side=tk.LEFT, padx=(10, 0))

        # Sécurité
        self.security_label = tk.Label(
            result_card,
            text="",
            font=("Segoe UI", 10, "bold"),
            bg="#ffffff",
            anchor="w"
        )
        self.security_label.pack(fill=tk.X, pady=(10, 0))

    def toggle_uppercase(self):
        """Active/désactive les majuscules"""
        self.uppercase = self.uppercase_var.get()

    def toggle_numbers(self):
        """Active/désactive les chiffres"""
        self.numbers = self.numbers_var.get()

    def toggle_symbols(self):
        """Active/désactive les symboles"""
        self.symbols = self.symbols_var.get()

    def generate_password(self):
        """Génère un nouveau mot de passe"""
        try:
            length = int(self.length_var.get())
            if length < 8 or length > 50:
                messagebox.showerror("Error",
                                     "Length must be between 8 and 50 characters")
                return

            generator = PasswordGenerator(
                length=length,
                uppercase=self.uppercase,
                numbers=self.numbers,
                symbols=self.symbols
            )

            self.password = generator.generate()

            self.password_label.config(text=self.password, fg="#2d3436")

            security = PasswordSecurity(self.password)
            level = security.security_level()
            self.security_label.config(text=f"Security: {level}")
            self.color_security_level(level)

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")

    def color_security_level(self, level):
        """Colorie le niveau de sécurité"""
        colors = {
            "Extremely Vulnerable": "#d63031",
            "Vulnerable": "#e17055",
            "Normal": "#fdcb6e",
            "Secure": "#00b894",
            "Perfect": "#0984e3"
        }
        color = colors.get(level, "#2d3436")
        self.security_label.config(fg=color)

    def copy_password(self):
        """Copie le mot de passe dans le presse-papier"""
        if self.password:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.password)
            self.password_label.config(text=self.password + "  ✓ Copied",
                                       fg="#00b894")
        else:
            messagebox.showwarning("Warning", "No password to copy")

    def clear_password(self):
        """Efface le mot de passe affiché"""
        self.password = ""
        self.password_label.config(text="No password generated", fg="#b2bec3")
        self.security_label.config(text="", fg="#2d3436")

    def run(self):
        """Lance l'application"""
        self.root.mainloop()
