set -e
for script in screens extras auto_shots; do ../.venv/bin/python "$script.py"; done
