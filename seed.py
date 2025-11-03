# Coding: utf-8
# Coding by Alho-hue
# GitHub: https://github.com/alho-hue
# Licensed code MIT License
# App: PasswordGenerator

import random
import time
import hashlib

def create_seed() -> int:
    """
    Crée une seed aléatoire pour la génération de mots de passe
    
    Returns:
        int: Seed aléatoire
    """
    # Utiliser le temps actuel en millisecondes
    current_time = time.time() * 1000
    
    # Ajouter de l'entropie avec des données système
    entropy_data = f"{current_time}{random.getrandbits(32)}"
    
    # Créer un hash pour plus de sécurité
    seed_hash = hashlib.sha256(entropy_data.encode()).hexdigest()
    
    # Convertir en entier
    seed_int = int(seed_hash[:8], 16)
    
    # Initialiser le générateur aléatoire
    random.seed(seed_int)
    
    return seed_int

def create_deterministic_seed(master_key: str, service: str) -> int:
    """
    Crée une seed déterministe pour régénérer le même mot de passe
    
    Args:
        master_key: Clé maître de l'utilisateur
        service: Nom du service (email, site web, etc.)
        
    Returns:
        int: Seed déterministe
    """
    data = f"{master_key}:{service}"
    seed_hash = hashlib.sha256(data.encode()).hexdigest()
    return int(seed_hash[:8], 16)

# Coding: utf-8
# Coding by Alho-hue
# GitHub: https://github.com/alho-hue
# Licensed code MIT License
# App: PasswordGenerator