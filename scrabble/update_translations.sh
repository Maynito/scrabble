#!/bin/bash

# Path to the project directory
PROJECT_DIR="./scrabble"

# Path to the locales directory
LOCALES_DIR="$PROJECT_DIR/locales"

# Translation domain
DOMAIN="scrabble"

# Generated .pot file
POT_FILE="$PROJECT_DIR/$DOMAIN.pot"

# Extract strings to translate
xgettext -o "$POT_FILE" "$PROJECT_DIR"/*.py

# Function to update existing .po files
update_po_files() {
    for lang_dir in "$LOCALES_DIR"/*/LC_MESSAGES; do
        po_file="$lang_dir/$DOMAIN.po"
        if [ -f "$po_file" ]; then
            echo "Updating $po_file"
            msgmerge -U "$po_file" "$POT_FILE"
            # Ensure the .po file uses UTF-8 encoding
            sed -i 's/charset=CHARSET/charset=UTF-8/' "$po_file"
        fi
    done
}

# Function to compile .po files to .mo
compile_po_files() {
    for lang_dir in "$LOCALES_DIR"/*/LC_MESSAGES; do
        po_file="$lang_dir/$DOMAIN.po"
        mo_file="$lang_dir/$DOMAIN.mo"
        if [ -f "$po_file" ]; then
            echo "Compiling $po_file to $mo_file"
            msgfmt -o "$mo_file" "$po_file"
        fi
    done
}

# Function to add a new language
add_new_language() {
    local lang_code=$1
    local lang_dir="$LOCALES_DIR/$lang_code/LC_MESSAGES"

    if [ ! -d "$lang_dir" ]; then
        echo "Creating directory for language $lang_code"
        mkdir -p "$lang_dir"
        cp "$POT_FILE" "$lang_dir/$DOMAIN.po"
        # Ensure the new .po file uses UTF-8 encoding
        sed -i 's/charset=CHARSET/charset=UTF-8/' "$lang_dir/$DOMAIN.po"
    else
        echo "Directory for language $lang_code already exists"
    fi
}

# Update existing .po files
update_po_files

# Compile .po files to .mo
compile_po_files

# Add a new language if specified
if [ "$1" ]; then
    add_new_language "$1"
fi

# Remove the .pot file
if [ -f "$POT_FILE" ]; then
    echo "Removing file $POT_FILE"
    rm "$POT_FILE"
fi
