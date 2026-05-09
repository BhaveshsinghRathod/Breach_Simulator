# src/engine.py
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import json
import os

app = FastAPI(title="Breach Simulator Engine")

# Load the secret state machine graph
GRAPH_PATH = os.path.join(os.path.dirname(__file__), "scenarios.json")
with open(GRAPH_PATH, "r") as f:
    SCENARIOS = json.load(f)

# Mount the frontend
app.mount("/static", StaticFiles(directory=os.path.join(os.path.dirname(__file__), "static")), name="static")

@app.get("/")
async def serve_frontend():
    return FileResponse(os.path.join(os.path.dirname(__file__), "static", "index.html"))

@app.get("/api/node/{node_id}")
async def get_node(node_id: str):
    """Fetches a specific node. The frontend only gets one step at a time."""
    if node_id not in SCENARIOS:
        raise HTTPException(status_code=404, detail="Node not found in DAG.")
    
    node_data = SCENARIOS[node_id]
    return {
        "id": node_id,
        "text": node_data["text"],
        "containment": node_data["containment"],
        "impact": node_data["impact"],
        "choices": [{"text": c["text"], "next": c["next"]} for c in node_data.get("choices", [])]
    }

@app.post("/api/action/{current_node}/{next_node}")
async def validate_move(current_node: str, next_node: str):
    """AppSec Validation: Ensures the user isn't cheating by skipping nodes."""
    if current_node not in SCENARIOS:
        raise HTTPException(status_code=400, detail="Invalid current state.")
    
    allowed_moves = [choice["next"] for choice in SCENARIOS[current_node].get("choices", [])]
    if next_node not in allowed_moves:
        raise HTTPException(status_code=403, detail="SECURITY VIOLATION: Invalid state transition attempted.")
    
    return await get_node(next_node)