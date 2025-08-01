import os
import sys

# Add the application directory to the Python path
INTERP = os.path.expanduser("/opt/alt/python39/bin/python")
if sys.executable != INTERP:
    os.execl(INTERP, INTERP, *sys.argv)

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(__file__))

# Import the Flask app
from app import app as application

# For debugging (optional)
if __name__ == "__main__":
    application.run()
