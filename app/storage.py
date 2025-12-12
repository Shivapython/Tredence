from typing import Dict, Any, List, Optional
from datetime import datetime
import json


class Storage:
    """In-memory storage for graphs, states, and users"""
    
    def __init__(self):
        self.users: Dict[str, Dict] = {}
        self.graphs: Dict[str, Dict] = {}
        self.states: Dict[str, Dict] = {}
        self.logs: Dict[str, List[Dict]] = {}
    
    async def create_user(self, username: str, email: str, password_hash: str):
        """Create a new user"""
        self.users[username] = {
            "username": username,
            "email": email,
            "password": password_hash,
            "created_at": datetime.utcnow().isoformat()
        }
    
    async def get_user(self, username: str) -> Optional[Dict]:
        """Get user by username"""
        return self.users.get(username)
    
    async def save_graph(self, graph_id: str, graph_data: Dict, owner: str):
        """Save a workflow graph"""
        self.graphs[graph_id] = {
            "id": graph_id,
            "data": graph_data,
            "owner": owner,
            "created_at": datetime.utcnow().isoformat()
        }
    
    async def get_graph(self, graph_id: str) -> Optional[Dict]:
        """Get a workflow graph"""
        return self.graphs.get(graph_id)

    async def delete_graph(self, graph_id: str):
        """Delete a workflow graph"""
        if graph_id in self.graphs:
            del self.graphs[graph_id]
    
    async def list_user_graphs(self, username: str) -> List[Dict]:
        """List all graphs for a user"""
        return [
            {
                "id": graph_id,
                "name": graph["data"].get("name", "Untitled"),
                "description": graph["data"].get("description", ""),
                "created_at": graph["created_at"]
            }
            for graph_id, graph in self.graphs.items()
            if graph["owner"] == username
        ]
    
    async def save_state(self, run_id: str, state: Dict, status: str):
        """Save workflow execution state"""
        self.states[run_id] = {
            "run_id": run_id,
            "state": state,
            "status": status,
            "updated_at": datetime.utcnow().isoformat()
        }
    
    async def get_state(self, run_id: str) -> Optional[Dict]:
        """Get workflow execution state"""
        return self.states.get(run_id)
    
    async def add_log(self, run_id: str, step: str, state: Dict):
        """Add a log entry for a workflow execution"""
        if run_id not in self.logs:
            self.logs[run_id] = []
        
        self.logs[run_id].append({
            "step": step,
            "state": state,
            "timestamp": datetime.utcnow().isoformat()
        })
    
    async def get_logs(self, run_id: str) -> List[Dict]:
        """Get all logs for a workflow execution"""
        return self.logs.get(run_id, [])
