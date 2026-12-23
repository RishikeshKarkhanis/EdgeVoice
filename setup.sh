#!/usr/bin/env bash

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

cd "$ROOT"

echo "======================================"
echo "        EdgeVoice Setup Installer"
echo "======================================"

if [[ "$(uname -s)" != "Darwin" ]]; then
    echo "This installer is intended for macOS."
    exit 1
fi

if ! command -v brew >/dev/null 2>&1; then
    echo "Please install Homebrew from https://brew.sh"
    exit 1
fi

echo "[1/6] Installing system dependencies..."

brew install python@3.14 llama.cpp portaudio

PYTHON="$(brew --prefix python@3.14)/bin/python3.14"

echo "[2/6] Setting up Module 1..."

"$PYTHON" -m venv module-1/venv

module-1/venv/bin/python -m pip install \
    -r module-1/requirements.txt

echo "[3/6] Setting up Module 2..."

"$PYTHON" -m venv module-2/backend/venv

module-2/backend/venv/bin/python -m pip install \
    -r module-2/backend/requirements.txt

echo "[4/6] Setting up Module 3..."

"$PYTHON" -m venv module-3/.venv

module-3/.venv/bin/python -m pip install \
    -r module-3/requirements.txt

echo "[5/6] Downloading AI models..."

module-1/venv/bin/python scripts/download_models.py

echo "[6/6] Finalizing installation..."

chmod +x start.sh

mkdir -p logs

echo ""
echo "======================================"
echo "       Installation successful!"
echo "======================================"

echo ""
echo "Enable Microphone and Accessibility permissions"
echo "for your terminal in macOS System Settings."
echo ""
echo "Launch EdgeAI using:"
echo "  ./start.sh --live"
