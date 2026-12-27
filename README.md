# Backend - Systeme d'inscription aux evenements

API REST permettant aux utilisateurs de creer un compte, de consulter les evenements et de s'inscrire ou se desinscrire.

## Fonctionnalites

- Inscription et authentification des utilisateurs avec JWT
- Gestion des utilisateurs et distinction entre organisateurs et participants
- Creation, consultation, modification et suppression des evenements
- Inscription, annulation et suivi des inscriptions
- Controle du nombre de places disponibles
- Gestion via l'interface d'administration Django
- API REST avec Django REST Framework

## Technologies backend

- Python 3.12
- Django 5.2
- Django REST Framework
- Django REST Framework Simple JWT
- SQLite

## Structure du projet

```text
.
|-- manage.py
|-- db.sqlite3
|-- System_inscription/
|   |-- settings.py
|   |-- urls.py
|   |-- wsgi.py
|   `-- asgi.py
|-- users/
|-- Events/
|-- Registration/
|-- requirements.txt
`-- README.md
```

## Installation

1. Installer Python 3.12 ou une version compatible.

2. Se placer dans le dossier du projet :

```bash
cd c:\Users\bakar\Desktop\stage\System_inscription
```

3. Creer et activer un environnement virtuel :

```bash
python -m venv .venv
.venv\Scripts\activate
```

4. Installer les dependances backend :

```bash
pip install -r requirements.txt
```

5. Appliquer les migrations :

```bash
python manage.py migrate
```

6. Creer un super utilisateur :

```bash
python manage.py createsuperuser
```

7. Demarrer le serveur :

```bash
python manage.py runserver
```

Le backend est disponible a l'adresse `http://127.0.0.1:8000/`.


## Principaux endpoints

### Utilisateurs

| Methode | Endpoint | Description |
|---|---|---|
| POST | `/api/users/register/` | Creer un compte |
| POST | `/api/users/login/` | Obtenir les jetons JWT |
| POST | `/api/users/token/refresh/` | Actualiser le jeton JWT |
| GET | `/api/users/me/` | Recuperer le profil connecte |

### Evenements

| Methode | Endpoint | Description |
|---|---|---|
| GET | `/api/events/` | Liste des evenements |
| POST | `/api/events/` | Creer un evenement (utilisateur organisateur) |
| GET | `/api/events/{id}/` | Detail d'un evenement |
| PUT/PATCH | `/api/events/{id}/` | Modifier un evenement |
| DELETE | `/api/events/{id}/` | Supprimer un evenement |

### Inscriptions

| Methode | Endpoint | Description |
|---|---|---|
| GET | `/api/registrations/` | Liste des inscriptions de l'utilisateur connecte |
| POST | `/api/registrations/` | Inscrire l'utilisateur a un evenement |
| GET | `/api/registrations/{id}/` | Detail d'une inscription |
| DELETE | `/api/registrations/{id}/` | Supprimer une inscription |
| POST | `/api/registrations/{id}/cancel/` | Annuler une inscription |

## Administration

L'interface d'administration est accessible avec :

`http://127.0.0.1:8000/admin/`


Ces valeurs peuvent etre modifiees dans `System_inscription/settings.py`.