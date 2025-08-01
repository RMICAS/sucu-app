#!/usr/bin/env python3
import sys
import os

print("=== Python Path Test ===")
print(f"Current Python executable: {sys.executable}")
print(f"Python version: {sys.version}")
print(f"Current working directory: {os.getcwd()}")

# Test common Python paths
common_paths = [
    "/opt/alt/python39/bin/python",
    "/opt/alt/python39/bin/python3",
    "/usr/bin/python3",
    "/usr/bin/python",
    "/opt/python39/bin/python",
    "/opt/python39/bin/python3"
]

print("\n=== Testing Common Python Paths ===")
for path in common_paths:
    if os.path.exists(path):
        print(f"✓ Found: {path}")
    else:
        print(f"✗ Not found: {path}")

print("\n=== Environment Variables ===")
print(f"PATH: {os.environ.get('PATH', 'Not set')}")
print(f"HOME: {os.environ.get('HOME', 'Not set')}")

# Try to import Flask
try:
    import flask
    print(f"\n✓ Flask imported successfully: {flask.__version__}")
except ImportError as e:
    print(f"\n✗ Flask import failed: {e}") 