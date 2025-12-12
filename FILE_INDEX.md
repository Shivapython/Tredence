# 📂 Project File Index

Quick reference to all files in the AI Workflow Engine project.

## 🐍 Backend Files (Python)

### `app/` Directory

#### `app/__init__.py`
- **Purpose**: Package initialization
- **Size**: Minimal
- **Content**: Empty file to mark directory as Python package

#### `app/main.py`
- **Purpose**: Main FastAPI application
- **Lines**: ~150
- **Key Components**:
  - FastAPI app initialization
  - CORS middleware
  - Authentication routes (/auth/signup, /auth/login)
  - Graph routes (/graph/create, /graph/run, /graph/state, /graph/list)
  - WebSocket endpoint (/ws/{run_id})
  - Static file serving
  - Page routing
- **Dependencies**: FastAPI, WorkflowEngine, Storage, Auth

#### `app/models.py`
- **Purpose**: Pydantic data models
- **Lines**: ~50
- **Models**:
  - UserCreate, UserLogin, User
  - Token
  - GraphCreate, GraphRun, GraphResponse
  - RunResponse, StateResponse
- **Dependencies**: Pydantic

#### `app/auth.py`
- **Purpose**: Authentication logic
- **Lines**: ~40
- **Functions**:
  - `verify_password()` - Check password hash
  - `get_password_hash()` - Generate hash
  - `create_access_token()` - Create JWT
  - `verify_token()` - Validate JWT
- **Dependencies**: python-jose, passlib

#### `app/graph_engine.py`
- **Purpose**: Core workflow engine
- **Lines**: ~200
- **Key Components**:
  - WorkflowEngine class
  - Tool registry (5 tools)
  - Execution logic
  - State management
  - Conditional routing
  - Loop handling
- **Tools**:
  - extract_functions
  - check_complexity
  - detect_issues
  - suggest_improvements
  - calculate_quality

#### `app/storage.py`
- **Purpose**: Data persistence layer
- **Lines**: ~80
- **Storage**:
  - Users (in-memory dict)
  - Graphs (in-memory dict)
  - States (in-memory dict)
  - Logs (in-memory dict)
- **Methods**: CRUD operations for all entities

---

## 🎨 Frontend Files (HTML/CSS/JS)

### `static/` Directory

#### `static/login.html`
- **Purpose**: Login page
- **Lines**: ~80
- **Features**:
  - Login form
  - Animated background
  - Error handling
  - Link to signup
- **JavaScript**: Form submission, token storage

#### `static/signup.html`
- **Purpose**: User registration page
- **Lines**: ~85
- **Features**:
  - Signup form with validation
  - Email validation
  - Password requirements
  - Auto-login after signup
- **JavaScript**: Form submission, validation

#### `static/dashboard.html`
- **Purpose**: Main dashboard
- **Lines**: ~150
- **Features**:
  - Statistics cards (4)
  - Workflow list
  - Quick start guide
  - Navigation menu
- **JavaScript**: 
  - Load user's graphs
  - Display statistics
  - Handle navigation
  - Logout functionality

#### `static/workflow.html`
- **Purpose**: Workflow builder and executor
- **Lines**: ~250
- **Features**:
  - Template selection
  - JSON editor
  - Visual workflow preview
  - Test execution
  - Results panel
  - Execution log viewer
- **JavaScript**:
  - Template loading
  - Workflow creation
  - Workflow execution
  - WebSocket connection
  - Real-time updates

#### `static/styles.css`
- **Purpose**: Application styling
- **Lines**: ~1000
- **Sections**:
  - Reset & root variables
  - Authentication pages
  - Dashboard components
  - Workflow builder
  - Animations
  - Responsive design
  - Utility classes
- **Features**:
  - Dark theme
  - Gradient effects
  - Animations
  - Responsive breakpoints

---

## ⚙️ Configuration Files

#### `requirements.txt`
- **Purpose**: Python dependencies
- **Lines**: 8
- **Dependencies**:
  - fastapi==0.104.1
  - uvicorn==0.24.0
  - pydantic==2.5.0
  - python-jose[cryptography]==3.3.0
  - passlib[bcrypt]==1.7.4
  - python-multipart==0.0.6
  - websockets==12.0
  - aiosqlite==0.19.0

---

## 🚀 Start Scripts

#### `start.ps1`
- **Purpose**: Windows PowerShell start script
- **Lines**: ~40
- **Features**:
  - Check Python installation
  - Install dependencies
  - Start uvicorn server
  - Colored output

#### `start.bat`
- **Purpose**: Windows Command Prompt start script
- **Lines**: ~35
- **Features**: Same as start.ps1 but for CMD

#### `start.sh`
- **Purpose**: Linux/Mac bash start script
- **Lines**: ~35
- **Features**: Same as above for Unix systems

---

## 📖 Documentation Files

#### `README.md`
- **Purpose**: Main project documentation
- **Lines**: ~500
- **Sections**:
  - Overview & features
  - Architecture
  - Installation guide
  - Usage instructions
  - API documentation
  - Example workflows
  - Future improvements
  - Testing guide

#### `PROJECT_SUMMARY.md`
- **Purpose**: High-level project overview
- **Lines**: ~400
- **Sections**:
  - Assignment requirements
  - Features breakdown
  - Technical architecture
  - Design decisions
  - Code quality metrics
  - Evaluation criteria

#### `QUICK_REFERENCE.md`
- **Purpose**: Quick lookup guide
- **Lines**: ~300
- **Sections**:
  - Quick start commands
  - API endpoints
  - Built-in tools
  - Configuration format
  - Troubleshooting
  - Usage examples

#### `ARCHITECTURE.md`
- **Purpose**: System architecture documentation
- **Lines**: ~350
- **Sections**:
  - System diagrams
  - Component interactions
  - Data flow
  - Technology stack
  - Security architecture
  - Deployment considerations

#### `UI_GUIDE.md`
- **Purpose**: Visual design guide
- **Lines**: ~450
- **Sections**:
  - Page screenshots descriptions
  - Design system
  - Color palette
  - Typography
  - Animations
  - Responsive examples

#### `CHECKLIST.md`
- **Purpose**: Completion verification
- **Lines**: ~350
- **Sections**:
  - Assignment requirements
  - Feature checklist
  - Code quality review
  - Submission readiness
  - Final statistics

#### `FILE_INDEX.md`
- **Purpose**: This file - project navigation
- **Lines**: You're reading it!

---

## 🧪 Example Files

#### `example_api_usage.py`
- **Purpose**: API usage demonstration
- **Lines**: ~250
- **Functions**:
  - signup_user()
  - login_user()
  - create_workflow()
  - run_workflow()
  - get_workflow_state()
  - list_workflows()
  - main()
- **Usage**: `python example_api_usage.py`

---

## 📊 File Statistics

### By Type
```
Python Files:        6 files  (~600 lines)
HTML Files:          4 files  (~600 lines)
CSS Files:           1 file   (~1000 lines)
JavaScript:          Embedded (~800 lines)
Shell Scripts:       3 files  (~110 lines)
Documentation:       7 files  (~2500 lines)
Configuration:       1 file   (~10 lines)
-------------------------------------------
Total:              22 files  (~5600 lines)
```

### By Category
```
Backend Code:        ~600 lines (Python)
Frontend Code:       ~2400 lines (HTML/CSS/JS)
Documentation:       ~2500 lines (Markdown)
Configuration:       ~100 lines (Shell/Config)
```

---

## 🔍 File Dependencies

### Backend Dependencies
```
main.py
  ├── models.py (data models)
  ├── auth.py (authentication)
  ├── graph_engine.py (workflow engine)
  └── storage.py (data persistence)

graph_engine.py
  └── (standalone, no internal deps)

storage.py
  └── (standalone, no internal deps)

auth.py
  └── (standalone, no internal deps)

models.py
  └── (standalone, no internal deps)
```

### Frontend Dependencies
```
All HTML files
  └── styles.css (shared styling)

login.html → signup.html (navigation)
signup.html → login.html (navigation)
login.html → dashboard.html (after auth)
signup.html → dashboard.html (after auth)
dashboard.html → workflow.html (navigation)
```

---

## 📝 Quick Navigation

### To Get Started:
1. Read `README.md` for installation
2. Run `start.ps1` (Windows) or `start.sh` (Unix)
3. Open browser to http://localhost:8000

### To Understand Architecture:
1. Read `ARCHITECTURE.md` for system design
2. Read `PROJECT_SUMMARY.md` for overview
3. Check `app/main.py` for code structure

### To Learn API:
1. Read `QUICK_REFERENCE.md` for endpoints
2. Run `example_api_usage.py` for examples
3. Check `app/models.py` for data structures

### To Understand UI:
1. Read `UI_GUIDE.md` for design
2. Check `static/styles.css` for styling
3. Open HTML files in browser

### For Development:
1. Modify `app/graph_engine.py` for new tools
2. Update `static/workflow.html` for UI changes
3. Edit `static/styles.css` for styling

---

## 🎯 Key Files for Review

**For Assignment Evaluation:**
1. `README.md` - Start here
2. `app/graph_engine.py` - Core logic
3. `app/main.py` - API implementation
4. `static/workflow.html` - UI showcase

**For Code Quality:**
1. `app/` directory - Backend structure
2. `static/` directory - Frontend structure
3. All documentation files

**For Features:**
1. `CHECKLIST.md` - Feature completion
2. `PROJECT_SUMMARY.md` - Feature breakdown
3. `example_api_usage.py` - Working examples

---

## 📂 Directory Structure

```
ai/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── auth.py
│   ├── graph_engine.py
│   └── storage.py
├── static/
│   ├── login.html
│   ├── signup.html
│   ├── dashboard.html
│   ├── workflow.html
│   └── styles.css
├── requirements.txt
├── start.ps1
├── start.bat
├── start.sh
├── README.md
├── PROJECT_SUMMARY.md
├── QUICK_REFERENCE.md
├── ARCHITECTURE.md
├── UI_GUIDE.md
├── CHECKLIST.md
├── FILE_INDEX.md
└── example_api_usage.py
```

---

**Use this index to quickly navigate the project!** 🗺️
