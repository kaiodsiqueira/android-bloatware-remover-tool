import time
import shutil
import subprocess
from colorama import Fore, Back, Style, init

# Initialize colorama (especially for Windows compatibility)
init(autoreset=True)


def is_adb_installed():
    return shutil.which('adb') is not None


def get_device_applications():
    result = subprocess.run(
        ["adb", "shell", "pm", "list", "packages", "-3"], capture_output=True, text=True)

    if result.returncode != 0:
        print("Error running adb:", result.stderr)
        return []

    # Clean and format the output
    packages = [line.replace("package:", "").strip()
                for line in result.stdout.splitlines()]
    return packages


def uninstall(app):
    result = subprocess.run(
        ["adb", "uninstall", app], capture_output=True, text=True)

    if result.returncode != 0:
        print("Error running adb:", result.stderr)
        return False

    return len([line for line in result.stdout.splitlines() if ("Failure" in line)]) == 0


def start_app(app):
    result = subprocess.run(
        ["adb", "shell", "monkey", "-p", app, "1"], capture_output=True, text=True)

    if result.returncode != 0:
        print("Error running adb:", result.stderr)
        return False

    return True


def ask_app_action(prompt):
    while True:
        # Use input() to get user response, and .lower() to handle case variations
        response = input(prompt).lower().strip()

        if response in ['a', 'abrir']:
            return 'abrir'
        elif response in ['m', 'manter']:
            return 'manter'
        elif response in ['d', 'deletar']:
            return 'deletar'
        else:
            print("Escolha: (a)brir, (m)anter ou (d)eletar")


def handle_app(app):
    user_action = ask_app_action(
        f"[app] {Fore.YELLOW}{app}{Style.RESET_ALL}\n(a)brir, (m)anter ou (d)eletar\n")

    match user_action:
        case 'abrir':
            start_app(app)
            handle_app(app)

        case 'deletar':
            print(f"{Fore.YELLOW}[AGUARDE] Deletando aplicativo: {app}...")

            if uninstall(app):
                print(f"{Fore.GREEN}[FEITO] Aplicativo deletado: {app}!")


def make_sure_daemon_is_running():
    result = subprocess.run(["adb", "devices"], capture_output=True, text=True)

    if "daemon started successfully" in result.stderr:
        print(f"{Fore.GREEN}[SUCESSO] O Daemon do ADB foi iniciado!")
    elif "List of devices attached" in result.stdout:
        print(f"{Fore.GREEN}[SUCESSO] O Daemon do ADB já estava aberto!")
    else:
        print(f"{Fore.RED}[ERRO] O Daemon do ADB não pode ser iniciado.", result.stdout)

        input()
        exit(1)

def get_connected_devices_count():
    result = subprocess.run(["adb", "devices"], capture_output=True, text=True)

    device_count = 0
    
    for i, line in enumerate(result.stdout.splitlines()):
        if "device" in line and i != 0:
            device_count += 1

    return device_count


if __name__ == "__main__":  
    print(f"{Fore.YELLOW}[AGUARDE] Verificando instalação do ADB...{Style.RESET_ALL}")

    if not is_adb_installed():
        print(f"{Fore.RED}[ERRO] O ADB não está instalado. https://developer.android.com/tools/releases/platform-tools?hl=pt-br{Style.RESET_ALL}")
        exit(1)

    print(f"{Fore.GREEN}[SUCESSO] O ADB está instalado!{Style.RESET_ALL}")

    # verify adb's daemon
    make_sure_daemon_is_running()

    if get_connected_devices_count() == 0:
        print(f"{Fore.YELLOW}[ESPERANDO] Nenhum aparelho detectado, ative o modo desenvolvedor e depois a depuração USB no dispositivo e o conecte via cabo com este computador!")

    # wait until there's at least one device connected
    while get_connected_devices_count() == 0:
        time.sleep(1)

    # reading file containing safe apps
    with open('listabranca.txt', 'r') as file:
        knownApps = [line.strip() for line in file]

    for app in get_device_applications():
        # app is unknown if it doesn`t start with any known android package url like: com.gov.br.
        isAppUnknown = len(
            [known for known in knownApps if app.startswith(known)]) == 0

        if isAppUnknown:
            handle_app(app)

    input(f"{Fore.YELLOW}[FEITO] Fim dos aplicativos. Pressione `Enter` para finalizar a script")
