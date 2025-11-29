#!/bin/bash

echo "========================================"
echo "  Interactive Job Offer Monitor"
echo "  Opens Claude Code for each new image"
echo "========================================"
echo ""

cd "$(dirname "$0")"

# Auto-setup: Check if venv exists, create if not
if [ ! -d "venv" ]; then
    echo ""
    echo "[SETUP] Virtual environment not found"
    echo "[SETUP] Creating virtual environment..."
    python -m venv venv

    if [ $? -eq 0 ]; then
        echo "[SUCCESS] Virtual environment created"

        # Install dependencies
        if [ -f "requirements.txt" ]; then
            echo "[SETUP] Installing dependencies..."
            ./venv/Scripts/pip install -r requirements.txt > /dev/null 2>&1

            if [ $? -eq 0 ]; then
                echo "[SUCCESS] Dependencies installed"
            else
                echo "[WARNING] Some dependencies may have failed to install"
            fi
        fi
    else
        echo "[ERROR] Failed to create virtual environment"
        echo "Make sure Python 3 is installed and try again"
        exit 1
    fi
    echo ""
fi

# Ask for directory to monitor
echo "¿Qué directorio quieres monitorear?"
echo "Presiona Enter para usar el directorio padre actual: $(dirname "$(pwd)")"
echo -n "Ruta del directorio: "
read -r WATCH_DIR

# If empty, use parent directory
if [ -z "$WATCH_DIR" ]; then
    WATCH_DIR="$(dirname "$(pwd)")"
    echo "Usando directorio por defecto: $WATCH_DIR"
else
    # Expand ~ to home directory if present
    WATCH_DIR="${WATCH_DIR/#\~/$HOME}"
    # Convert to absolute path
    WATCH_DIR="$(cd "$WATCH_DIR" 2>/dev/null && pwd)"
    if [ $? -ne 0 ]; then
        echo "Error: El directorio no existe o no es accesible"
        exit 1
    fi
    echo "Monitoreando: $WATCH_DIR"
fi

echo ""

# Pass the directory as argument
python src/monitor_interactive.py "$WATCH_DIR"
