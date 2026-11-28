import os
import sys

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_DIR = os.path.join(ROOT_DIR, "Config")

for path in (ROOT_DIR, CONFIG_DIR):
    if os.path.isdir(path) and path not in sys.path:
        sys.path.insert(0, path)

from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)