# Coding: utf-8
# Coding by Alho-hue
# GitHub: https://github.com/alho-hue
# Licensed code MIT License
# App: PasswordGenerator

import random
import string

class PasswordGenerator:
    """
    Générateur de mots de passe sécurisés
    """
    def __init__(self, seed: int, length: int, uppercase: bool = False, 
                 numbers: bool = False, symbols: bool = False) -> None:
        """
        Initialise le générateur de mots de passe
        
        Args:
            seed: Graine pour la génération aléatoire
            length: Longueur du mot de passe
            uppercase: Inclure les majuscules
            numbers: Inclure les chiffres  
            symbols: Inclure les symboles
        """
        self.seed = seed
        self.length = length
        self.uppercase = uppercase
        self.numbers = numbers
        self.symbols = symbols
        
        # Initialiser le générateur aléatoire
        random.seed(self.seed)
        
    def generate(self) -> str:
        """
        Génère un mot de passe selon les paramètres
        
        Returns:
            str: Le mot de passe généré
        """
        # Caractères possibles de base (minuscules)
        characters = string.ascii_lowercase
        
        # Ajouter les caractères selon les options
        if self.uppercase:
            characters += string.ascii_uppercase
        if self.numbers:
            characters += string.digits
        if self.symbols:
            characters += string.punctuation
            
        # Vérifier qu'on a au moins un type de caractère
        if not characters:
            characters = string.ascii_lowercase  # Fallback
            
        # Générer le mot de passe
        password = ''.join(random.choice(characters) for _ in range(self.length))
        
        # Vérifier que le mot de passe respecte les options demandées
        password = self._ensure_character_types(password, characters)
        
        return password
    
    def _ensure_character_types(self, password: str, all_characters: str) -> str:
        """
        S'assure que le mot de passe contient bien les types de caractères demandés
        
        Args:
            password: Le mot de passe à vérifier
            all_characters: Tous les caractères possibles
            
        Returns:
            str: Mot de passe corrigé si nécessaire
        """
        # Si aucune option spéciale, retourner tel quel
        if not (self.uppercase or self.numbers or self.symbols):
            return password
            
        # Vérifier chaque type de caractère
        has_upper = self.uppercase and any(c in string.ascii_uppercase for c in password)
        has_digit = self.numbers and any(c in string.digits for c in password)
        has_symbol = self.symbols and any(c in string.punctuation for c in password)
        
        # Si tout est bon, retourner le mot de passe
        if (not self.uppercase or has_upper) and (not self.numbers or has_digit) and (not self.symbols or has_symbol):
            return password
            
        # Sinon, corriger le mot de passe
        password_list = list(password)
        
        # Remplacer des caractères aléatoires pour ajouter les types manquants
        if self.uppercase and not has_upper:
            upper_chars = [c for c in all_characters if c in string.ascii_uppercase]
            if upper_chars:
                pos = random.randint(0, len(password_list) - 1)
                password_list[pos] = random.choice(upper_chars)
                
        if self.numbers and not has_digit:
            digit_chars = [c for c in all_characters if c in string.digits]
            if digit_chars:
                pos = random.randint(0, len(password_list) - 1)
                password_list[pos] = random.choice(digit_chars)
                
        if self.symbols and not has_symbol:
            symbol_chars = [c for c in all_characters if c in string.punctuation]
            if symbol_chars:
                pos = random.randint(0, len(password_list) - 1)
                password_list[pos] = random.choice(symbol_chars)
                
        return ''.join(password_list)
    
    def __str__(self) -> str:
        """Représentation textuelle du générateur"""
        return (f"PasswordGenerator(seed={self.seed}, length={self.length}, "
                f"uppercase={self.uppercase}, numbers={self.numbers}, symbols={self.symbols})")
    
    def __repr__(self) -> str:
        """Représentation technique du générateur"""
        return self.__str__()

# Coding: utf-8
# Coding by Alho-hue
# GitHub: https://github.com/alho-hue
# Licensed code MIT License
# App: PasswordGenerator