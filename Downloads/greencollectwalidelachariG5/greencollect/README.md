# GreenCollect — Système de Gestion des Déchets Recyclables

Application web Django pour le suivi de la collecte des matériaux recyclables.

## Installation

```bash
# 1. Cloner le dépôt
git clone https://github.com/votre-utilisateur/greencollect.git
cd greencollect

# 2. Créer un environnement virtuel
python -m venv venv
source venv/bin/activate       # Linux/Mac
venv\Scripts\activate          # Windows

# 3. Installer Django
pip install -r requirements.txt

# 4. Initialiser la base de données et créer les comptes
python setup.py

# 5. Lancer le serveur
python manage.py runserver
```

## Accès

| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/ | Application principale |
| http://127.0.0.1:8000/admin/ | Interface d'administration |

## Comptes par défaut

| Utilisateur | Mot de passe | Rôle |
|-------------|-------------|------|
| admin | admin123 | Responsable Environnement (Admin) |
| agent | agent123 | Agent de Collecte |

## Structure du projet

```
greencollect/
├── greencollect/          # Configuration Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── collecte/              # Application principale
│   ├── models.py          # Modèles : Dechet, TypeDechet, SiteCollecte
│   ├── views.py           # Vues
│   ├── forms.py           # Formulaires
│   ├── admin.py           # Interface /admin
│   ├── urls.py            # Routes
│   ├── fixtures/          # Données de démonstration
│   └── templates/         # Templates HTML + Bootstrap
├── manage.py
├── setup.py               # Script d'initialisation
└── requirements.txt
```

## Fonctionnalités

- **Tableau de bord** : compteurs globaux, volume par type, top 5 sites
- **Dépôts** : liste, ajout, modification, suppression
- **Filtrage** : par site, type de déchet, quantité minimale, période
- **Sites** : liste avec taux de remplissage
- **Admin Django** : tonnage total par site visible dans /admin/
