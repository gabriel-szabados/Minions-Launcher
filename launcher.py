import os
import json
import subprocess
import minecraft_launcher_lib

CONFIG_FILE = "config.json"
SHARED_DATA_DIR = os.path.join(os.getcwd(), "minecraft_data")
INSTANCES_DIR = os.path.join(os.getcwd(), "instances")


def load_config():
    if not os.path.exists(CONFIG_FILE):
        save_config({"username": "Player"})

    with open(CONFIG_FILE, "r") as f:
        return json.load(f)


def save_config(data):
    with open(CONFIG_FILE, "w") as f:
        json.dump(data, f, indent=4)


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def get_installed_versions():
    if not os.path.exists(INSTANCES_DIR):
        os.makedirs(INSTANCES_DIR)
        return []

    versions = []
    for folder in os.listdir(INSTANCES_DIR):
        if os.path.isdir(os.path.join(INSTANCES_DIR, folder)):
            versions.append(folder)

    return sorted(versions)


def install_version():
    clear()

    version = input("Versão para instalar (ex: 1.8.9): ").strip()
    if not version:
        return

    instance_dir = os.path.join(INSTANCES_DIR, version)
    os.makedirs(instance_dir, exist_ok=True)

    print(f"\nBaixando componentes base da {version}...")
    print(f"Arquivos compartilhados: {SHARED_DATA_DIR}")
    print(f"Diretório da instância: {instance_dir}\n")

    try:
        minecraft_launcher_lib.install.install_minecraft_version(
            version,
            SHARED_DATA_DIR 
        )
        print("\nDownload concluído com sucesso!")

    except Exception as e:
        print(f"Erro ao instalar: {e}")

    input("\nENTER para voltar...")


def settings():
    clear()
    config = load_config()

    print("=== Configurações ===\n")
    print(f"Nome atual: {config['username']}")

    username = input("\nNovo nome: ").strip()
    if username:
        config["username"] = username
        save_config(config)
        print("\nNome salvo!")

    input("\nENTER para voltar...")


def launch_game(version):
    clear()
    config = load_config()

    instance_dir = os.path.join(INSTANCES_DIR, version)

    print(f"Iniciando {version} de forma limpa...\n")

    options = {
        "username": config["username"],
        "uuid": "",
        "token": "",
        "gameDirectory": instance_dir
    }

    command = minecraft_launcher_lib.command.get_minecraft_command(
        version,
        SHARED_DATA_DIR,
        options
    )

    subprocess.Popen(command)
    print("Minecraft aberto! Verifique sua pasta em 'instances'.")
    input("\nENTER para voltar...")


# --- Loop Principal ---
while True:
    clear()
    config = load_config()

    print("=== Minions Launcher ===")
    print(f"Usuário: {config['username']}\n")

    print("c. Configurações")
    print("i. Instalar Nova Instância")
    print("-" * 30)

    versions = get_installed_versions()
    start = 1

    if versions:
        print("Instâncias disponíveis:")
        for i, version in enumerate(versions):
            print(f"  {start+i}. Minecraft {version}")
    else:
        print("  (Nenhuma instância instalada ainda)")

    print("-" * 30)
    print("x. Sair")

    choice = input("\nEscolha: ")

    if choice == "c":
        settings()
    elif choice == "i":
        install_version()
    elif choice == "x":
        break
    else:
        try:
            idx = int(choice) - start
            if 0 <= idx < len(versions):
                launch_game(versions[idx])
        except ValueError:
            pass