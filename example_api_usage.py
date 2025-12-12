"""
Example API Usage for AI Workflow Engine

This script demonstrates how to interact with the workflow engine API
programmatically using Python requests.
"""

import requests
import json
import time

# API Base URL
BASE_URL = "http://localhost:8000"

# Example user credentials
USERNAME = "test_user"
EMAIL = "test@example.com"
PASSWORD = "test_password_123"


def signup_user():
    """Create a new user account"""
    response = requests.post(
        f"{BASE_URL}/auth/signup",
        json={
            "username": USERNAME,
            "email": EMAIL,
            "password": PASSWORD
        }
    )
    if response.status_code == 200:
        data = response.json()
        print(f"✓ Signup successful! Token: {data['access_token'][:20]}...")
        return data['access_token']
    else:
        print(f"✗ Signup failed: {response.json()}")
        return None


def login_user():
    """Login and get access token"""
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={
            "username": USERNAME,
            "password": PASSWORD
        }
    )
    if response.status_code == 200:
        data = response.json()
        print(f"✓ Login successful! Token: {data['access_token'][:20]}...")
        return data['access_token']
    else:
        print(f"✗ Login failed: {response.json()}")
        return None


def create_workflow(token):
    """Create a code review workflow"""
    workflow_config = {
        "name": "Code Review Agent",
        "description": "Automated code review with quality scoring",
        "nodes": {
            "start": {"tool": "extract_functions"},
            "extract": {"tool": "extract_functions"},
            "complexity": {"tool": "check_complexity"},
            "issues": {"tool": "detect_issues"},
            "suggestions": {"tool": "suggest_improvements"},
            "quality": {"tool": "calculate_quality"},
            "end": {"tool": None}
        },
        "edges": {
            "start": "extract",
            "extract": "complexity",
            "complexity": "issues",
            "issues": "suggestions",
            "suggestions": "quality",
            "quality": "end"
        },
        "conditional_edges": {
            "quality": {
                "condition_key": "quality_score",
                "condition_value": 70,
                "operator": ">=",
                "true_edge": "end",
                "false_edge": "suggestions"
            }
        },
        "loops": {
            "quality": {
                "condition_key": "quality_score",
                "condition_value": 70,
                "operator": ">=",
                "loop_to": "suggestions"
            }
        }
    }
    
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.post(
        f"{BASE_URL}/graph/create",
        json=workflow_config,
        headers=headers
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"✓ Workflow created! ID: {data['graph_id']}")
        return data['graph_id']
    else:
        print(f"✗ Workflow creation failed: {response.json()}")
        return None


def run_workflow(token, graph_id):
    """Execute the workflow with sample code"""
    sample_code = """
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
"""
    
    initial_state = {
        "code": sample_code,
        "quality_score": 0
    }
    
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.post(
        f"{BASE_URL}/graph/run",
        json={
            "graph_id": graph_id,
            "initial_state": initial_state
        },
        headers=headers
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"✓ Workflow execution started! Run ID: {data['run_id']}")
        return data['run_id']
    else:
        print(f"✗ Workflow execution failed: {response.json()}")
        return None


def get_workflow_state(token, run_id):
    """Get the current state of workflow execution"""
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(
        f"{BASE_URL}/graph/state/{run_id}",
        headers=headers
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n{'='*60}")
        print("Workflow Execution Results")
        print(f"{'='*60}")
        print(f"Status: {data['status']}")
        print(f"\nFinal State:")
        print(json.dumps(data['state'], indent=2))
        print(f"\nExecution Logs:")
        for log in data['logs']:
            print(f"  - Step: {log['step']}")
        return data
    else:
        print(f"✗ Failed to get state: {response.json()}")
        return None


def list_workflows(token):
    """List all user's workflows"""
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(
        f"{BASE_URL}/graph/list",
        headers=headers
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n✓ Found {len(data['graphs'])} workflows:")
        for graph in data['graphs']:
            print(f"  - {graph['name']} (ID: {graph['id']})")
        return data['graphs']
    else:
        print(f"✗ Failed to list workflows: {response.json()}")
        return None


def main():
    """Main execution flow"""
    print("=" * 60)
    print("AI Workflow Engine - API Example")
    print("=" * 60)
    
    # Step 1: Signup (or login if already exists)
    print("\n1. Creating user account...")
    token = signup_user()
    
    if not token:
        print("\n   User might already exist, trying login...")
        token = login_user()
    
    if not token:
        print("\n✗ Authentication failed!")
        return
    
    # Step 2: Create workflow
    print("\n2. Creating workflow...")
    graph_id = create_workflow(token)
    
    if not graph_id:
        print("\n✗ Workflow creation failed!")
        return
    
    # Step 3: Run workflow
    print("\n3. Running workflow...")
    run_id = run_workflow(token, graph_id)
    
    if not run_id:
        print("\n✗ Workflow execution failed!")
        return
    
    # Step 4: Wait for completion
    print("\n4. Waiting for workflow to complete...")
    time.sleep(3)  # Wait for async execution
    
    # Step 5: Get results
    print("\n5. Fetching results...")
    get_workflow_state(token, run_id)
    
    # Step 6: List all workflows
    print("\n6. Listing all workflows...")
    list_workflows(token)
    
    print(f"\n{'='*60}")
    print("✓ API Example completed successfully!")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    # Note: Make sure the server is running before executing this script
    # Run: python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
    
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("\n✗ Error: Cannot connect to server!")
        print("   Make sure the server is running at http://localhost:8000")
    except Exception as e:
        print(f"\n✗ Error: {e}")
