"""
Verilog Copilot - Main Application Entry Point
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    """Main entry point for Verilog Copilot"""
    
    print("\n" + "="*60)
    print("🚀 VERILOG COPILOT - AI-Powered HDL Assistant")
    print("="*60)
    
    if len(sys.argv) > 1:
        if sys.argv[1] == '--gui':
            print("Starting GUI mode...")
            try:
                from gui.verilog_copilot_gui import main as gui_main
                gui_main()
            except ImportError as e:
                print(f"Error loading GUI: {e}")
                print("Make sure verilog_copilot_gui.py is in the gui folder")
        elif sys.argv[1] == '--cli':
            print("Starting enhanced CLI mode...")
            try:
                from cli.enhanced_cli_app import main as cli_main
                cli_main()
            except ImportError as e:
                print(f"Error loading CLI: {e}")
                print("Make sure enhanced_cli_app.py is in the cli folder")
        else:
            show_help()
    else:
        # Default to interactive CLI
        print("Starting interactive mode...")
        print("Type ':help' for commands")
        try:
            from cli.enhanced_cli_app import main as cli_main
            cli_main()
        except ImportError as e:
            print(f"Error: {e}")
            print("\nFalling back to simple interactive mode...")
            simple_interactive_mode()

def show_help():
    """Show help information"""
    print("\nUsage:")
    print("  python app.py              # Start interactive CLI mode")
    print("  python app.py --gui        # Start GUI application")
    print("  python app.py --cli        # Start enhanced CLI mode")

def simple_interactive_mode():
    """Simple fallback interactive mode"""
    print("\nSimple Verilog Helper (Fallback Mode)")
    print("Commands: quit, help")
    
    while True:
        try:
            user_input = input("\nverilog> ")
            if user_input.lower() in ['quit', 'exit']:
                break
            elif user_input.lower() == 'help':
                print("This is a simple fallback mode.")
                print("The full features require all modules to be properly installed.")
            else:
                print(f"You typed: {user_input}")
        except KeyboardInterrupt:
            print("\nUse 'quit' to exit")
        exce