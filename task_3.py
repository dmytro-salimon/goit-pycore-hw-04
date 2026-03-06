import sys
from pathlib import Path
from colorama import init, Fore

init(autoreset=True)

def print_directory_tree(path: Path, indent: str = ""):
    if not path.exists():
        print(Fore.RED + "Вказаний шлях не існує.")
        return
    if not path.is_dir():
        print(Fore.RED + "Вказаний шлях не є директорією.")
        return

    print(indent + Fore.BLUE + path.name + "/")
    
    try:
        for item in sorted(path.iterdir()):
            if item.is_dir():
                print_directory_tree(item, indent + "    ")
            else:
                print(indent + "    " + Fore.GREEN + item.name)
    except PermissionError:
        print(indent + "    " + Fore.RED + "Доступ заборонено")

if len(sys.argv) > 1:
    dir_path = Path(sys.argv[1])
    print_directory_tree(dir_path)
else:
    print(Fore.RED + "Будь ласка, передайте шлях до директорії як аргумент.")