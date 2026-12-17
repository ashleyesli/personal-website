#!/bin/sh
# Rebuilds the site and opens it at http://localhost:8000 on your own computer.
# Stop it with Ctrl+C.
cd "$(dirname "$0")/.." || exit 1
python3 build.py && python3 tools/check_site.py && echo "Preview: http://localhost:8000" && python3 -m http.server 8000 --directory out
