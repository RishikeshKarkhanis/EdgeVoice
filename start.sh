#!/usr/bin/env bash

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

MODULE1="$ROOT/module-1"
MODULE2="$ROOT/module-2"
MODULE3="$ROOT/module-3"

MODEL="$MODULE2/models/model.gguf"
LOG_DIR="$ROOT/logs"

LLAMA_PID=""
MODULE2_PID=""
MODULE3_PID=""

mkdir -p "$LOG_DIR"

# -------------------------------
# Automatic shutdown
# -------------------------------

cleanup() {
    echo ""
    echo "Shutting down EdgeAI..."

    for pid in "$MODULE3_PID" "$MODULE2_PID" "$LLAMA_PID"; do
        if [ -n "$pid" ]; then
            kill "$pid" 2>/dev/null || true
        fi
    done

    wait 2>/dev/null || true

    echo "EdgeAI stopped."
}

trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

# -------------------------------
# Utility functions
# -------------------------------

check_port() {
    local port="$1"

    if lsof -nP -iTCP:"$port" -sTCP:LISTEN >/dev/null 2>&1; then
        echo "ERROR: Port $port is already in use."
        exit 1
    fi
}

wait_for_server() {
    local name="$1"
    local url="$2"
    local pid="$3"
    local logfile="$4"

    echo "Waiting for $name..."

    for ((i = 0; i < 180; i++)); do
        if ! kill -0 "$pid" 2>/dev/null; then
            echo "ERROR: $name stopped unexpectedly."
            tail -n 20 "$logfile"
            exit 1
        fi

        if curl -fsS --max-time 2 "$url" >/dev/null 2>&1; then
            echo "$name is ready."
            return 0
        fi

        sleep 1
    done

    echo "ERROR: $name startup timed out."
    tail -n 20 "$logfile"
    exit 1
}

# -------------------------------
# Preflight checks
# -------------------------------

echo "======================================"
echo "       EdgeAI Voice Assistant"
echo "======================================"

command -v llama-server >/dev/null || {
    echo "ERROR: llama-server not found."
    exit 1
}

if [ ! -f "$MODEL" ]; then
    echo "ERROR: LLM model not found: $MODEL"
    exit 1
fi

for executable in \
    "$MODULE1/venv/bin/python" \
    "$MODULE2/backend/venv/bin/python" \
    "$MODULE3/.venv/bin/python"; do
    if [ ! -x "$executable" ]; then
        echo "ERROR: Python executable missing: $executable"
        exit 1
    fi
done

check_port 8080
check_port 8000
check_port 8001

# -------------------------------
# Start llama.cpp
# -------------------------------

echo "[1/4] Starting llama.cpp..."

llama-server \
    -m "$MODEL" \
    -c 2048 \
    --host 127.0.0.1 \
    --port 8080 \
    >"$LOG_DIR/llama.log" 2>&1 &

LLAMA_PID=$!

wait_for_server \
    "llama.cpp" \
    "http://127.0.0.1:8080/health" \
    "$LLAMA_PID" \
    "$LOG_DIR/llama.log"

# -------------------------------
# Start Module 2
# -------------------------------

echo "[2/4] Starting Module 2..."

cd "$MODULE2/backend"

./venv/bin/python -m uvicorn main:app \
    --host 127.0.0.1 \
    --port 8000 \
    >"$LOG_DIR/module2.log" 2>&1 &

MODULE2_PID=$!

wait_for_server \
    "Module 2" \
    "http://127.0.0.1:8000/openapi.json" \
    "$MODULE2_PID" \
    "$LOG_DIR/module2.log"

# -------------------------------
# Start Module 3
# -------------------------------

echo "[3/4] Starting Module 3..."

cd "$MODULE3"

./.venv/bin/python -m uvicorn api:app \
    --host 127.0.0.1 \
    --port 8001 \
    >"$LOG_DIR/module3.log" 2>&1 &

MODULE3_PID=$!

wait_for_server \
    "Module 3" \
    "http://127.0.0.1:8001/health" \
    "$MODULE3_PID" \
    "$LOG_DIR/module3.log"

# -------------------------------
# Start Module 1
# -------------------------------

echo "[4/4] Starting Module 1..."
echo ""
echo "All backend services are online."
echo "Press Ctrl+C to stop EdgeAI."
echo ""

cd "$MODULE1"

./venv/bin/python main.py "$@"
