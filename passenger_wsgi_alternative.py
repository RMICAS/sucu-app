import os
import sys

# Try multiple Python interpreter paths
python_paths = [
    "/opt/alt/python39/bin/python",
    "/opt/alt/python39/bin/python3", 
    "/usr/bin/python3",
    "/usr/bin/python",
    "/opt/python39/bin/python",
    "/opt/python39/bin/python3"
]

# Find the first available Python interpreter
INTERP = None
for path in python_paths:
    if os.path.exists(path):
        INTERP = path
        break

if INTERP and sys.executable != INTERP:
    os.execl(INTERP, INTERP, *sys.argv)

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(__file__))

# Import the Flask app
from app import app as application

# For debugging (optional)
if __name__ == "__main__":
    application.run() 