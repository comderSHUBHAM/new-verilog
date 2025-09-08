# cli/enhanced_cli_app.py
"""
Enhanced CLI app for Verilog Copilot
"""

import sys
import os

# Add parent directory to path to import from core
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class EnhancedVerilogCLI:
    def __init__(self):
        try:
            from core.verilog_predictor import VerilogRealTimePredictor
            self.predictor = VerilogRealTimePredictor()
        except ImportError:
            print("Warning: Predictor module not available")
            self.predictor = None
    
    def interactive_mode(self):
        """Interactive mode for real-time coding"""
        print("\n" + "="*60)
        print("🚀 VERILOG COPILOT - Interactive Mode")
        print("="*60)
        print("\nCommands:")
        print("  :help     - Show this help")
        print("  :quit     - Exit interactive mode")
        print("  :clear    - Clear current code")
        print("\nStart typing Verilog code (e.g., 'module half_adder'):\n")
        
        current_code = []
        
        while True:
            try:
                line_no = len(current_code) + 1
                line = input(f"{line_no:3d} | ")
                
                if line == ':quit' or line == ':exit':
                    print("Goodbye!")
                    break
                elif line == ':help':
                    print("Type Verilog code line by line")
                    print("Use :quit to exit")
                elif line == ':clear':
                    current_code.clear()
                    print("Code cleared!")
                else:
                    current_code.append(line)
                    
                    # If predictor is available, show suggestions
                    if self.predictor and line.strip():
                        full_code = '\n'.join(current_code)
                        prediction = self.predictor.predict_next_line(full_code, len(full_code))
                        if prediction.suggestions and prediction.confidence > 0.5:
                            print(f"     💡 Suggestion: {prediction.suggestions[0][:50]}...")
                    
            except KeyboardInterrupt:
                print("\nUse :quit to exit")
            except EOFError:
                break

def main():
    """Main entry point for enhanced CLI"""
    cli = EnhancedVerilogCLI()
    cli.interactive_mode()

if __name__ == "__main__":
    main()