#!/bin/sh
set -eu
if [ "$MOVE_MODE" = "REAL_PARTIAL" ]; then
    python -m move.cli acquire
fi
python -m move.cli process --mode "$MOVE_MODE"
exec uvicorn move.api:app --host 0.0.0.0 --port 8765
