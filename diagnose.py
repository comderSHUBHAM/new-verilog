# diagnose.py
import os
import sys

print("Python version:", sys.version)
print("\nChecking project structure...")
print("-" * 40)

# Check current directory
print(f"Current directory: {os.getcwd()}")
print("-" * 40)

# Check directories
dirs_to_check = ['cli', 'core', 'gui', 'tests', 'templates', 'docs']
for dir_name in dirs_to_check:
    if os.path.exists(dir_name):
        print(f"✓ {dir_name}/ exists")
        # List files in directory
        files = os.listdir(dir_name)
        for file in files:
            if file.endswith('.py'):
                print(f"  - {file}")
    else:
        print(f"✗ {dir_name}/ missing")

print("-" * 40)

# Check if main files exist
main_files = [
    'app.py',
    'cli/enhanced_cli_app.py',
    'core/verilog_predictor.py',
    'gui/verilog_copilot_gui.py'
]

print("\nChecking main files:")
for file in main_files:
    if os.path.exists(file):
        print(f"✓ {file} exists")
    else:
        print(f"✗ {file} missing")

print("-" * 40)

# Try imports
print("\nTesting imports...")
try:
    import cli.enhanced_cli_app
    print("✓ CLI module found")
    if hasattr(cli.enhanced_cli_app, 'main'):
        print("  ✓ main function exists")
    else:
        print("  ✗ main function missing")
except ImportError as e:
    print(f"✗ CLI import failed: {e}")

try:
    import core.verilog_predictor
    print("✓ Core predictor module found")
except ImportError as e:
    print(f"✗ Core predictor import failed: {e}")

try:
    import gui.verilog_copilot_gui
    print("✓ GUI module found")
    if hasattr(gui.verilog_copilot_gui, 'main'):
        print("  ✓ main function exists")
    else:
        print("  ✗ main function missing")
except ImportError as e:
    print(f"✗ GUI import failed: {e}")

print("\nDiagnostic complete!")