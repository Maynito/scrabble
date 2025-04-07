import os
import subprocess
import sys

def check_autopep8_installed():
    try:
        subprocess.run([sys.executable, '-m', 'autopep8', '--version'], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError:
        print("autopep8 is not installed.")
        sys.exit(1)

def apply_autopep8(directory):
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith('.py'):
                file_path = os.path.join(root, file)
                print("Applying autopep8 on {}".format(file_path))
                subprocess.run([sys.executable, '-m', 'autopep8', '--in-place', file_path, "-v", "--max-line-length", "140"], check=True)

if __name__ == "__main__":
    # Get the directory of the current script
    PROJECT_PATH = os.path.dirname(os.path.abspath(__file__))
    # Get the parent directory
    PROJECT_PATH = os.path.dirname(PROJECT_PATH)

    check_autopep8_installed()
    print(f"Applying autopep8 to all Python files in the project at '{PROJECT_PATH}'...")
    apply_autopep8(os.path.join(PROJECT_PATH, 'scrabble'))
    apply_autopep8(os.path.join(PROJECT_PATH, 'tests'))
    print(f"Autopep8 applied successfully to all Python files in the project at '{PROJECT_PATH}'.")
