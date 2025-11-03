# Coding: utf-8
# Coding by Alho-hue
# GitHub: https://github.com/alho-hue
# Licensed code MIT License
# App: PasswordGenerator

import string
import re

class PasswordSecurity:
    """
    Analyseur de sécurité des mots de passe
    """
    def __init__(self, password: str) -> None:
        """
        Initialise l'analyseur avec un mot de passe
        
        Args:
            password: Le mot de passe à analyser
        """
        self.password = password
        
    def security_level(self) -> str:
        """
        Détermine le niveau de sécurité du mot de passe
        
        Returns:
            str: Niveau de sécurité
        """
        if self._is_extremely_vulnerable():
            return "Extrêmement Vulnérable"
        elif self._is_vulnerable():
            return "Vulnérable"
        elif self._is_normal():
            return "Normal"
        elif self._is_secure():
            return "Sécurisé"
        elif self._is_perfect():
            return "Parfait"
        else:
            return "Normal"
    
    def _is_extremely_vulnerable(self) -> bool:
        """
        Vérifie si le mot de passe est extrêmement vulnérable
        
        Returns:
            bool: True si extrêmement vulnérable
        """
        length = len(self.password)
        
        # Trop court
        if length < 6:
            return True
            
        # Que des lettres minuscules
        if (self._count_uppercase() == 0 and 
            self._count_lowercase() > 0 and 
            self._count_digits() == 0 and 
            self._count_symbols() == 0):
            return True
            
        # Que des chiffres
        if (self._count_uppercase() == 0 and 
            self._count_lowercase() == 0 and 
            self._count_digits() > 0 and 
            self._count_symbols() == 0):
            return True
            
        # Mot de passe commun
        common_passwords = ["123456", "password", "azerty", "qwerty", "admin"]
        if self.password.lower() in common_passwords:
            return True
            
        return False
    
    def _is_vulnerable(self) -> bool:
        """
        Vérifie si le mot de passe est vulnérable
        
        Returns:
            bool: True si vulnérable
        """
        length = len(self.password)
        
        # Trop court
        if length < 8:
            return True
            
        # Peu de variété de caractères
        if (self._count_uppercase() <= 1 and 
            self._count_lowercase() > 0 and 
            self._count_digits() <= 1 and 
            self._count_symbols() == 0):
            return True
            
        # Pattern simple
        if re.match(r'^[a-z]+$', self.password) or re.match(r'^\d+$', self.password):
            return True
            
        return False
    
    def _is_normal(self) -> bool:
        """
        Vérifie si le mot de passe a une sécurité normale
        
        Returns:
            bool: True si sécurité normale
        """
        length = len(self.password)
        
        # Longueur moyenne
        if length < 10:
            return True
            
        # Bon mélange mais pourrait être mieux
        has_upper = self._count_uppercase() > 0
        has_lower = self._count_lowercase() > 0
        has_digit = self._count_digits() > 0
        has_symbol = self._count_symbols() > 0
        
        if (has_upper and has_lower and has_digit and not has_symbol) or \
           (has_upper and has_lower and has_digit and has_symbol and length < 12):
            return True
            
        return False
    
    def _is_secure(self) -> bool:
        """
        Vérifie si le mot de passe est sécurisé
        
        Returns:
            bool: True si sécurisé
        """
        length = len(self.password)
        
        # Longueur correcte
        if length < 12:
            return False
            
        # Bon mélange de caractères
        has_upper = self._count_uppercase() > 0
        has_lower = self._count_lowercase() > 0
        has_digit = self._count_digits() > 0
        has_symbol = self._count_symbols() > 0
        
        if has_upper and has_lower and has_digit and has_symbol:
            return True
            
        return False
    
    def _is_perfect(self) -> bool:
        """
        Vérifie si le mot de passe est parfait
        
        Returns:
            bool: True si parfait
        """
        length = len(self.password)
        
        # Longueur importante
        if length < 16:
            return False
            
        # Excellente variété
        has_upper = self._count_uppercase() >= 2
        has_lower = self._count_lowercase() >= 2
        has_digit = self._count_digits() >= 2
        has_symbol = self._count_symbols() >= 2
        
        # Entropie élevée (pas de patterns simples)
        if (has_upper and has_lower and has_digit and has_symbol and
            not self._has_common_patterns()):
            return True
            
        return False
    
    def _count_uppercase(self) -> int:
        """Compte les majuscules"""
        return sum(1 for c in self.password if c in string.ascii_uppercase)
    
    def _count_lowercase(self) -> int:
        """Compte les minuscules"""
        return sum(1 for c in self.password if c in string.ascii_lowercase)
    
    def _count_digits(self) -> int:
        """Compte les chiffres"""
        return sum(1 for c in self.password if c in string.digits)
    
    def _count_symbols(self) -> int:
        """Compte les symboles"""
        return sum(1 for c in self.password if c in string.punctuation)
    
    def _has_common_patterns(self) -> bool:
        """Vérifie les patterns communs"""
        # Sequences simples
        sequences = ["123", "abc", "xyz", "qwe", "azerty", "qwerty"]
        password_lower = self.password.lower()
        
        for seq in sequences:
            if seq in password_lower:
                return True
                
        # Répétitions
        if re.search(r'(.)\1{2,}', self.password):  # 3 mêmes caractères consécutifs
            return True
            
        return False
    
    def get_detailed_analysis(self) -> dict:
        """
        Retourne une analyse détaillée du mot de passe
        
        Returns:
            dict: Analyse détaillée
        """
        return {
            "length": len(self.password),
            "uppercase": self._count_uppercase(),
            "lowercase": self._count_lowercase(),
            "digits": self._count_digits(),
            "symbols": self._count_symbols(),
            "security_level": self.security_level(),
            "has_common_patterns": self._has_common_patterns()
        }

# Coding: utf-8
# Coding by Alho-hue
# GitHub: https://github.com/alho-hue
# Licensed code MIT License
# App: PasswordGenerator