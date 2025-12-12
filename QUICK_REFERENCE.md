# Quick Reference Guide

## 🚀 Quick Start Commands

### Start the Application
```powershell
# Windows PowerShell
.\start.ps1

# Windows Command Prompt  
start.bat

# Linux/Mac
./start.sh
```

### Access the Application
- **URL**: http://localhost:8000
- **Login Page**: http://localhost:8000
- **Dashboard**: http://localhost:8000/dashboard
- **Workflow Builder**: http://localhost:8000/workflow

## 🔑 Default Configuration

### Server Settings
- **Host**: 0.0.0.0
- **Port**: 8000
- **Reload**: Enabled (for development)

### Authentication
- **Token Type**: JWT (Bearer)
- **Expiration**: 24 hours
- **Algorithm**: HS256

## 📋 API Endpoints Quick Reference

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/signup` | Create new account |
| POST | `/auth/login` | Login and get token |

### Workflow Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/graph/create` | Create workflow |
| POST | `/graph/run` | Execute workflow |
| GET | `/graph/state/{run_id}` | Get execution state |
| GET | `/graph/list` | List user's workflows |

### Real-time
| Type | Endpoint | Description |
|------|----------|-------------|
| WebSocket | `/ws/{run_id}` | Stream execution logs |

## 🛠️ Built-in Tools

1. **extract_functions** - Parse code for function definitions
2. **check_complexity** - Calculate complexity metrics
3. **detect_issues** - Find common code problems
4. **suggest_improvements** - Generate recommendations
5. **calculate_quality** - Compute quality score

## 📝 Workflow Configuration Format

```json
{
  "name": "Workflow Name",
  "description": "Description",
  "nodes": {
    "node_name": { "tool": "tool_name" }
  },
  "edges": {
    "from_node": "to_node"
  },
  "conditional_edges": {
    "node_name": {
      "condition_key": "state_key",
      "condition_value": 70,
      "operator": ">=",
      "true_edge": "success_node",
      "false_edge": "retry_node"
    }
  },
  "loops": {
    "node_name": {
      "condition_key": "state_key",
      "condition_value": 80,
      "operator": ">=",
      "loop_to": "target_node"
    }
  }
}
```

## 🎨 Pages Overview

### 1. Login (`/`)
- Username + password
- Link to signup
- JWT token authentication

### 2. Signup (`/static/signup.html`)
- Username (min 3 chars)
- Email (validated)
- Password (min 6 chars)

### 3. Dashboard (`/dashboard`)
- Statistics cards
- Workflow list
- Quick start guide
- Navigation menu

### 4. Workflow Builder (`/workflow`)
- Template selection
- JSON editor
- Visual flow preview
- Test execution
- Real-time results

## 🔐 Security Notes

### Password Requirements
- Minimum 6 characters
- Hashed with bcrypt
- Never stored in plain text

### Token Security
- JWT with HS256 algorithm
- 24-hour expiration
- Stored in localStorage
- Bearer authentication

### Important
⚠️ Change the SECRET_KEY in `app/auth.py` for production use!

## 📊 Sample Test Code

```python
def calculate_sum(a, b):
    # TODO: Add input validation
    result = a + b
    return result

def process_data(data):
    processed = []
    for item in data:
        if item > 0:
            processed.append(item * 2)
    return processed

def complex_function(x, y, z):
    if x > 0:
        if y > 0:
            if z > 0:
                return x + y + z
    return 0
```

## 🐛 Troubleshooting

### Python Not Found
1. Install Python 3.9+ from python.org
2. Check "Add Python to PATH" during installation
3. Restart terminal/PowerShell

### Dependencies Failed
```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Port 8000 Already in Use
```powershell
# Change port in start script or run manually:
python -m uvicorn app.main:app --port 8001
```

### Cannot Connect to Server
- Ensure server is running
- Check firewall settings
- Verify URL: http://localhost:8000

## 📖 Usage Examples

### Create Account (UI)
1. Go to http://localhost:8000
2. Click "Sign up"
3. Fill form and submit
4. Redirected to dashboard

### Create Workflow (UI)
1. Navigate to "Create Workflow"
2. Select "Code Review Agent" template
3. Modify if needed
4. Click "Create & Save"
5. Click "Test Workflow"

### API Usage (Python)
```python
import requests

# Login
response = requests.post(
    "http://localhost:8000/auth/login",
    json={"username": "user", "password": "pass"}
)
token = response.json()["access_token"]

# Create workflow
response = requests.post(
    "http://localhost:8000/graph/create",
    json={...},
    headers={"Authorization": f"Bearer {token}"}
)
```

## 📁 Project Structure

```
ai/
├── app/                 # Backend code
│   ├── main.py         # FastAPI app
│   ├── models.py       # Data models
│   ├── auth.py         # Authentication
│   ├── graph_engine.py # Workflow engine
│   └── storage.py      # Data storage
├── static/             # Frontend code
│   ├── login.html      # Login page
│   ├── signup.html     # Signup page
│   ├── dashboard.html  # Dashboard
│   ├── workflow.html   # Workflow builder
│   └── styles.css      # Styling
├── requirements.txt    # Python dependencies
├── start.ps1          # Windows start script
├── start.bat          # Windows start script
├── start.sh           # Linux/Mac start script
├── README.md          # Main documentation
├── PROJECT_SUMMARY.md # Project overview
└── example_api_usage.py # API examples
```

## 🎯 Key Features Checklist

- ✅ Workflow engine with nodes, edges, branching, loops
- ✅ Tool registry with 5 built-in tools
- ✅ FastAPI with all required endpoints
- ✅ JWT authentication (login/signup)
- ✅ WebSocket for real-time updates
- ✅ Beautiful UI with 4 pages
- ✅ Code review sample workflow
- ✅ Async execution
- ✅ Comprehensive documentation

## 💡 Tips

1. **Use Templates** - Start with Code Review template
2. **Check Logs** - Monitor execution log panel
3. **Test Incrementally** - Test after each change
4. **Read README** - Comprehensive guide available
5. **Use API Script** - Run example_api_usage.py

## 📞 Support

For issues or questions:
1. Check README.md for detailed docs
2. Review PROJECT_SUMMARY.md for overview
3. Run example_api_usage.py for API examples
4. Check browser console for frontend errors
5. Check terminal for backend errors

---

**Happy Workflow Building!** 🚀
