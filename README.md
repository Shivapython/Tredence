# 🚀 AI Workflow Engine

A beautiful, modern web application for building and executing intelligent workflow graphs with real-time monitoring. Built with FastAPI backend and vanilla JavaScript frontend.

![AI Workflow Engine](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Submission Notes (what reviewers need)
- How to run: create venv, `pip install -r requirements.txt`, then `python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload` (or use `start.ps1`/`start.sh`).
- Supports: node/edge workflow engine with conditional edges, loops, state sharing, tool registry, WebSocket progress, auth-protected dashboards, and the included Code Review Agent template.
- Improve with more time: persistent DB, drag/drop graph UI, richer observability/logging, role-based access, parallel execution, and production hardening (rate limits, caching, retries).

## ✨ Features

### 🎨 Beautiful UI/UX
- **Modern Dark Theme** with gradient accents
- **Smooth Animations** and transitions
- **Responsive Design** for all screen sizes
- **Real-time Updates** via WebSocket connections

### 🔐 Authentication
- **Secure Login/Signup** with JWT tokens
- **Password Hashing** using bcrypt
- **Protected Routes** with authorization

### 🔄 Workflow Engine
- **Visual Workflow Builder** with drag-and-drop interface
- **Node-Based Architecture** for flexible workflow design
- **Conditional Branching** based on state conditions
- **Loop Support** for iterative processing
- **Tool Registry** for extensible functionality

### 📊 Dashboard
- **Real-time Statistics** tracking
- **Workflow Management** interface
- **Execution History** with detailed logs
- **Quick Templates** for common workflows

## 🏗️ Architecture

### Backend Components

#### 1. **Workflow Engine** (`app/graph_engine.py`)
Core engine that executes workflow graphs:
- **Nodes**: Python functions that process state
- **Edges**: Connections between nodes
- **Conditional Edges**: Branch based on conditions
- **Loops**: Iterate until conditions are met

#### 2. **Tool Registry**
Pre-registered tools for common operations:
- `extract_functions`: Parse code and identify functions
- `check_complexity`: Analyze code complexity metrics
- `detect_issues`: Find common code problems
- `suggest_improvements`: Generate recommendations
- `calculate_quality`: Compute quality scores

#### 3. **Storage Layer** (`app/storage.py`)
In-memory storage for:
- User accounts
- Workflow graphs
- Execution states
- Run logs

#### 4. **Authentication** (`app/auth.py`)
JWT-based authentication with:
- Password hashing (bcrypt)
- Token generation and validation
- 24-hour token expiration

### Frontend Pages

1. **Login Page** (`/static/login.html`)
   - Clean, modern login interface
   - Animated background elements
   - Form validation

2. **Signup Page** (`/static/signup.html`)
   - User registration form
   - Email validation
   - Password strength requirements

3. **Dashboard** (`/dashboard`)
   - Statistics overview
   - Workflow list
   - Quick actions
   - User greeting

4. **Workflow Builder** (`/workflow`)
   - Visual workflow editor
   - JSON configuration editor
   - Real-time execution
   - WebSocket-based progress updates

## 📋 API Endpoints

### Authentication
```http
POST /auth/signup
POST /auth/login
```

### Workflow Management
```http
POST /graph/create       # Create a new workflow
POST /graph/run          # Execute a workflow
GET  /graph/state/{run_id}  # Get execution state
GET  /graph/list         # List user's workflows
```

### Real-time Updates
```http
WebSocket /ws/{run_id}   # Real-time execution updates
```

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- pip package manager

### Quick Start (Easiest Method)

**For Windows (PowerShell):**
```powershell
.\start.ps1
```

**For Windows (Command Prompt):**
```cmd
start.bat
```

**For Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

The script will automatically:
- Check Python installation
- Install all dependencies
- Start the FastAPI server
- Open the application at `http://localhost:8000`

### Manual Installation

1. **Navigate to the project directory**
```bash
cd "c:\Users\Pranav Nair\OneDrive\Desktop\ai"
```

2. **Install dependencies**
```bash
python -m pip install -r requirements.txt
```

3. **Run the application**
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

4. **Access the application**
```
http://localhost:8000
```

### First Time Setup

1. Open your browser and go to `http://localhost:8000`
2. You'll see the **Login** page
3. Click **"Sign up"** to create a new account
4. Fill in your details:
   - Username (minimum 3 characters)
   - Email address
   - Password (minimum 6 characters)
5. After signup, you'll be automatically logged in and redirected to the **Dashboard**

## 📖 Usage Guide

### Creating a Workflow

1. **Sign up** for a new account or **login**
2. Navigate to the **Workflow Builder**
3. Choose a template or create custom workflow:
   - **Code Review Agent**: Automated code analysis
   - **Custom Workflow**: Build from scratch

4. **Configure your workflow**:
   ```json
   {
     "nodes": {
       "start": { "tool": "extract_functions" },
       "analyze": { "tool": "check_complexity" }
     },
     "edges": {
       "start": "analyze"
     },
     "conditional_edges": {},
     "loops": {}
   }
   ```

5. **Save and Test** your workflow

### Running a Workflow

1. Click **Test Workflow** button
2. Monitor **real-time progress** in the results panel
3. View **execution logs** and **final results**
4. Analyze **quality metrics** and **suggestions**

## 🔧 Example: Code Review Workflow

The default template implements a complete code review agent:

```
Start → Extract Functions → Check Complexity → Detect Issues → 
Suggest Improvements → Calculate Quality → [Loop if quality < 70] → End
```

**Features:**
- Extracts function definitions
- Calculates complexity scores
- Identifies common issues
- Generates improvement suggestions
- Computes overall quality score
- Loops until quality threshold is met

### Sample Input State:
```json
{
  "code": "def example_function():\n    pass",
  "quality_score": 0
}
```

### Sample Output State:
```json
{
  "code": "...",
  "quality_score": 85,
  "function_count": 3,
  "complexity_score": 4,
  "issue_count": 2,
  "suggestions": [
    "Consider breaking down complex functions",
    "Address 2 detected issues"
  ],
  "functions": [...],
  "issues": [...]
}
```

## 🎯 Workflow Engine Capabilities

### Supported Features

✅ **Nodes** - Function-based processing units
✅ **Edges** - Sequential connections
✅ **Conditional Branching** - State-based routing
✅ **Loops** - Iterative execution until conditions met
✅ **State Management** - Shared state across nodes
✅ **Tool Registry** - Extensible tool system
✅ **Async Execution** - Non-blocking workflow runs
✅ **Real-time Progress** - WebSocket updates
✅ **Execution Logs** - Detailed step tracking
✅ **Error Handling** - Graceful failure management

### Conditional Edge Example
```json
{
  "conditional_edges": {
    "check_node": {
      "condition_key": "quality_score",
      "condition_value": 70,
      "operator": ">=",
      "true_edge": "success_node",
      "false_edge": "retry_node"
    }
  }
}
```

### Loop Example
```json
{
  "loops": {
    "improve_node": {
      "condition_key": "quality_score",
      "condition_value": 80,
      "operator": ">=",
      "loop_to": "analyze_node"
    }
  }
}
```

## 🔮 Future Improvements

With more time, I would implement:

### Backend Enhancements
- [ ] **Persistent Storage** - SQLite/PostgreSQL database
- [ ] **User Profiles** - Extended user information
- [ ] **Workflow Sharing** - Collaborative workflows
- [ ] **Rate Limiting** - API rate protection
- [ ] **Caching** - Redis for performance
- [ ] **Background Tasks** - Celery integration
- [ ] **Monitoring** - Prometheus metrics
- [ ] **Logging** - Structured logging system

### Frontend Enhancements
- [ ] **Drag-and-Drop** - Visual workflow builder
- [ ] **Node Editor** - GUI for node configuration
- [ ] **Graph Visualization** - D3.js workflow graphs
- [ ] **Dark/Light Theme** - Theme switcher
- [ ] **Export/Import** - Workflow templates
- [ ] **Search & Filter** - Workflow management
- [ ] **Notifications** - Real-time alerts

### Workflow Features
- [ ] **Parallel Execution** - Concurrent node processing
- [ ] **Sub-workflows** - Nested workflow support
- [ ] **Error Recovery** - Retry mechanisms
- [ ] **Checkpoints** - State snapshots
- [ ] **Scheduling** - Cron-based execution
- [ ] **Triggers** - Event-based workflows
- [ ] **Custom Tools** - User-defined functions

### Security
- [ ] **OAuth Integration** - Google/GitHub login
- [ ] **API Keys** - Token-based access
- [ ] **Role-Based Access** - Permission system
- [ ] **Audit Logs** - Security tracking
- [ ] **HTTPS** - SSL/TLS encryption

## 🏛️ Project Structure

```
ai/
├── app/
│   ├── __init__.py
│   ├── main.py           # FastAPI application
│   ├── models.py         # Pydantic models
│   ├── auth.py           # Authentication logic
│   ├── graph_engine.py   # Workflow engine
│   └── storage.py        # Data storage
├── static/
│   ├── login.html        # Login page
│   ├── signup.html       # Signup page
│   ├── dashboard.html    # Dashboard page
│   ├── workflow.html     # Workflow builder
│   └── styles.css        # CSS styling
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🧪 Testing the Application

### Manual Testing

1. **Authentication Flow**
   - Create a new account
   - Login with credentials
   - Verify JWT token storage

2. **Workflow Creation**
   - Create a new workflow
   - Save configuration
   - Verify in dashboard

3. **Workflow Execution**
   - Run code review workflow
   - Monitor real-time updates
   - Check final results

### Sample Test Code
```python
# Test code for workflow execution
def calculate_sum(a, b):
    # TODO: Add input validation
    result = a + b
    return result

def complex_function(x, y, z):
    if x > 0:
        if y > 0:
            if z > 0:
                return x + y + z
    return 0
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 👤 Author

**Pranav Nair**

## 🙏 Acknowledgments

- FastAPI for the excellent web framework
- Pydantic for data validation
- Jose for JWT implementation
- The open-source community

## 📞 Support

For questions or issues, please open an issue on the GitHub repository.

---

**Built with ❤️ for the AI Engineering Internship Assignment**
