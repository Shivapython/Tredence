from pydantic import BaseModel, EmailStr
from typing import Dict, Any, List, Optional


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class User(BaseModel):
    username: str
    email: str


class Token(BaseModel):
    access_token: str
    token_type: str
    username: str


class GraphCreate(BaseModel):
    name: str
    description: Optional[str] = ""
    nodes: Dict[str, Dict[str, Any]]
    edges: Dict[str, str]
    conditional_edges: Optional[Dict[str, Dict[str, Any]]] = {}
    loops: Optional[Dict[str, Dict[str, Any]]] = {}


class GraphRun(BaseModel):
    graph_id: str
    initial_state: Dict[str, Any]


class GraphResponse(BaseModel):
    graph_id: str
    message: str


class RunResponse(BaseModel):
    run_id: str
    status: str
    message: str


class StateResponse(BaseModel):
    run_id: str
    state: Dict[str, Any]
    status: str
    logs: List[Dict[str, Any]]
