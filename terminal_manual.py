import sys
import os
from dotenv import load_dotenv

# Add src to sys.path to ensure we can import our modules
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(ROOT_DIR, "src"))

load_dotenv()

try:
    from engineering_team.crew import EngineeringTeam
except ImportError:
    print("❌ Error: Could not find 'engineering_team' package. Make sure you are in the project root.")
    sys.exit(1)

def manual_terminal_run():
    print("\n" + "╔" + "═"*60 + "╗")
    print("║" + " "*17 + "AI ENGINEERING SQUAD: TERMINAL v2" + " "*12 + "║")
    print("╚" + "═"*60 + "╝")
    
    print("\n💡 SETUP")
    req = input("   → What do you want to build? ")
    mod = input("   → Python module name (e.g. engine.py): ") or "engine.py"
    cls = input("   → Main class name (e.g. CoreEngine): ") or "CoreEngine"
    
    inputs = {
        'requirements': req,
        'module_name': mod,
        'class_name': cls
    }
    
    print("\n" + "-"*60)
    print("🔄 PRESS ENTER TO ACTIVATE THE AI SQUAD...")
    input()
    print("-"*60)
    print("🚀 SQUAD DEPLOYED! Watch the internal thoughts below:")
    print("-"*60 + "\n")
    
    try:
        # We use the crew kickoff. It is already set up to be verbose.
        EngineeringTeam().crew().kickoff(inputs=inputs)
        
        print("\n" + "="*60)
        print("✅ MISSION COMPLETE: Check the 'output/' folder for results.")
        print("="*80 + "\n")
    except Exception as e:
        print(f"\n❌ CRITICAL FAILURE: {str(e)}")

if __name__ == "__main__":
    manual_terminal_run()
