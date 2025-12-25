# API FastAPI Boutique

Petite API FastAPI de démonstration pour gérer une liste de produits en mémoire.

## Prérequis
- Python 3.10+
- pip

## Installation rapide
```bash
python -m venv venv
# Windows
venv\\Scripts\\activate
pip install fastapi uvicorn
```

## Lancer le serveur
```bash
# Depuis la racine du projet
uvicorn main:app --reload
```

Ouvrir ensuite http://127.0.0.1:8000/docs pour tester les routes via l'interface Swagger.

## Routes disponibles
- GET `/` : message de bienvenue
- GET `/items` : liste des produits
- GET `/items/{item_id}` : produit par id
- POST `/items` : ajouter un produit (JSON)
- PUT `/items/{item_id}` : mettre à jour un produit
- DELETE `/items/{item_id}` : supprimer un produit

## Notes
- Les données sont stockées en mémoire ; elles sont perdues au redémarrage.
- Ajoutez vos variables sensibles dans un fichier `.env` (ignoré par Git).
