# Projet de Programmation

Ce dépôt contient trois répertoires importants:

- `scrabble/`: Code source du projet.
- `reports/preliminary`: Rapport préliminaire.
- `reports/final`: Rapport final.


## Dépendances système

Pour installer les dépendances système nécessaires, exécutez les commandes suivantes :

### Sur Debian/Ubuntu :
```sh
sudo apt install gcc gobject-introspection libgirepository1.0-dev libcairo2-dev pkg-config python3-dev gir1.2-gtk-3.0
```

## Installation
```sh
cd scrabble
```
```sh
python3 -m venv .venv
```
```sh
source .venv/bin/activate
```

```sh
pip install -e ./
```

## Exécution
```sh
cd scrabble
```
```sh
source .venv/bin/activate
```
```sh
python3 scrabble/main.py --help
```

## Documentation
```sh
cd scrabble
```
```sh
cd docs
```
```sh
make html
```
```sh
open _build/html/index.html
```


