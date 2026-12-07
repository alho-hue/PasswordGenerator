# Coding: utf-8
# Coding by Alho-hue
# GitHub: https://github.com/alho-hue
# Licensed code MIT License
# App: PasswordGenerator

import secrets
import string


class PasswordGenerator:
    """
    Générateur de mots de passe sécurisés
    """
    def __init__(self, length: int, uppercase: bool = False,
                 numbers: bool = False, symbols: bool = False) -> None:
        """
        Initialise le générateur de mots de passe

        Args:
            length: Longueur du mot de passe
            uppercase: Inclure les majuscules
            numbers: Inclure les chiffres
            symbols: Inclure les symboles
        """
        self.length = length
        self.uppercase = uppercase
        self.numbers = numbers
        self.symbols = symbols

    def _character_pools(self) -> list[str]:
        """Retourne les pools de caractères activés"""
        pools = [string.ascii_lowercase]
        if self.uppercase:
            pools.append(string.ascii_uppercase)
        if self.numbers:
            pools.append(string.digits)
        if self.symbols:
            pools.append(string.punctuation)
        return pools

    def generate(self) -> str:
        """
        Génère un mot de passe selon les paramètres

        Returns:
            str: Le mot de passe généré
        """
        pools = self._character_pools()
        all_characters = "".join(pools)

        # Garantir au moins un caractère de chaque type demandé
        password_chars = [secrets.choice(pool) for pool in pools]
        remaining = self.length - len(password_chars)
        password_chars += [secrets.choice(all_characters)
                           for _ in range(max(remaining, 0))]

        # Mélanger pour éviter que les premiers caractères soient prévisibles
        secrets.SystemRandom().shuffle(password_chars)

        return "".join(password_chars)

    def __str__(self) -> str:
        """Représentation textuelle du générateur"""
        return (f"PasswordGenerator(length={self.length}, "
                f"uppercase={self.uppercase}, numbers={self.numbers}, "
                f"symbols={self.symbols})")

    def __repr__(self) -> str:
        """Représentation technique du générateur"""
        return self.__str__()
