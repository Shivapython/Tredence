from fastapi import FastAPI, HTTPException, Depends, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Dict, Any, Optional, List
import asyncio
from datetime import datetime, timedelta
import uuid
import json

from app.auth import verify_token, create_access_token, get_password_hash, verify_password
from app.models import (
    GraphCreate, GraphRun, User, UserCreate, UserLogin, 
    Token, GraphResponse, RunResponse, StateResponse
)
from app.graph_engine import WorkflowEngine
from app.storage import Storage

app = FastAPI(title="AI Workflow Engine", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize storage and engine
storage = Storage()
engine = WorkflowEngine()

# Security
security = HTTPBearer()

# WebSocket connections
active_connections: Dict[str, WebSocket] = {}


async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    """Verify JWT token and return username"""
    token = credentials.credentials
    payload = verify_token(token)
    if payload is None:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    return payload.get("sub")


@app.post("/auth/signup", response_model=Token)
async def signup(user: UserCreate):
    """Register a new user"""
    if await storage.get_user(user.username):
        raise HTTPException(status_code=400, detail="Username already exists")
    
    hashed_password = get_password_hash(user.password)
    await storage.create_user(user.username, user.email, hashed_password)
    
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer", "username": user.username}


@app.post("/auth/login", response_model=Token)
async def login(user: UserLogin):
    """Login user and return JWT token"""
    db_user = await storage.get_user(user.username)
    if not db_user or not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer", "username": user.username}


@app.post("/graph/create", response_model=GraphResponse)
async def create_graph(graph: GraphCreate, username: str = Depends(get_current_user)):
    """Create a new workflow graph"""
    graph_id = str(uuid.uuid4())
    await storage.save_graph(graph_id, graph.dict(), username)
    return {"graph_id": graph_id, "message": "Graph created successfully"}


@app.delete("/graph/{graph_id}")
async def delete_graph(graph_id: str, username: str = Depends(get_current_user)):
    """Delete a workflow graph"""
    graph = await storage.get_graph(graph_id)
    if not graph:
        raise HTTPException(status_code=404, detail="Graph not found")
    if graph["owner"] != username:
        raise HTTPException(status_code=403, detail="Not authorized to delete this graph")

    await storage.delete_graph(graph_id)
    return {"message": "Graph deleted successfully"}


@app.post("/graph/run", response_model=RunResponse)
async def run_graph(run_request: GraphRun, username: str = Depends(get_current_user)):
    """Execute a workflow graph"""
    graph = await storage.get_graph(run_request.graph_id)
    if not graph:
        raise HTTPException(status_code=404, detail="Graph not found")
    
    if graph["owner"] != username:
        raise HTTPException(status_code=403, detail="Not authorized to run this graph")
    
    run_id = str(uuid.uuid4())
    
    # Initialize state
    await storage.save_state(run_id, run_request.initial_state, "running")
    
    # Run workflow asynchronously
    asyncio.create_task(execute_workflow(run_id, graph["data"], run_request.initial_state))
    
    return {
        "run_id": run_id,
        "status": "running",
        "message": "Workflow execution started"
    }


async def execute_workflow(run_id: str, graph_data: Dict, initial_state: Dict):
    """Execute workflow and update state"""
    try:
        # Send updates via WebSocket if connected
        async def progress_callback(step: str, state: Dict):
            if run_id in active_connections:
                try:
                    await active_connections[run_id].send_json({
                        "type": "progress",
                        "step": step,
                        "state": state,
                        "timestamp": datetime.utcnow().isoformat()
                    })
                except:
                    pass
            await storage.add_log(run_id, step, state)
        
        final_state = await engine.execute(graph_data, initial_state, progress_callback)
        await storage.save_state(run_id, final_state, "completed")
        
        # Send completion via WebSocket
        if run_id in active_connections:
            try:
                await active_connections[run_id].send_json({
                    "type": "completed",
                    "state": final_state,
                    "timestamp": datetime.utcnow().isoformat()
                })
            except:
                pass
    except Exception as e:
        await storage.save_state(run_id, {"error": str(e)}, "failed")
        if run_id in active_connections:
            try:
                await active_connections[run_id].send_json({
                    "type": "error",
                    "error": str(e),
                    "timestamp": datetime.utcnow().isoformat()
                })
            except:
                pass


@app.get("/graph/state/{run_id}", response_model=StateResponse)
async def get_state(run_id: str, username: str = Depends(get_current_user)):
    """Get current state of a workflow run"""
    state = await storage.get_state(run_id)
    if not state:
        raise HTTPException(status_code=404, detail="Run not found")
    
    logs = await storage.get_logs(run_id)
    return {
        "run_id": run_id,
        "state": state["state"],
        "status": state["status"],
        "logs": logs
    }


@app.get("/graph/list")
async def list_graphs(username: str = Depends(get_current_user)):
    """List all graphs for current user"""
    graphs = await storage.list_user_graphs(username)
    return {"graphs": graphs}


@app.websocket("/ws/{run_id}")
async def websocket_endpoint(websocket: WebSocket, run_id: str):
    """WebSocket endpoint for real-time workflow updates"""
    await websocket.accept()
    active_connections[run_id] = websocket
    
    try:
        while True:
            # Keep connection alive
            await websocket.receive_text()
    except WebSocketDisconnect:
        if run_id in active_connections:
            del active_connections[run_id]


# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def read_root():
    """Serve the main HTML page"""
    return FileResponse("static/login.html")


@app.get("/dashboard")
async def read_dashboard():
    """Serve the dashboard page"""
    return FileResponse("static/dashboard.html")


@app.get("/workflow")
async def read_workflow():
    """Serve the workflow page"""
    return FileResponse("static/workflow.html")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
