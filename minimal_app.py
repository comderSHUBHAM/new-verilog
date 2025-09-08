# minimal_app.py
"""
Minimal Verilog Copilot for Testing
"""

def main():
    print("\n" + "="*60)
    print("🚀 VERILOG COPILOT - Minimal Version")
    print("="*60)
    print("\nThis is a minimal test version to verify Python is working.")
    
    while True:
        try:
            user_input = input("\nverilog> ")
            
            if user_input.lower() in ['quit', 'exit']:
                print("Goodbye!")
                break
            elif user_input.lower() == 'help':
                print("Commands: help, quit")
                print("Try typing: module half_adder")
            elif 'module half_adder' in user_input:
                print("💡 Suggestion: (\n    input a,\n    input b,\n    output sum,\n    output carry\n);")
            else:
                print(f"You typed: {user_input}")
                
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()