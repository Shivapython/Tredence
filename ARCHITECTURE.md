# Architecture Diagram

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────┐  ┌──────────┐  ┌───────────┐  ┌──────────────┐ │
│  │  Login   │  │  Signup  │  │ Dashboard │  │   Workflow   │ │
│  │   Page   │  │   Page   │  │   Page    │  │    Builder   │ │
│  └────┬─────┘  └────┬─────┘  └─────┬─────┘  └──────┬───────┘ │
│       │             │               │                │         │
│       └─────────────┴───────────────┴────────────────┘         │
│                          │                                      │
│                    JavaScript (Fetch/WS)                        │
└──────────────────────────┼──────────────────────────────────────┘
                           │
                    HTTP/WebSocket
                           │
┌──────────────────────────┼──────────────────────────────────────┐
│                    FastAPI Server                               │
├──────────────────────────┼──────────────────────────────────────┤
│                          │                                      │
│  ┌───────────────────────┴─────────────────────────┐          │
│  │              API Routes (main.py)                │          │
│  │                                                   │          │
│  │  /auth/signup    /graph/create    /graph/run    │          │
│  │  /auth/login     /graph/list      /graph/state  │          │
│  │                   /ws/{run_id}                   │          │
│  └───┬───────────┬──────────────┬───────────┬──────┘          │
│      │           │              │           │                  │
│  ┌───▼────┐  ┌──▼──────┐  ┌───▼──────┐  ┌─▼────────┐        │
│  │  Auth  │  │ Storage │  │  Graph   │  │ WebSocket│        │
│  │ Module │  │ Module  │  │  Engine  │  │ Manager  │        │
│  └───┬────┘  └──┬──────┘  └───┬──────┘  └─┬────────┘        │
│      │          │              │           │                  │
│      │   ┌──────▼──────────────▼───────┐   │                 │
│      │   │     In-Memory Storage       │   │                 │
│      │   │  - Users                     │   │                 │
│      │   │  - Graphs                    │   │                 │
│      │   │  - States                    │   │                 │
│      │   │  - Logs                      │   │                 │
│      │   └─────────────────────────────┘   │                 │
│      │                                      │                 │
│  ┌───▼──────────────────────────────────────▼───┐            │
│  │           Tool Registry                      │            │
│  │  - extract_functions                         │            │
│  │  - check_complexity                          │            │
│  │  - detect_issues                             │            │
│  │  - suggest_improvements                      │            │
│  │  - calculate_quality                         │            │
│  └──────────────────────────────────────────────┘            │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

## Request Flow

### 1. Authentication Flow
```
User → Login Page → POST /auth/login → Auth Module
                                        ↓
                                   Check Password
                                        ↓
                                  Generate JWT
                                        ↓
                                  Return Token
                                        ↓
                               Store in localStorage
                                        ↓
                                  Redirect to Dashboard
```

### 2. Workflow Creation Flow
```
User → Workflow Builder → Configure Graph → POST /graph/create
                                                    ↓
                                            Validate Config
                                                    ↓
                                            Generate Graph ID
                                                    ↓
                                            Save to Storage
                                                    ↓
                                            Return Graph ID
```

### 3. Workflow Execution Flow
```
User → Test Workflow → POST /graph/run → Create Run ID
                                                ↓
                                         Save Initial State
                                                ↓
                                    Start Async Execution
                                                ↓
                          ┌─────────────────────┴─────────────────────┐
                          │                                            │
                    Return Run ID                              Execute in Background
                          │                                            │
                  Connect WebSocket                          ┌─────────▼─────────┐
                          │                                  │   Graph Engine    │
                          │                                  │                   │
                   Receive Updates ◄─────────────────────────┤  - Load Graph     │
                          │                                  │  - Execute Nodes  │
                    Display Progress                         │  - Check Conds    │
                          │                                  │  - Handle Loops   │
                    Show Final Results ◄─────────────────────┤  - Update State   │
                                                             │  - Send Progress  │
                                                             └───────────────────┘
```

## Data Flow

### State Transformation
```
Initial State
     │
     ▼
┌─────────┐     ┌─────────┐     ┌─────────┐     ┌─────────┐
│ Node 1  │────►│ Node 2  │────►│ Node 3  │────►│ Node 4  │
│ Extract │     │Complexity│     │  Issues │     │Suggest  │
└─────────┘     └─────────┘     └─────────┘     └─────────┘
     │               │               │               │
     ▼               ▼               ▼               ▼
 functions       complexity      issues         suggestions
 added           added           added           added
     │               │               │               │
     └───────────────┴───────────────┴───────────────┘
                          │
                          ▼
                  ┌──────────────┐
                  │   Node 5     │
                  │   Quality    │
                  └──────┬───────┘
                         │
                         ▼
                  quality_score
                  calculated
                         │
                    ┌────┴────┐
                    │         │
                 score >= 70? │
                    │         │
              Yes   │         │ No
                    │         │
                    ▼         └─────► Loop back
              Final State
```

## Component Interactions

### Backend Components
```
┌──────────────┐
│   main.py    │  ◄─── Entry point, routes, middleware
└──────┬───────┘
       │
       ├─────► ┌──────────────┐
       │        │   auth.py    │  ◄─── JWT, password hashing
       │        └──────────────┘
       │
       ├─────► ┌──────────────┐
       │        │  models.py   │  ◄─── Pydantic models
       │        └──────────────┘
       │
       ├─────► ┌──────────────────┐
       │        │ graph_engine.py  │  ◄─── Core workflow logic
       │        └──────────────────┘
       │
       └─────► ┌──────────────┐
                │  storage.py  │  ◄─── Data persistence
                └──────────────┘
```

### Frontend Components
```
┌──────────────┐
│  login.html  │  ◄─── Authentication UI
└──────────────┘
       │
       ├─────► ┌───────────────┐
       │        │  signup.html  │  ◄─── Registration UI
       │        └───────────────┘
       │
       ├─────► ┌───────────────────┐
       │        │  dashboard.html   │  ◄─── Main dashboard
       │        └───────────────────┘
       │
       ├─────► ┌───────────────────┐
       │        │  workflow.html    │  ◄─── Workflow builder
       │        └───────────────────┘
       │
       └─────► ┌───────────────┐
                │  styles.css   │  ◄─── Unified styling
                └───────────────┘
```

## Technology Stack

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend Layer                       │
├─────────────────────────────────────────────────────────┤
│  • HTML5                                                │
│  • CSS3 (Gradients, Animations, Grid, Flexbox)        │
│  • JavaScript (ES6+, Fetch API, WebSocket API)        │
└─────────────────────────────────────────────────────────┘
                         │
                    HTTP/WS
                         │
┌─────────────────────────────────────────────────────────┐
│                    Backend Layer                        │
├─────────────────────────────────────────────────────────┤
│  • FastAPI (Web framework)                              │
│  • Pydantic (Data validation)                           │
│  • Python-Jose (JWT)                                    │
│  • Passlib (Password hashing)                           │
│  • Uvicorn (ASGI server)                                │
│  • WebSockets (Real-time communication)                 │
└─────────────────────────────────────────────────────────┘
                         │
                    In-Memory
                         │
┌─────────────────────────────────────────────────────────┐
│                    Storage Layer                        │
├─────────────────────────────────────────────────────────┤
│  • Python Dictionaries (Users, Graphs, States, Logs)   │
│  • Could be replaced with:                              │
│    - SQLite (Simple)                                    │
│    - PostgreSQL (Production)                            │
│    - Redis (Caching)                                    │
└─────────────────────────────────────────────────────────┘
```

## Security Architecture

```
┌──────────────┐
│    User      │
└──────┬───────┘
       │ username + password
       ▼
┌──────────────────┐
│  Auth Endpoint   │
│  /auth/login     │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ Verify Password  │
│  (bcrypt check)  │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│  Generate JWT    │
│  (HS256, 24h)    │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│  Return Token    │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ Store in Browser │
│  (localStorage)  │
└──────────────────┘

For Protected Routes:
┌──────────────────┐
│  API Request     │
│  + Bearer Token  │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│  Verify Token    │
│  (JWT decode)    │
└──────┬───────────┘
       │
   ┌───┴───┐
   │ Valid?│
   └───┬───┘
       │
   Yes │ No
       │ └─────► 401 Unauthorized
       ▼
┌──────────────────┐
│  Process Request │
└──────────────────┘
```

## Deployment Architecture (Future)

```
                    ┌────────────┐
                    │   Users    │
                    └──────┬─────┘
                           │
                    ┌──────▼─────┐
                    │   HTTPS    │
                    │  (SSL/TLS) │
                    └──────┬─────┘
                           │
                    ┌──────▼─────────┐
                    │  Load Balancer │
                    └──────┬─────────┘
                           │
              ┌────────────┼────────────┐
              │            │            │
        ┌─────▼─────┐ ┌───▼─────┐ ┌───▼─────┐
        │ FastAPI 1 │ │FastAPI 2│ │FastAPI 3│
        └─────┬─────┘ └───┬─────┘ └───┬─────┘
              │            │            │
              └────────────┼────────────┘
                           │
                    ┌──────▼─────────┐
                    │   PostgreSQL   │
                    │   (Database)   │
                    └────────────────┘
                           │
                    ┌──────▼─────────┐
                    │     Redis      │
                    │    (Cache)     │
                    └────────────────┘
```

---

This architecture provides:
- ✅ Clear separation of concerns
- ✅ Scalable design
- ✅ Security best practices
- ✅ Real-time capabilities
- ✅ Easy to understand and maintain
