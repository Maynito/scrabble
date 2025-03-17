import os
import subprocess
import sys

# Get the directory of the current script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Path to the project directory
PROJECT_DIR = os.path.join(os.path.dirname(SCRIPT_DIR), 'scrabble')

VIEW_DIR = os.path.join(PROJECT_DIR, 'View')

# Path to the locales directory
LOCALES_DIR = os.path.join(PROJECT_DIR, 'locales')

# Translation domain
DOMAIN = 'scrabble'

# Generated .pot file
POT_FILE = os.path.join(PROJECT_DIR, f'{DOMAIN}.pot')

def check_tool_installed(tool):
    try:
        subprocess.run([tool, '--version'], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except FileNotFoundError:
        print(f"{tool} is not installed. Please install it.")
        sys.exit(1)

def run_command(command):
    result = subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.decode('utf-8')

def extract_strings():
    command = ['xgettext', '-o', POT_FILE] + [os.path.join(VIEW_DIR, root, file) for root, dirs, files in os.walk(VIEW_DIR) for file in files if file.endswith('.py')]
    run_command(command)

def update_po_files():
    for lang_dir in os.listdir(LOCALES_DIR):
        lang_path = os.path.join(LOCALES_DIR, lang_dir, 'LC_MESSAGES')
        po_file = os.path.join(lang_path, f'{DOMAIN}.po')
        if os.path.isfile(po_file):
            print(f"Updating {po_file}")
            run_command(['msgmerge', '-U', po_file, POT_FILE])
            # Ensure the .po file uses UTF-8 encoding
            with open(po_file, 'r', encoding='utf-8') as file:
                content = file.read()
            content = content.replace('charset=CHARSET', 'charset=UTF-8')
            with open(po_file, 'w', encoding='utf-8') as file:
                file.write(content)

def compile_po_files():
    for lang_dir in os.listdir(LOCALES_DIR):
        lang_path = os.path.join(LOCALES_DIR, lang_dir, 'LC_MESSAGES')
        po_file = os.path.join(lang_path, f'{DOMAIN}.po')
        mo_file = os.path.join(lang_path, f'{DOMAIN}.mo')
        if os.path.isfile(po_file):
            print(f"Compiling {po_file} to {mo_file}")
            run_command(['msgfmt', '-o', mo_file, po_file])

def add_new_language(lang_code):
    lang_dir = os.path.join(LOCALES_DIR, lang_code, 'LC_MESSAGES')
    if not os.path.exists(lang_dir):
        print(f"Creating directory for language {lang_code}")
        os.makedirs(lang_dir)
        po_file = os.path.join(lang_dir, f'{DOMAIN}.po')
        with open(POT_FILE, 'r', encoding='utf-8') as pot_file:
            content = pot_file.read()
        content = content.replace('charset=CHARSET', 'charset=UTF-8')
        with open(po_file, 'w', encoding='utf-8') as new_po_file:
            new_po_file.write(content)
    else:
        print(f"Directory for language {lang_code} already exists")

if __name__ == "__main__":
    # Check if necessary tools are installed
    check_tool_installed('xgettext')
    check_tool_installed('msgmerge')
    check_tool_installed('msgfmt')

    extract_strings()
    update_po_files()
    compile_po_files()

    if len(sys.argv) > 1:
        add_new_language(sys.argv[1])

    if os.path.isfile(POT_FILE):
        print(f"Removing file {POT_FILE}")
        os.remove(POT_FILE)

    print("Localization update completed successfully.")