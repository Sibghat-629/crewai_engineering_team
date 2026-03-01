from fastapi import FastAPI, Request, Form, BackgroundTasks
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import os
import sys
import uvicorn
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add src to path
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from engineering_team.crew import EngineeringTeam

app = FastAPI(title="Engineering Team Agent Dashboard")

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")
OUTPUT_DIR = os.path.join(os.path.dirname(BASE_DIR), "output")

# Ensure directories exist
os.makedirs(TEMPLATES_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Templates setup
templates = Jinja2Templates(directory=TEMPLATES_DIR)

# Global status tracker (in-memory simulation)
mission_status = {"current": "idle", "result": None}

def run_crew_logic(inputs: dict):
    global mission_status
    mission_status["current"] = "working"
    try:
        # Run the crew
        result = EngineeringTeam().crew().kickoff(inputs=inputs)
        mission_status["result"] = str(result)
        mission_status["current"] = "completed"
    except Exception as e:
        mission_status["current"] = f"error: {str(e)}"

@app.get("/", response_class=HTMLResponse)
async def get_dashboard(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/run-crew")
async def run_crew(
    background_tasks: BackgroundTasks,
    requirements: str = Form(...),
    module_name: str = Form("app.py"),
    class_name: str = Form("MainApp")
):
    inputs = {
        'requirements': requirements,
        'module_name': module_name,
        'class_name': class_name
    }
    
    # Start the crew in the background
    background_tasks.add_task(run_crew_logic, inputs)
    
    return {"message": "AI Squad has been launched. Monitor the status dots for progress."}

@app.get("/status")
async def get_status():
    return mission_status

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
