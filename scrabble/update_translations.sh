#!/bin/bash

# Chemin vers le répertoire du projet
PROJECT_DIR="./scrabble"

# Chemin vers le répertoire des locales
LOCALES_DIR="$PROJECT_DIR/locales"

# Domaine de traduction
DOMAIN="scrabble"

# Fichier .pot généré
POT_FILE="$PROJECT_DIR/$DOMAIN.pot"

# Extraire les chaînes de caractères à traduire
xgettext -o "$POT_FILE" "$PROJECT_DIR"/*.py

# Fonction pour mettre à jour les fichiers .po existants
update_po_files() {
    for lang_dir in "$LOCALES_DIR"/*/LC_MESSAGES; do
        po_file="$lang_dir/$DOMAIN.po"
        if [ -f "$po_file" ]; then
            echo "Mettre à jour $po_file"
            msgmerge -U "$po_file" "$POT_FILE"
            # S'assurer que le fichier .po utilise l'encodage UTF-8
            sed -i 's/charset=CHARSET/charset=UTF-8/' "$po_file"
        fi
    done
}

# Fonction pour compiler les fichiers .po en .mo
compile_po_files() {
    for lang_dir in "$LOCALES_DIR"/*/LC_MESSAGES; do
        po_file="$lang_dir/$DOMAIN.po"
        mo_file="$lang_dir/$DOMAIN.mo"
        if [ -f "$po_file" ]; then
            echo "Compiler $po_file en $mo_file"
            msgfmt -o "$mo_file" "$po_file"
        fi
    done
}

# Fonction pour ajouter une nouvelle langue
add_new_language() {
    local lang_code=$1
    local lang_dir="$LOCALES_DIR/$lang_code/LC_MESSAGES"

    if [ ! -d "$lang_dir" ]; then
        echo "Créer le répertoire pour la langue $lang_code"
        mkdir -p "$lang_dir"
        cp "$POT_FILE" "$lang_dir/$DOMAIN.po"
        # S'assurer que le nouveau fichier .po utilise l'encodage UTF-8
        sed -i 's/charset=CHARSET/charset=UTF-8/' "$lang_dir/$DOMAIN.po"
    else
        echo "Le répertoire pour la langue $lang_code existe déjà"
    fi
}

# Mettre à jour les fichiers .po existants
update_po_files

# Compiler les fichiers .po en .mo
compile_po_files

# Ajouter une nouvelle langue si spécifiée
if [ "$1" ]; then
    add_new_language "$1"
fi

# Supprimer le fichier .pot
if [ -f "$POT_FILE" ]; then
    echo "Supprimer le fichier $POT_FILE"
    rm "$POT_FILE"
fi
