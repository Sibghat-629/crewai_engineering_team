import sys
import os
import time
from dotenv import load_dotenv

# Add src to sys.path
# Get project root (d:\engineering_team) from runner location (d:\engineering_team\missions\step_by_step)
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(os.path.join(ROOT_DIR, "src"))

load_dotenv()

from engineering_team.crew import EngineeringTeam

def step_by_step_run(requirements, module_name, class_name):
    inputs = {
        'requirements': requirements,
        'module_name': module_name,
        'class_name': class_name
    }
    
    print("\n" + "="*80)
    print("🚀 MISSION: MULTI-STAGE ENGINEERING SQUAD KICKOFF")
    print(f"🎯 Objective: {requirements[:60]}...")
    print("="*80 + "\n")
    
    crew_obj = EngineeringTeam()
    
    # Execution Log
    print("📝 STAGE 1: PRODUCT DISCOVERY (Product Manager)")
    print("📝 STAGE 2: TECHNICAL DESIGN (Architect)")
    print("💻 STAGE 3: BACKEND DEVELOPMENT (FastAPI Dev)")
    print("🎨 STAGE 4: UI DESIGN (Frontend Expert)")
    print("🔍 STAGE 5: QUALITY ASSURANCE (QA Lead)")
    print("🧪 STAGE 6: STRESS TESTING (Test Engineer)")
    print("📄 STAGE 7: DOCUMENTATION (Technical Writer)")
    print("\n" + "-"*40)
    print("Initializing AI Squad Execution...")
    print("-"*40 + "\n")
    
    # Run the crew
    result = crew_obj.crew().kickoff(inputs=inputs)
    
    print("\n" + "="*80)
    print("✅ MISSION COMPLETE: Project artifacts generated in 'output/' directory")
    print("="*80 + "\n")
    return result

if __name__ == "__main__":
    req = "A modern cryptocurrency portfolio tracker with real-time price mockups and multi-currency support."
    step_by_step_run(req, "crypto_tracker.py", "CryptoPortfolio")
