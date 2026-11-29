#!/usr/bin/env bash
set -e

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$ROOT_DIR/backend"
FRONTEND_DIR="$ROOT_DIR/frontend"

echo "================================================================"
echo "  ROBOTICS LAB (MAADI) - LOCAL FULL-STACK LAUNCHER"
echo "================================================================"

# 1. Locate a genuinely working Python executable (skipping dead Windows Store stubs)
PYTHON_CMD=""
for candidate in \
  "/c/Users/$USERNAME/AppData/Local/Python/bin/python.exe" \
  "python" \
  "python3" \
  "py"; do
  if "$candidate" --version >/dev/null 2>&1; then
    PYTHON_CMD="$candidate"
    break
  fi
done

if [ -z "$PYTHON_CMD" ]; then
  echo "[WARNING] Python was not found. Starting Frontend in standalone preview mode..."
else
  echo "[1/4] Setting up Wagtail CMS Backend using: $PYTHON_CMD"
  cd "$BACKEND_DIR"

  if [ ! -d ".venv" ]; then
    echo "      Creating Python virtual environment (.venv)..."
    "$PYTHON_CMD" -m venv .venv
  fi

  if [ -f ".venv/Scripts/activate" ]; then
    source ".venv/Scripts/activate"
  elif [ -f ".venv/bin/activate" ]; then
    source ".venv/bin/activate"
  fi

  echo "      Installing local Python dependencies..."
  python -m pip install --upgrade pip -q
  python -m pip install -r requirements-local.txt -q

  export DJANGO_SETTINGS_MODULE=robotics_lab.settings.dev

  echo "      Running migrations & seeding Maadi lab content..."
  python manage.py makemigrations home --no-input
  python manage.py migrate --no-input
  python manage.py seed_robotics_lab

  echo "[2/4] Starting Wagtail CMS Backend at http://127.0.0.1:8000 ..."
  python manage.py runserver 127.0.0.1:8000 &
  BACKEND_PID=$!

  cleanup() {
    echo ""
    echo "Stopping Wagtail Backend (PID $BACKEND_PID)..."
    kill "$BACKEND_PID" 2>/dev/null || true
  }
  trap cleanup EXIT INT TERM
fi

# 3. Setup & Start Frontend
echo "[3/4] Setting up Astro SSR Frontend in /frontend..."
cd "$FRONTEND_DIR"

if [ ! -d "node_modules" ]; then
  echo "      Installing Node.js dependencies (npm install)..."
  npm install
fi

export PUBLIC_API_URL="http://127.0.0.1:8000"
export PUBLIC_SITE_URL="http://localhost:4321"

echo ""
echo "================================================================"
echo "  READY! Local URLs:"
echo "  -> Frontend Website : http://localhost:4321"
echo "  -> Wagtail CMS Admin: http://127.0.0.1:8000/admin/"
echo "     (Default Login   : admin / admin1234)"
echo "  -> Wagtail API v2   : http://127.0.0.1:8000/api/v2/pages/"
echo "================================================================"
echo ""

# 4. Open browser tabs automatically
(
  sleep 3
  if command -v cmd.exe >/dev/null 2>&1; then
    cmd.exe /c start "" "http://localhost:4321"
    cmd.exe /c start "" "http://127.0.0.1:8000/admin/"
  elif command -v xdg-open >/dev/null 2>&1; then
    xdg-open "http://localhost:4321"
    xdg-open "http://127.0.0.1:8000/admin/"
  elif command -v open >/dev/null 2>&1; then
    open "http://localhost:4321"
    open "http://127.0.0.1:8000/admin/"
  fi
) &

echo "[4/4] Starting Astro SSR Dev Server on http://localhost:4321 ..."
npm run dev -- --port 4321
