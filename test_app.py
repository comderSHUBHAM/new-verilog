# test_app.py
print("Starting test app...")

import sys
import os

print(f"Python version: {sys.version}")
print(f"Current directory: {os.getcwd()}")
print(f"Arguments: {sys.argv}")

# Check if folders exist
folders = ['cli', 'core', 'gui']
for folder in folders:
    exists = "✓" if os.path.exists(folder) else "✗"
    print(f"{exists} {folder}/ folder")

# Try to run something simple
print("\n" + "="*60)
print("🚀 VERILOG COPILOT - Test Version")
print("="*60)

user_input = input("\nType something: ")
print(f"You typed: {user_input}")