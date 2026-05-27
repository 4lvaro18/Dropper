import urllib.request
import os

def check_cloud():
    url = "http://169.254.169.254/metadata/instance?api-version=2021-02-01"
    try:
        urllib.request.urlopen(url, timeout=1)
        print("Detectado entorno Cloud!")
        return True
    except:
        return False

def check_cpu():
    try:
        with open('/proc/cpuinfo', 'r') as f:
            cpu_info = f.read()
        if "GenuineIntel" in cpu_info or "AuthenticAMD" in cpu_info:
            return False
        else:
            print("Arquitectura sospechosa")
            return True
    except:
        print("Error al leer. Fail-safe...")
        return True


def check_qemu_agent():
    try:
        for pid_dir in os.listdir('/proc'):
            if pid_dir.isdigit():
                try:
                    with open(f'/proc/{pid_dir}/comm', 'r') as f:
                        nombre_proceso = f.read().strip()
                    if "qemu-guest-agent" in nombre_proceso:
                        print("qemu-guest-agent detectado en ejecución.")
                        return True
                except:
                    continue
        return False

    except:
        return False


def is_vm():
    print("Comprobando entorno...")

    if check_cloud():
        return True

    if check_cpu():
        return True

    if check_qemu_agent():
        return True

    print("Entorno aparentemente limpio")
    return False


if __name__ == "__main__":
    resultado = is_vm()
    print(f"Resultado -> {resultado}")