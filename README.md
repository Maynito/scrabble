![Logo](/scrabble/scrabble/resources/images/logo.png){ width=25%  }


# Projet de Programmation

## M1 Informatique - Projet de Programmation

### Scrabble Python

#### Membres du groupe :

|                                             Photos de Profil                                              |   Noms    | Prénoms |      Rôles       |
| :-------------------------------------------------------------------------------------------------------: | :-------: | :-----: | :--------------: |
|  <a><img src="/scrabble/scrabble/resources/images/kenzo.png" alt="pic" width="65"/></a>  | FARRUGIA  |  Kenzo  |  Maitre de l'IA   |
|  <a><img src="/scrabble/scrabble/resources/images/théo.png" alt="pic" width="65"/></a>   | GRANDSART |  Théo   |  Chef Fullstack |
| <a><img src="/scrabble/scrabble/resources/images/bastien.png" alt="pic" width="65"/></a> |  PREVOT   | Bastien |  Artiste Frontend |
| <a><img src="/scrabble/scrabble/resources/images/maxime.png" alt="pic" width="65"/></a> |  TERRIEN   | Maxime | Manager de sauvegardes|
| <a><img src="/scrabble/scrabble/resources/images/lucas.png" alt="pic" width="65"/></a> |  AUTRET   | Lucas | Superviseur d'initialisation |
| <a><img src="/scrabble/scrabble/resources/images/romain.png" alt="pic" width="65"/></a> |  WACH   | Romain | Gestionnaire d'historique |



Ce dépôt contient trois répertoires importants:

- `scrabble/`: Code source du projet.
- `reports/preliminary`: Rapport préliminaire.
- `reports/final`: Rapport final.

## Dépendances système

- Python 3.7+
- GCC (compilateur C)
- GTK 3.0
- Cairo
- gobject-introspection
- girepository

Pour installer les dépendances système nécessaires, exécutez les commandes suivantes :

### Sur Debian/Ubuntu :
```sh
sudo apt install gcc gobject-introspection libgirepository1.0-dev libcairo2-dev pkg-config python3-dev gir1.2-gtk-3.0
```
Il y a possiblement des problèmes entre les versions de unbuntu sur le package libgirepository1.0-dev ou libgirepository2.0-dev

## Environnement virtuel

Pour créer un environnement virtuel dont vous aurez besoin pour exécuter le projet, exécutez les commandes suivantes :

```sh
sudo apt install python3-venv
```

```sh
python3 -m venv .venv
```

```sh
source .venv/bin/activate
```

Toutes les commandes suivantes doivent être exécutées dans cet environnement virtuel dans le répertoire scrabble accessible via la commande qui suit :

```sh
cd scrabble
```

## Installation

Une fois l'environnement virtuel créé et dans le bon répertoire, vous devez installer les dépendances du projet. Pour cela, exécutez le commande suivante :


```sh
pip install -e ./
```

## Exécution

Après avoir installé les dépendances, vous pouvez exécuter le projet. Pour cela, exécutez la commande suivante :


```sh
scrabble --help
```

## Tests

Pour exécuter les tests, la commande suivante doit être exécutée:

```sh
pytest -v
```



## Documentation

Si vous souhaitez générer la documentation:

```sh
cd docs
```
```sh
make html
```
```sh
open _build/html/index.html
```


