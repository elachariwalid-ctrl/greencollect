#!/usr/bin/env python
"""
Script d'initialisation du projet GreenCollect.
Lance ce script une seule fois pour configurer la base de données.
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'greencollect.settings')

# Ajout du répertoire courant au path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

django.setup()

from django.core.management import call_command
from django.contrib.auth.models import User

print("=== Initialisation de GreenCollect ===\n")

# 1. Migrations
print("[1/3] Création de la base de données...")
call_command('migrate', verbosity=0)
print("  ✓ Base de données créée.")

# 2. Données de test
print("[2/3] Chargement des données de démonstration...")
call_command('loaddata', 'donnees_initiales', verbosity=0)
print("  ✓ Données chargées.")

# 3. Superutilisateur admin
print("[3/3] Création des comptes utilisateurs...")

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@greencollect.fr', 'admin123')
    print("  ✓ Compte admin créé  (login: admin / mdp: admin123)")
else:
    print("  - Compte admin déjà existant.")

if not User.objects.filter(username='agent').exists():
    User.objects.create_user('agent', 'agent@greencollect.fr', 'agent123')
    print("  ✓ Compte agent créé  (login: agent / mdp: agent123)")
else:
    print("  - Compte agent déjà existant.")

print("\n=== Initialisation terminée ===")
print("\nPour lancer le serveur :")
print("  python manage.py runserver")
print("\nAccès :")
print("  Application : http://127.0.0.1:8000/")
print("  Administration : http://127.0.0.1:8000/admin/")
