#!/bin/bash
set -e

# Dynamic worker calculation: 2 * CPU + 1
# Default fallback if dynamic calculation fails
CORES=$(nproc)
WORKERS=$(( CORES * 2 + 1 ))

if [ -z "$WORKERS" ] || [ "$WORKERS" -lt 1 ]; then
    WORKERS=3
fi

echo "Starting application with $WORKERS workers (Cores: $CORES)"

# Run Gunicorn with Uvicorn workers
exec gunicorn app.main:app \
    --workers $WORKERS \
    --worker-class uvicorn.workers.UvicornWorker \
    --bind 0.0.0.0:8000 \
    --access-logfile - \
    --error-logfile -
