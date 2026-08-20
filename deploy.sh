#!/usr/bin/env bash
# Simula un despliegue: copia los archivos de la aplicación
# a una carpeta "staging" y confirma el resultado.
set -e

echo "🚀 Iniciando despliegue simulado..."

mkdir -p staging
cp inventory.py main.py requirements.txt staging/

echo "📦 Archivos copiados a la carpeta staging/:"
ls -la staging/

echo "✅ Despliegue exitoso"
