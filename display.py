# Coding: utf-8
# Coding by Alho-hue
# GitHub: https://github.com/alho-hue
# Licensed code MIT License
# App: PasswordGenerator

import tkinter as tk
from tkinter import ttk, messagebox
from generate import PasswordGenerator
from security import PasswordSecurity
from seed import create_seed

class PasswordGeneratorApp:
    def __init__(self):
        self.setup_variables()
        self.setup_ui()
        
    def setup_variables(self):
        """Initialise les variables de l'application"""
        self.seed = None
        self.uppercase = False
        self.numbers = False 
        self.symbols = False
        self.password = ""
        self.password_length = 16  # Valeur par défaut plus sécurisée
        
    def setup_ui(self):
        """Crée l'interface utilisateur style hacker"""
        self.root = tk.Tk()
        self.root.title("🔐 CYBER-PASS GENERATOR v1.0")
        self.root.geometry("600x550")
        self.root.resizable(False, False)
        self.root.configure(bg="#0a0a0a")
        
        # Style hacker
        self.setup_hacker_styles()
        
        # Cadre principal
        self.main_frame = ttk.Frame(self.root, padding=20)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        self.create_widgets()
        
    def setup_hacker_styles(self):
        """Configure les styles style hacker/dark/gaming"""
        style = ttk.Style()
        
        # Couleurs du thème hacker
        bg_dark = "#0a0a0a"
        bg_darker = "#050505"
        green_cyber = "#00ff00"
        green_dark = "#00cc00"
        blue_cyber = "#0088ff"
        red_cyber = "#ff0033"
        
        # Configuration des styles
        style.configure("TFrame", background=bg_dark)
        style.configure("TLabel", background=bg_dark, foreground=green_cyber, font=("Consolas", 10))
        style.configure("Title.TLabel", font=("Courier New", 16, "bold"), foreground=blue_cyber)
        style.configure("Cyber.TLabel", font=("Courier New", 11), foreground=green_cyber)
        style.configure("Password.TLabel", font=("Courier New", 12, "bold"), foreground="#ffffff", background=bg_darker)
        
        # Styles pour les boutons
        style.configure("Cyber.TButton", font=("Courier New", 10, "bold"), 
                       background=bg_darker, foreground=green_cyber)
        style.map("Cyber.TButton",
                 background=[('active', bg_darker)],
                 foreground=[('active', blue_cyber)])
        
        # Style pour les checkbuttons
        style.configure("Cyber.TCheckbutton", background=bg_dark, foreground=green_cyber,
                       font=("Courier New", 9))
        
        # Style pour les spinbox
        style.configure("Cyber.TSpinbox", fieldbackground=bg_darker, background=bg_dark,
                       foreground=green_cyber, insertcolor=green_cyber)
        
    def create_widgets(self):
        """Crée tous les widgets de l'interface"""
        # En-tête style terminal
        self.create_header()
        
        # Section de configuration
        self.create_config_section()
        
        # Section de génération
        self.create_generation_section()
        
        # Section de résultat
        self.create_result_section()
        
        # Section de sécurité
        self.create_security_section()
        
        # Footer style hacker
        self.create_footer()
        
    def create_header(self):
        """Crée l'en-tête style terminal"""
        header_frame = ttk.Frame(self.main_frame)
        header_frame.pack(pady=(0, 20))
        
        # Titre principal
        title_label = ttk.Label(header_frame, 
                               text="▓▒░ CYBER-PASS GENERATOR v1.0 ░▒▓",
                               style="Title.TLabel")
        title_label.pack()
        
        # Sous-titre
        subtitle_label = ttk.Label(header_frame, 
                                  text=">>> Secure Password Generation System <<<",
                                  style="Cyber.TLabel")
        subtitle_label.pack(pady=(5, 0))
        
        # Ligne de séparation
        sep_label = ttk.Label(header_frame, 
                             text="▬" * 60,
                             style="Cyber.TLabel")
        sep_label.pack(pady=10)
        
    def create_config_section(self):
        """Crée la section de configuration"""
        config_frame = ttk.Frame(self.main_frame)
        config_frame.pack(pady=10, fill=tk.X)
        
        # Titre section
        config_title = ttk.Label(config_frame, 
                                text="[CONFIGURATION PARAMETERS]",
                                style="Cyber.TLabel")
        config_title.pack(anchor="w")
        
        # Options
        options_frame = ttk.Frame(config_frame)
        options_frame.pack(pady=10, fill=tk.X)
        
        # Option Majuscules
        self.uppercase_var = tk.BooleanVar(value=self.uppercase)
        uppercase_btn = ttk.Checkbutton(options_frame, 
                                       text="[✓] UPPERCASE (A-Z)",
                                       variable=self.uppercase_var,
                                       command=self.toggle_uppercase,
                                       style="Cyber.TCheckbutton")
        uppercase_btn.pack(side=tk.LEFT, padx=10)
        
        # Option Chiffres
        self.numbers_var = tk.BooleanVar(value=self.numbers)
        numbers_btn = ttk.Checkbutton(options_frame, 
                                     text="[✓] DIGITS (0-9)",
                                     variable=self.numbers_var,
                                     command=self.toggle_numbers,
                                     style="Cyber.TCheckbutton")
        numbers_btn.pack(side=tk.LEFT, padx=10)
        
        # Option Symboles
        self.symbols_var = tk.BooleanVar(value=self.symbols)
        symbols_btn = ttk.Checkbutton(options_frame, 
                                     text="[✓] SYMBOLS (!@#)",
                                     variable=self.symbols_var,
                                     command=self.toggle_symbols,
                                     style="Cyber.TCheckbutton")
        symbols_btn.pack(side=tk.LEFT, padx=10)
        
        # Longueur
        length_frame = ttk.Frame(config_frame)
        length_frame.pack(pady=10, fill=tk.X)
        
        ttk.Label(length_frame, text="LENGTH:", style="Cyber.TLabel").pack(side=tk.LEFT)
        
        self.length_var = tk.StringVar(value=str(self.password_length))
        length_spinbox = ttk.Spinbox(length_frame, from_=8, to=50, 
                                   textvariable=self.length_var, width=5,
                                   style="Cyber.TSpinbox")
        length_spinbox.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(length_frame, text="chars (MAX: 50)", style="Cyber.TLabel").pack(side=tk.LEFT)
        
    def create_generation_section(self):
        """Crée la section de génération"""
        gen_frame = ttk.Frame(self.main_frame)
        gen_frame.pack(pady=20)
        
        generate_btn = ttk.Button(gen_frame, 
                                 text="🚀 GENERATE PASSWORD",
                                 command=self.generate_password,
                                 style="Cyber.TButton")
        generate_btn.pack()
        
    def create_result_section(self):
        """Crée la section de résultat"""
        result_frame = ttk.Frame(self.main_frame)
        result_frame.pack(pady=10, fill=tk.X)
        
        ttk.Label(result_frame, text="[GENERATED PASSWORD]", style="Cyber.TLabel").pack(anchor="w")
        
        # Cadre pour le mot de passe style terminal
        password_display_frame = ttk.Frame(result_frame)
        password_display_frame.pack(fill=tk.X, pady=5)
        
        self.password_label = ttk.Label(password_display_frame, 
                                       text="[Awaiting generation...]",
                                       style="Password.TLabel",
                                       relief="sunken",
                                       padding=15)
        self.password_label.pack(fill=tk.X)
        
        # Boutons d'action
        action_frame = ttk.Frame(result_frame)
        action_frame.pack(pady=10)
        
        copy_btn = ttk.Button(action_frame, 
                             text="📋 COPY TO CLIPBOARD",
                             command=self.copy_password,
                             style="Cyber.TButton")
        copy_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = ttk.Button(action_frame,
                              text="🗑️ CLEAR",
                              command=self.clear_password,
                              style="Cyber.TButton")
        clear_btn.pack(side=tk.LEFT, padx=5)
        
    def create_security_section(self):
        """Crée la section de sécurité"""
        security_frame = ttk.Frame(self.main_frame)
        security_frame.pack(pady=10, fill=tk.X)
        
        ttk.Label(security_frame, text="[SECURITY ANALYSIS]", style="Cyber.TLabel").pack(anchor="w")
        
        # Cadre pour le niveau de sécurité
        security_display_frame = ttk.Frame(security_frame)
        security_display_frame.pack(fill=tk.X, pady=5)
        
        self.security_label = ttk.Label(security_display_frame, 
                                       text="[No password analyzed]",
                                       font=("Courier New", 11, "bold"),
                                       background="#0a0a0a",
                                       padding=10)
        self.security_label.pack(fill=tk.X)
        
    def create_footer(self):
        """Crée le footer style hacker"""
        footer_frame = ttk.Frame(self.main_frame)
        footer_frame.pack(pady=(20, 0))
        
        # Ligne de séparation
        sep_label = ttk.Label(footer_frame, 
                             text="▬" * 60,
                             style="Cyber.TLabel")
        sep_label.pack()
        
        # Credits
        credits_label = ttk.Label(footer_frame,
                                text=">>> Developed by Alho-hue | CYBER SECURITY SYSTEM <<<",
                                style="Cyber.TLabel")
        credits_label.pack(pady=10)
        
        # Status bar
        status_label = ttk.Label(footer_frame,
                               text="[STATUS: READY]",
                               style="Cyber.TLabel")
        status_label.pack()
        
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
                messagebox.showerror("ERROR", "Length must be between 8 and 50 characters")
                return
                
            # Animation de génération
            self.password_label.config(text="[GENERATING...]")
            self.root.update()
                
            # Créer la seed
            self.seed = create_seed()
            
            # Générer le mot de passe
            generator = PasswordGenerator(
                seed=self.seed,
                length=length,
                uppercase=self.uppercase,
                numbers=self.numbers,
                symbols=self.symbols
            )
            
            self.password = generator.generate()
            self.password_label.config(text=self.password)
            
            # Analyser la sécurité
            security = PasswordSecurity(self.password)
            security_level = security.security_level()
            self.security_label.config(text=f"[SECURITY LEVEL: {security_level}]")
            
            # Colorer selon le niveau de sécurité
            self.color_security_level(security_level)
            
        except ValueError:
            messagebox.showerror("ERROR", "Please enter a valid number")
            
    def color_security_level(self, level):
        """Colorie le niveau de sécurité"""
        colors = {
            "Extrêmement Vulnérable": "#ff0000",
            "Vulnérable": "#ff6600", 
            "Normal": "#ffff00",
            "Sécurisé": "#00ff00",
            "Parfait": "#00ccff"
        }
        color = colors.get(level, "#ffffff")
        self.security_label.config(foreground=color)
        
    def copy_password(self):
        """Copie le mot de passe dans le presse-papier"""
        if self.password:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.password)
            messagebox.showinfo("SUCCESS", "Password copied to clipboard!")
        else:
            messagebox.showwarning("WARNING", "No password to copy")
            
    def clear_password(self):
        """Efface le mot de passe affiché"""
        self.password = ""
        self.password_label.config(text="[Awaiting generation...]")
        self.security_label.config(text="[No password analyzed]", foreground="#00ff00")
            
    def run(self):
        """Lance l'application"""
        self.root.mainloop()

# Coding: utf-8
# Coding by Alho-hue
# GitHub: https://github.com/alho-hue
# Licensed code MIT License
# App: PasswordGenerator