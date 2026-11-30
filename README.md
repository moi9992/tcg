# TCG – Ouvreur de boosters Pokémon

Un petit jeu web pour ouvrir des boosters du **Set de Base Pokémon** (1999) et compléter sa collection, carte par carte.

## Fonctionnalités

- Ouverture de boosters fidèles à l'original : 11 cartes (5 communes, 3 peu communes, 1 rare, 2 énergies)
- Collection sauvegardée entre les parties, avec le compte des doublons
- Page collection des 102 cartes, triées par numéro, avec le numéro et le nom des cartes manquantes
- Données et images récupérées via l'API [TCGdex](https://tcgdex.dev)

## Technologies

- Python
- Flask et Jinja
- requests, pour interroger l'API TCGdex
- HTML et CSS

## Installation

1. Cloner le dépôt :
   ```
   git clone https://github.com/moi9992/tcg.git
   cd tcg
   ```
2. Créer l'environnement virtuel et installer les dépendances (avec [uv](https://github.com/astral-sh/uv)) :
   ```
   uv venv
   uv pip install flask python-dotenv requests
   ```
3. Créer un fichier `.env` à la racine :
   ```
   SECRET_KEY=une_cle_secrete_aleatoire
   FLASK_DEBUG=1
   ```

## Lancement

```
flask run
```

Puis ouvrir http://127.0.0.1:5000

## Structure

- `build_cards.py` : script à lancer une fois, qui récupère les cartes via l'API, les trie par rareté et les sauvegarde dans `cartes_base1.json`
- `tcg.py` : logique du jeu (ouverture de paquets, collection)
- `app.py` : application Flask
- `templates/` et `static/` : pages HTML et style

## Pistes d'évolution

- Ajouter d'autres extensions
- Afficher la valeur de la collection grâce aux prix Cardmarket

---

Projet non officiel, réalisé dans un but d'apprentissage. Pokémon et les cartes Pokémon sont des marques de Nintendo, Creatures et GAME FREAK.