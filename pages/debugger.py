import streamlit as st
import time
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils.agent import step_debugger, DEFAULT_MODEL
from pages.review import SAMPLE_CODE

# ── Pre-baked high-fidelity traces for Samples ────────────────────────────────
PRE_BAKED_TRACES = {
    "Python": {
        "steps": [
            {
                "line": 38,
                "code": "SECRET_KEY = \"hardcoded_secret_12345\"  # hardcoded secret",
                "variables": {"SECRET_KEY": "hardcoded_secret_12345"},
                "scope": {"SECRET_KEY": "Global"},
                "explanation": "Initializes a global variable SECRET_KEY containing the hardcoded secret.",
                "stdout": "Initializing application variables...\n",
                "stack": ["<module>"]
            },
            {
                "line": 39,
                "code": "API_TOKEN  = \"sk-prod-abc123xyz\"",
                "variables": {"SECRET_KEY": "hardcoded_secret_12345", "API_TOKEN": "sk-prod-abc123xyz"},
                "scope": {"SECRET_KEY": "Global", "API_TOKEN": "Global"},
                "explanation": "Initializes a global variable API_TOKEN with the hardcoded API token.",
                "stdout": "Initializing application variables...\nTokens initialized.\n",
                "stack": ["<module>"]
            },
            {
                "line": 14,
                "code": "def login(username, password):",
                "variables": {"SECRET_KEY": "hardcoded_secret_12345", "API_TOKEN": "sk-prod-abc123xyz", "username": "admin", "password": "password123"},
                "scope": {"SECRET_KEY": "Global", "API_TOKEN": "Global", "username": "Local", "password": "Local"},
                "explanation": "Calls function login with local arguments username='admin' and password='password123'.",
                "stdout": "Initializing application variables...\nTokens initialized.\nStarting login simulation...\n",
                "stack": ["<module>", "login"]
            },
            {
                "line": 15,
                "code": "    conn = sqlite3.connect(\"users.db\")",
                "variables": {"SECRET_KEY": "hardcoded_secret_12345", "API_TOKEN": "sk-prod-abc123xyz", "username": "admin", "password": "password123", "conn": "<sqlite3.Connection object>"},
                "scope": {"SECRET_KEY": "Global", "API_TOKEN": "Global", "username": "Local", "password": "Local", "conn": "Local"},
                "explanation": "Establishes a connection to the SQLite database 'users.db'.",
                "stdout": "Initializing application variables...\nTokens initialized.\nStarting login simulation...\nConnecting to users.db...\n",
                "stack": ["<module>", "login"]
            },
            {
                "line": 16,
                "code": "    cursor = conn.cursor()",
                "variables": {"SECRET_KEY": "hardcoded_secret_12345", "API_TOKEN": "sk-prod-abc123xyz", "username": "admin", "password": "password123", "conn": "<sqlite3.Connection object>", "cursor": "<sqlite3.Cursor object>"},
                "scope": {"SECRET_KEY": "Global", "API_TOKEN": "Global", "username": "Local", "password": "Local", "conn": "Local", "cursor": "Local"},
                "explanation": "Creates a cursor object from the connection to execute SQL statements.",
                "stdout": "Initializing application variables...\nTokens initialized.\nStarting login simulation...\nConnecting to users.db...\nCursor created.\n",
                "stack": ["<module>", "login"]
            },
            {
                "line": 18,
                "code": "    query = \"SELECT * FROM users WHERE username = '\" + username + \"'\"",
                "variables": {"SECRET_KEY": "hardcoded_secret_12345", "API_TOKEN": "sk-prod-abc123xyz", "username": "admin", "password": "password123", "conn": "<sqlite3.Connection object>", "cursor": "<sqlite3.Cursor object>", "query": "SELECT * FROM users WHERE username = 'admin'"},
                "scope": {"SECRET_KEY": "Global", "API_TOKEN": "Global", "username": "Local", "password": "Local", "conn": "Local", "cursor": "Local", "query": "Local"},
                "explanation": "Constructs the SQL query string dynamically. Warning: vulnerable to SQL injection because of string concatenation.",
                "stdout": "Initializing application variables...\nTokens initialized.\nStarting login simulation...\nConnecting to users.db...\nCursor created.\nQuery built: SELECT * FROM users WHERE username = 'admin'\n",
                "stack": ["<module>", "login"]
            },
            {
                "line": 19,
                "code": "    cursor.execute(query)",
                "variables": {"SECRET_KEY": "hardcoded_secret_12345", "API_TOKEN": "sk-prod-abc123xyz", "username": "admin", "password": "password123", "conn": "<sqlite3.Connection object>", "cursor": "<sqlite3.Cursor object>", "query": "SELECT * FROM users WHERE username = 'admin'"},
                "scope": {"SECRET_KEY": "Global", "API_TOKEN": "Global", "username": "Local", "password": "Local", "conn": "Local", "cursor": "Local", "query": "Local"},
                "explanation": "Executes the raw SQL query against the database using the cursor.",
                "stdout": "Initializing application variables...\nTokens initialized.\nStarting login simulation...\nConnecting to users.db...\nCursor created.\nQuery built: SELECT * FROM users WHERE username = 'admin'\nExecuting raw query...\n",
                "stack": ["<module>", "login"]
            },
            {
                "line": 20,
                "code": "    user = cursor.fetchone()",
                "variables": {"SECRET_KEY": "hardcoded_secret_12345", "API_TOKEN": "sk-prod-abc123xyz", "username": "admin", "password": "password123", "conn": "<sqlite3.Connection object>", "cursor": "<sqlite3.Cursor object>", "query": "SELECT * FROM users WHERE username = 'admin'", "user": "(1, 'admin', 'admin123')"},
                "scope": {"SECRET_KEY": "Global", "API_TOKEN": "Global", "username": "Local", "password": "Local", "conn": "Local", "cursor": "Local", "query": "Local", "user": "Local"},
                "explanation": "Fetches the first matching row from the query results. Returns user tuple.",
                "stdout": "Initializing application variables...\nTokens initialized.\nStarting login simulation...\nConnecting to users.db...\nCursor created.\nQuery built: SELECT * FROM users WHERE username = 'admin'\nExecuting raw query...\nUser record fetched successfully.\n",
                "stack": ["<module>", "login"]
            },
            {
                "line": 22,
                "code": "    if user:",
                "variables": {"SECRET_KEY": "hardcoded_secret_12345", "API_TOKEN": "sk-prod-abc123xyz", "username": "admin", "password": "password123", "conn": "<sqlite3.Connection object>", "cursor": "<sqlite3.Cursor object>", "query": "SELECT * FROM users WHERE username = 'admin'", "user": "(1, 'admin', 'admin123')"},
                "scope": {"SECRET_KEY": "Global", "API_TOKEN": "Global", "username": "Local", "password": "Local", "conn": "Local", "cursor": "Local", "query": "Local", "user": "Local"},
                "explanation": "Checks if a user was found (non-empty result). Evaluates to True.",
                "stdout": "Initializing application variables...\nTokens initialized.\nStarting login simulation...\nConnecting to users.db...\nCursor created.\nQuery built: SELECT * FROM users WHERE username = 'admin'\nExecuting raw query...\nUser record fetched successfully.\n",
                "stack": ["<module>", "login"]
            },
            {
                "line": 23,
                "code": "        stored_pass = user[2]",
                "variables": {"SECRET_KEY": "hardcoded_secret_12345", "API_TOKEN": "sk-prod-abc123xyz", "username": "admin", "password": "password123", "conn": "<sqlite3.Connection object>", "cursor": "<sqlite3.Cursor object>", "query": "SELECT * FROM users WHERE username = 'admin'", "user": "(1, 'admin', 'admin123')", "stored_pass": "admin123"},
                "scope": {"SECRET_KEY": "Global", "API_TOKEN": "Global", "username": "Local", "password": "Local", "conn": "Local", "cursor": "Local", "query": "Local", "user": "Local", "stored_pass": "Local"},
                "explanation": "Extracts the stored password hash/plain text from the user tuple (index 2). Value is 'admin123'.",
                "stdout": "Initializing application variables...\nTokens initialized.\nStarting login simulation...\nConnecting to users.db...\nCursor created.\nQuery built: SELECT * FROM users WHERE username = 'admin'\nExecuting raw query...\nUser record fetched successfully.\n",
                "stack": ["<module>", "login"]
            },
            {
                "line": 24,
                "code": "        if password == stored_pass:  # comparing plaintext passwords",
                "variables": {"SECRET_KEY": "hardcoded_secret_12345", "API_TOKEN": "sk-prod-abc123xyz", "username": "admin", "password": "password123", "conn": "<sqlite3.Connection object>", "cursor": "<sqlite3.Cursor object>", "query": "SELECT * FROM users WHERE username = 'admin'", "user": "(1, 'admin', 'admin123')", "stored_pass": "admin123"},
                "scope": {"SECRET_KEY": "Global", "API_TOKEN": "Global", "username": "Local", "password": "Local", "conn": "Local", "cursor": "Local", "query": "Local", "user": "Local", "stored_pass": "Local"},
                "explanation": "Compares password input ('password123') with stored plaintext password ('admin123'). Warning: plaintext comparison.",
                "stdout": "Initializing application variables...\nTokens initialized.\nStarting login simulation...\nConnecting to users.db...\nCursor created.\nQuery built: SELECT * FROM users WHERE username = 'admin'\nExecuting raw query...\nUser record fetched successfully.\n",
                "stack": ["<module>", "login"]
            },
            {
                "line": 26,
                "code": "    return False",
                "variables": {"SECRET_KEY": "hardcoded_secret_12345", "API_TOKEN": "sk-prod-abc123xyz", "username": "admin", "password": "password123", "conn": "<sqlite3.Connection object>", "cursor": "<sqlite3.Cursor object>", "query": "SELECT * FROM users WHERE username = 'admin'", "user": "(1, 'admin', 'admin123')", "stored_pass": "admin123"},
                "scope": {"SECRET_KEY": "Global", "API_TOKEN": "Global", "username": "Local", "password": "Local", "conn": "Local", "cursor": "Local", "query": "Local", "user": "Local", "stored_pass": "Local"},
                "explanation": "Since password check failed ('password123' != 'admin123'), code execution bypasses the true branch and returns False.",
                "stdout": "Initializing application variables...\nTokens initialized.\nStarting login simulation...\nConnecting to users.db...\nCursor created.\nQuery built: SELECT * FROM users WHERE username = 'admin'\nExecuting raw query...\nUser record fetched successfully.\nAuthentication failed: password mismatch.\n",
                "stack": ["<module>", "login"]
            }
        ],
        "returnValue": "False",
        "consoleOutput": "Authentication failed. Return value: False"
    },
    "JavaScript": {
        "steps": [
            {
                "line": 41,
                "code": "const express = require('express');",
                "variables": {"express": "<function express>"},
                "scope": {"express": "Global"},
                "explanation": "Requires the express library and binds it globally.",
                "stdout": "Initializing Express App...\n",
                "stack": ["global"]
            },
            {
                "line": 42,
                "code": "const app = express();",
                "variables": {"express": "<function express>", "app": "<Express Application>"},
                "scope": {"express": "Global", "app": "Global"},
                "explanation": "Creates an express application instance.",
                "stdout": "Initializing Express App...\nApp initialized.\n",
                "stack": ["global"]
            },
            {
                "line": 43,
                "code": "const DB_PASSWORD = \"admin123\";  // hardcoded",
                "variables": {"express": "<function express>", "app": "<Express Application>", "DB_PASSWORD": "admin123"},
                "scope": {"express": "Global", "app": "Global", "DB_PASSWORD": "Global"},
                "explanation": "Declares a global constant DB_PASSWORD containing the hardcoded database credential.",
                "stdout": "Initializing Express App...\nApp initialized.\nConfiguring parameters...\n",
                "stack": ["global"]
            },
            {
                "line": 54,
                "code": "function processItems(items) {",
                "variables": {"express": "<function express>", "app": "<Express Application>", "DB_PASSWORD": "admin123", "items": "[{id: 1, parentId: null}, {id: 2, parentId: 1}]"},
                "scope": {"express": "Global", "app": "Global", "DB_PASSWORD": "Global", "items": "Local"},
                "explanation": "Function processItems is called with a list of 2 items.",
                "stdout": "Initializing Express App...\nApp initialized.\nConfiguring parameters...\nProcessing items list...\n",
                "stack": ["global", "processItems"]
            },
            {
                "line": 55,
                "code": "    var results = [];",
                "variables": {"express": "<function express>", "app": "<Express Application>", "DB_PASSWORD": "admin123", "items": "[{id: 1, parentId: null}, {id: 2, parentId: 1}]", "results": "[]"},
                "scope": {"express": "Global", "app": "Global", "DB_PASSWORD": "Global", "items": "Local", "results": "Local"},
                "explanation": "Initializes a local variable results array to store matching items.",
                "stdout": "Initializing Express App...\nApp initialized.\nConfiguring parameters...\nProcessing items list...\n",
                "stack": ["global", "processItems"]
            },
            {
                "line": 56,
                "code": "    for (var i = 0; i < items.length; i++) {",
                "variables": {"express": "<function express>", "app": "<Express Application>", "DB_PASSWORD": "admin123", "items": "[{id: 1, parentId: null}, {id: 2, parentId: 1}]", "results": "[]", "i": 0},
                "scope": {"express": "Global", "app": "Global", "DB_PASSWORD": "Global", "items": "Local", "results": "Local", "i": "Local"},
                "explanation": "Outer loop starts. Variable i is initialized to 0.",
                "stdout": "Initializing Express App...\nApp initialized.\nConfiguring parameters...\nProcessing items list...\nOuter Loop: i = 0\n",
                "stack": ["global", "processItems"]
            },
            {
                "line": 57,
                "code": "        for (var j = 0; j < items.length; j++) {",
                "variables": {"express": "<function express>", "app": "<Express Application>", "DB_PASSWORD": "admin123", "items": "[{id: 1, parentId: null}, {id: 2, parentId: 1}]", "results": "[]", "i": 0, "j": 0},
                "scope": {"express": "Global", "app": "Global", "DB_PASSWORD": "Global", "items": "Local", "results": "Local", "i": "Local", "j": "Local"},
                "explanation": "Inner loop starts. Variable j is initialized to 0. O(N^2) complexity starts here.",
                "stdout": "Initializing Express App...\nApp initialized.\nConfiguring parameters...\nProcessing items list...\nOuter Loop: i = 0\n  Inner Loop: j = 0\n",
                "stack": ["global", "processItems"]
            },
            {
                "line": 59,
                "code": "            if (items[i].id == items[j].parentId) {",
                "variables": {"express": "<function express>", "app": "<Express Application>", "DB_PASSWORD": "admin123", "items": "[{id: 1, parentId: null}, {id: 2, parentId: 1}]", "results": "[]", "i": 0, "j": 0},
                "scope": {"express": "Global", "app": "Global", "DB_PASSWORD": "Global", "items": "Local", "results": "Local", "i": "Local", "j": "Local"},
                "explanation": "Compares items[0].id (1) with items[0].parentId (null). Condition evaluates to False.",
                "stdout": "Initializing Express App...\nApp initialized.\nConfiguring parameters...\nProcessing items list...\nOuter Loop: i = 0\n  Inner Loop: j = 0\n",
                "stack": ["global", "processItems"]
            },
            {
                "line": 57,
                "code": "        for (var j = 0; j < items.length; j++) {",
                "variables": {"express": "<function express>", "app": "<Express Application>", "DB_PASSWORD": "admin123", "items": "[{id: 1, parentId: null}, {id: 2, parentId: 1}]", "results": "[]", "i": 0, "j": 1},
                "scope": {"express": "Global", "app": "Global", "DB_PASSWORD": "Global", "items": "Local", "results": "Local", "i": "Local", "j": "Local"},
                "explanation": "Increments j to 1. Inner loop continues.",
                "stdout": "Initializing Express App...\nApp initialized...\nOuter Loop: i = 0\n  Inner Loop: j = 1\n",
                "stack": ["global", "processItems"]
            },
            {
                "line": 59,
                "code": "            if (items[i].id == items[j].parentId) {",
                "variables": {"express": "<function express>", "app": "<Express Application>", "DB_PASSWORD": "admin123", "items": "[{id: 1, parentId: null}, {id: 2, parentId: 1}]", "results": "[]", "i": 0, "j": 1},
                "scope": {"express": "Global", "app": "Global", "DB_PASSWORD": "Global", "items": "Local", "results": "Local", "i": "Local", "j": "Local"},
                "explanation": "Compares items[0].id (1) with items[1].parentId (1). Condition evaluates to True.",
                "stdout": "Initializing Express App...\nApp initialized...\nOuter Loop: i = 0\n  Inner Loop: j = 1\n  Match found: item 0 id matches item 1 parentId.\n",
                "stack": ["global", "processItems"]
            },
            {
                "line": 60,
                "code": "                results.push(items[i]);",
                "variables": {"express": "<function express>", "app": "<Express Application>", "DB_PASSWORD": "admin123", "items": "[{id: 1, parentId: null}, {id: 2, parentId: 1}]", "results": "[{id: 1, parentId: null}]", "i": 0, "j": 1},
                "scope": {"express": "Global", "app": "Global", "DB_PASSWORD": "Global", "items": "Local", "results": "Local", "i": "Local", "j": "Local"},
                "explanation": "Pushes items[0] ({id: 1, parentId: null}) to results because it has a child.",
                "stdout": "Initializing Express App...\nApp initialized...\nOuter Loop: i = 0\n  Inner Loop: j = 1\n  Match found: item 0 id matches item 1 parentId.\n  Pushed item to results.\n",
                "stack": ["global", "processItems"]
            },
            {
                "line": 64,
                "code": "    return results;",
                "variables": {"express": "<function express>", "app": "<Express Application>", "DB_PASSWORD": "admin123", "items": "[{id: 1, parentId: null}, {id: 2, parentId: 1}]", "results": "[{id: 1, parentId: null}]", "i": 1},
                "scope": {"express": "Global", "app": "Global", "DB_PASSWORD": "Global", "items": "Local", "results": "Local", "i": "Local"},
                "explanation": "Finishes checking items and returns the results list.",
                "stdout": "Initializing Express App...\nApp initialized...\nOuter Loop: i = 0\n  Inner Loop: j = 1\n  Match found: item 0 id matches item 1 parentId.\n  Pushed item to results.\nProcessing complete.\n",
                "stack": ["global", "processItems"]
            }
        ],
        "returnValue": "[{id: 1, parentId: null}]",
        "consoleOutput": "Returned results: [{id: 1, parentId: null}]"
    },
    "Java": {
        "steps": [
            {
                "line": 70,
                "code": "    private String dbPassword = \"secret123\";  // hardcoded",
                "variables": {"dbPassword": "secret123"},
                "scope": {"dbPassword": "Local (Instance)"},
                "explanation": "Initializes member variable dbPassword with hardcoded secret.",
                "stdout": "UserService instantiated.\n",
                "stack": ["UserService.<init>"]
            },
            {
                "line": 72,
                "code": "    public String getUserData(String userId) {",
                "variables": {"dbPassword": "secret123", "userId": "101"},
                "scope": {"dbPassword": "Local (Instance)", "userId": "Local"},
                "explanation": "getUserData called with userId = '101'.",
                "stdout": "UserService instantiated.\nFetching data for user: 101\n",
                "stack": ["UserService.getUserData"]
            },
            {
                "line": 73,
                "code": "        try {",
                "variables": {"dbPassword": "secret123", "userId": "101"},
                "scope": {"dbPassword": "Local (Instance)", "userId": "Local"},
                "explanation": "Enters try block for exception handling.",
                "stdout": "UserService instantiated.\nFetching data for user: 101\n",
                "stack": ["UserService.getUserData"]
            },
            {
                "line": 75,
                "code": "            String query = \"SELECT * FROM users WHERE id = \" + userId;",
                "variables": {"dbPassword": "secret123", "userId": "101", "query": "SELECT * FROM users WHERE id = 101"},
                "scope": {"dbPassword": "Local (Instance)", "userId": "Local", "query": "Local"},
                "explanation": "Constructs the SQL query string using vulnerable concatenation.",
                "stdout": "UserService instantiated.\nFetching data for user: 101\nQuery prepared.\n",
                "stack": ["UserService.getUserData"]
            },
            {
                "line": 76,
                "code": "            ResultSet rs = executeQuery(query);",
                "variables": {"dbPassword": "secret123", "userId": "101", "query": "SELECT * FROM users WHERE id = 101", "rs": "<ResultSet object>"},
                "scope": {"dbPassword": "Local (Instance)", "userId": "Local", "query": "Local", "rs": "Local"},
                "explanation": "Executes query and retrieves ResultSet.",
                "stdout": "UserService instantiated.\nFetching data for user: 101\nQuery prepared.\nQuery executed.\n",
                "stack": ["UserService.getUserData"]
            },
            {
                "line": 77,
                "code": "            String data = \"\";",
                "variables": {"dbPassword": "secret123", "userId": "101", "query": "SELECT * FROM users WHERE id = 101", "rs": "<ResultSet object>", "data": ""},
                "scope": {"dbPassword": "Local (Instance)", "userId": "Local", "query": "Local", "rs": "Local", "data": "Local"},
                "explanation": "Initializes return buffer data to empty String.",
                "stdout": "UserService instantiated.\nFetching data for user: 101\nQuery prepared.\nQuery executed.\n",
                "stack": ["UserService.getUserData"]
            },
            {
                "line": 78,
                "code": "            while (rs.next()) {",
                "variables": {"dbPassword": "secret123", "userId": "101", "query": "SELECT * FROM users WHERE id = 101", "rs": "<ResultSet object>", "data": ""},
                "scope": {"dbPassword": "Local (Instance)", "userId": "Local", "query": "Local", "rs": "Local", "data": "Local"},
                "explanation": "Retrieves first row of ResultSet. Evaluates to True.",
                "stdout": "UserService instantiated.\nFetching data for user: 101\nQuery prepared.\nQuery executed.\nRow fetched.\n",
                "stack": ["UserService.getUserData"]
            },
            {
                "line": 79,
                "code": "                data = data + rs.getString(\"name\") + \",\";  // string concatenation in loop",
                "variables": {"dbPassword": "secret123", "userId": "101", "query": "SELECT * FROM users WHERE id = 101", "rs": "<ResultSet object>", "data": "Alice,"},
                "scope": {"dbPassword": "Local (Instance)", "userId": "Local", "query": "Local", "rs": "Local", "data": "Local"},
                "explanation": "Appends user name 'Alice' to buffer. Warning: N+1 string copies in memory.",
                "stdout": "UserService instantiated.\nFetching data for user: 101\nQuery prepared.\nQuery executed.\nRow fetched.\nAppended Alice.\n",
                "stack": ["UserService.getUserData"]
            },
            {
                "line": 78,
                "code": "            while (rs.next()) {",
                "variables": {"dbPassword": "secret123", "userId": "101", "query": "SELECT * FROM users WHERE id = 101", "rs": "<ResultSet object>", "data": "Alice,"},
                "scope": {"dbPassword": "Local (Instance)", "userId": "Local", "query": "Local", "rs": "Local", "data": "Local"},
                "explanation": "Checks for next row. Evaluates to False (end of result set).",
                "stdout": "UserService instantiated.\nFetching data for user: 101\nQuery prepared.\nQuery executed.\nRow fetched.\nAppended Alice.\n",
                "stack": ["UserService.getUserData"]
            },
            {
                "line": 81,
                "code": "            return data;",
                "variables": {"dbPassword": "secret123", "userId": "101", "query": "SELECT * FROM users WHERE id = 101", "rs": "<ResultSet object>", "data": "Alice,"},
                "scope": {"dbPassword": "Local (Instance)", "userId": "Local", "query": "Local", "rs": "Local", "data": "Local"},
                "explanation": "Returns accumulated string 'Alice,' from the function.",
                "stdout": "UserService instantiated.\nFetching data for user: 101\nQuery prepared.\nQuery executed.\nRow fetched.\nAppended Alice.\nReturning payload.\n",
                "stack": ["UserService.getUserData"]
            }
        ],
        "returnValue": "\"Alice,\"",
        "consoleOutput": "Successfully queried. Returned: \"Alice,\""
    }
}


import html
import re
import ast
import json

COLORS = [
    '#58a6ff',  # blue
    '#bc8cff',  # purple
    '#7ee787',  # green
    '#ff7b72',  # red/pink
    '#ffa657',  # orange
    '#f2cc60',  # yellow
    '#56e3e0'   # cyan
]

def get_object_color_python(obj_id):
    digits = re.findall(r'\d+', obj_id)
    num = int(digits[0]) if digits else 0
    return COLORS[num % len(COLORS)]

def clean_and_parse_value(val_str):
    if not isinstance(val_str, str):
        return val_str
    
    val_str = val_str.strip()
    if not val_str:
        return ""
        
    try:
        return ast.literal_eval(val_str)
    except Exception:
        pass
        
    try:
        return json.loads(val_str)
    except Exception:
        pass
        
    try:
        py_str = val_str
        py_str = re.sub(r'\bnull\b', 'None', py_str)
        py_str = re.sub(r'\btrue\b', 'True', py_str)
        py_str = re.sub(r'\bfalse\b', 'False', py_str)
        py_str = re.sub(r'(\b\w+\b)\s*:', r'"\1":', py_str)
        return ast.literal_eval(py_str)
    except Exception:
        pass
        
    return val_str

def build_stack_and_heap(variables, scopes, stack_frames):
    heap = {}
    next_heap_id = 1
    
    parsed_vars = {}
    for name, val_str in variables.items():
        parsed_vars[name] = clean_and_parse_value(val_str)
        
    def is_heap_object(val):
        return isinstance(val, (list, tuple, dict, set))
        
    def add_to_heap(val):
        nonlocal next_heap_id
        obj_id = f"obj_{next_heap_id}"
        next_heap_id += 1
        
        if isinstance(val, list):
            resolved_list = []
            for item in val:
                if is_heap_object(item):
                    resolved_list.append({"type": "ref", "ref": add_to_heap(item)})
                else:
                    resolved_list.append({"type": "val", "value": item})
            heap[obj_id] = {
                "id": obj_id,
                "type": "list",
                "data": resolved_list
            }
        elif isinstance(val, tuple):
            resolved_tuple = []
            for item in val:
                if is_heap_object(item):
                    resolved_tuple.append({"type": "ref", "ref": add_to_heap(item)})
                else:
                    resolved_tuple.append({"type": "val", "value": item})
            heap[obj_id] = {
                "id": obj_id,
                "type": "tuple",
                "data": resolved_tuple
            }
        elif isinstance(val, set):
            resolved_set = []
            for item in val:
                if is_heap_object(item):
                    resolved_set.append({"type": "ref", "ref": add_to_heap(item)})
                else:
                    resolved_set.append({"type": "val", "value": item})
            heap[obj_id] = {
                "id": obj_id,
                "type": "set",
                "data": resolved_set
            }
        elif isinstance(val, dict):
            resolved_dict = {}
            for k, v in val.items():
                if is_heap_object(v):
                    resolved_dict[k] = {"type": "ref", "ref": add_to_heap(v)}
                else:
                    resolved_dict[k] = {"type": "val", "value": v}
            heap[obj_id] = {
                "id": obj_id,
                "type": "dict",
                "data": resolved_dict
            }
            
        return obj_id

    frames_list = []
    frames = list(stack_frames) if stack_frames else ["<module>"]
    
    global_frame_name = frames[0]
    local_frame_name = frames[-1] if len(frames) > 1 else None
    
    global_vars = {}
    local_vars = {}
    
    for name, val in parsed_vars.items():
        scope = scopes.get(name, "Local")
        
        if is_heap_object(val):
            ref_id = add_to_heap(val)
            entry = {"type": "ref", "ref": ref_id}
        else:
            entry = {"type": "val", "value": val}
            
        if scope.lower() == "global" or not local_frame_name:
            global_vars[name] = entry
        else:
            local_vars[name] = entry
            
    frames_list.append({
        "name": global_frame_name,
        "is_global": True,
        "variables": global_vars
    })
    
    for f in frames[1:-1]:
        frames_list.append({
            "name": f,
            "is_global": False,
            "variables": {}
        })
        
    if local_frame_name:
        frames_list.append({
            "name": local_frame_name,
            "is_global": False,
            "variables": local_vars
        })
        
    return frames_list, heap

def render_stack_and_heap_html(frames_list, heap):
    frame_cards = []
    for idx, frame in enumerate(frames_list):
        is_active = (idx == len(frames_list) - 1)
        active_class = "frame-card active" if is_active else "frame-card"
        
        frame_title_class = "frame-title global" if frame["is_global"] else "frame-title"
        frame_type_label = "Global frame" if frame["is_global"] else f"{frame['name']} frame"
        
        rows = []
        for var_name, entry in frame["variables"].items():
            if entry["type"] == "ref":
                obj_id = entry["ref"]
                obj_color = get_object_color_python(obj_id)
                val_html = f'<div class="pointer-anchor" id="anchor-{frame["name"]}-{var_name}" data-target="{obj_id}" style="background-color: {obj_color}; border-color: {obj_color};"></div>'
            else:
                val = entry["value"]
                if isinstance(val, str):
                    val_escaped = html.escape(f"'{val}'" if not (val.startswith("'") or val.startswith('"')) else val)
                else:
                    val_escaped = html.escape(str(val))
                val_html = f'<span class="var-value">{val_escaped}</span>'
                
            rows.append(f"""
            <tr>
                <td class="var-name">{html.escape(var_name)}</td>
                <td style="position: relative;">{val_html}</td>
            </tr>
            """)
            
        variables_table = ""
        if rows:
            variables_table = f"""
            <table class="variables-table">
                {"".join(rows)}
            </table>
            """
        else:
            variables_table = '<div style="color: #8b949e; font-style: italic; font-size: 0.75rem; padding: 4px;">No variables in scope.</div>'
            
        frame_cards.append(f"""
        <div class="{active_class}">
            <div class="{frame_title_class}">{html.escape(frame_type_label)}</div>
            {variables_table}
        </div>
        """)
        
    heap_cards = []
    for obj_id, obj in heap.items():
        obj_color = get_object_color_python(obj_id)
        
        if obj["type"] in ["list", "tuple", "set"]:
            items_html = []
            for idx, item in enumerate(obj["data"]):
                if item["type"] == "ref":
                    nested_obj_id = item["ref"]
                    nested_color = get_object_color_python(nested_obj_id)
                    val_html = f'<div class="pointer-anchor" id="anchor-{obj_id}-{idx}" data-target="{nested_obj_id}" style="background-color: {nested_color}; border-color: {nested_color}; margin: 2px 0;"></div>'
                else:
                    val_escaped = html.escape(str(item["value"]))
                    val_html = f'<span class="sequence-val">{val_escaped}</span>'
                    
                items_html.append(f"""
                <div class="sequence-item">
                    <div class="sequence-index">{idx}</div>
                    {val_html}
                </div>
                """)
                
            content_html = f"""
            <div class="sequence-container">
                {"".join(items_html) if items_html else '<span style="color:#8b949e; font-style:italic; font-size:0.75rem;">empty</span>'}
            </div>
            """
        elif obj["type"] == "dict":
            rows = []
            for k, item in obj["data"].items():
                if item["type"] == "ref":
                    nested_obj_id = item["ref"]
                    nested_color = get_object_color_python(nested_obj_id)
                    val_html = f'<div class="pointer-anchor" id="anchor-{obj_id}-{k}" data-target="{nested_obj_id}" style="background-color: {nested_color}; border-color: {nested_color};"></div>'
                else:
                    val_escaped = html.escape(str(item["value"]))
                    val_html = f'<span class="dict-val">{val_escaped}</span>'
                    
                rows.append(f"""
                <tr>
                    <td class="dict-key">{html.escape(str(k))}</td>
                    <td style="position: relative;">{val_html}</td>
                </tr>
                """)
                
            content_html = f"""
            <table class="dict-table">
                {"".join(rows) if rows else '<tr><td style="color:#8b949e; font-style:italic; font-size:0.75rem; text-align:center;">empty</td></tr>'}
            </table>
            """
            
        heap_cards.append(f"""
        <div class="heap-obj-card" id="heap-obj-{obj_id}" style="border-color: {obj_color};">
            <div class="heap-obj-header">
                <span>{obj["type"]}</span>
                <span class="heap-obj-id">id={obj_id.split('_')[1]}</span>
            </div>
            {content_html}
        </div>
        """)

    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
      body {
        background-color: transparent;
        color: #e6edf3;
        font-family: 'Plus Jakarta Sans', sans-serif;
        margin: 0;
        padding: 5px;
        overflow-x: hidden;
      }
      
      ::-webkit-scrollbar { width: 5px; height: 5px; }
      ::-webkit-scrollbar-track { background: transparent; }
      ::-webkit-scrollbar-thumb { background: rgba(255, 255, 255, 0.1); border-radius: 4px; }
      ::-webkit-scrollbar-thumb:hover { background: rgba(255, 255, 255, 0.2); }

      #visualizer-container {
        position: relative;
        display: flex;
        gap: 60px;
        width: 100%;
        min-height: 350px;
        box-sizing: border-box;
      }
      
      .column {
        display: flex;
        flex-direction: column;
        gap: 12px;
        z-index: 20;
        max-height: 380px;
        overflow-y: auto;
        padding-right: 5px;
      }
      .stack-column {
        width: 44%;
      }
      .heap-column {
        width: 46%;
      }
      
      .column-title {
        font-size: 0.75rem;
        font-weight: 700;
        color: #8b949e;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 2px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        padding-bottom: 5px;
        position: sticky;
        top: 0;
        background: #0b0d13;
        z-index: 40;
      }
      
      .frame-card {
        background: rgba(22, 27, 34, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 8px;
        padding: 8px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.12);
        position: relative;
        transition: all 0.2s ease;
      }
      .frame-card.active {
        border-color: rgba(88, 166, 255, 0.35);
        background: rgba(22, 27, 34, 0.7);
        box-shadow: 0 4px 14px rgba(31, 111, 235, 0.12);
      }
      
      .frame-title {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        font-weight: 600;
        color: #58a6ff;
        margin-bottom: 6px;
      }
      .frame-title.global {
        color: #bc8cff;
      }
      
      .variables-table {
        width: 100%;
        border-collapse: collapse;
      }
      .variables-table td {
        padding: 4px 6px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.04);
      }
      .variables-table tr:last-child td {
        border-bottom: none;
      }
      
      .var-name {
        color: #8b949e;
        font-weight: 500;
        width: 40%;
      }
      .var-value {
        color: #f2cc60;
        word-break: break-all;
      }
      
      .pointer-anchor {
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        border: 2px solid #0b0d13;
        cursor: pointer;
        vertical-align: middle;
        transition: all 0.2s ease;
        position: relative;
        z-index: 30;
      }
      .pointer-anchor:hover {
        transform: scale(1.35);
      }
      
      .heap-obj-card {
        background: rgba(22, 27, 34, 0.7);
        border: 2px solid rgba(255, 255, 255, 0.08);
        border-radius: 8px;
        padding: 6px 8px;
        min-width: 100px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15);
        transition: all 0.25s ease;
        position: relative;
      }
      .heap-obj-header {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.65rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        color: #8b949e;
        margin-bottom: 6px;
        display: flex;
        justify-content: space-between;
      }
      .heap-obj-id {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.62rem;
        color: rgba(255, 255, 255, 0.3);
      }
      
      .sequence-container {
        display: flex;
        gap: 3px;
        flex-wrap: wrap;
      }
      .sequence-item {
        display: flex;
        flex-direction: column;
        align-items: center;
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 4px;
        background: rgba(8, 10, 15, 0.5);
        min-width: 26px;
      }
      .sequence-index {
        font-size: 0.58rem;
        color: rgba(255, 255, 255, 0.3);
        border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        width: 100%;
        text-align: center;
        padding: 1px 0;
        background: rgba(255, 255, 255, 0.02);
      }
      .sequence-val {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        padding: 2px 4px;
        color: #a5d6ff;
      }
      
      .dict-table {
        width: 100%;
        border-collapse: collapse;
      }
      .dict-table td {
        padding: 3px 5px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        border: 1px solid rgba(255, 255, 255, 0.04);
      }
      .dict-key {
        color: #ff7b72;
        background: rgba(255, 255, 255, 0.01);
      }
      .dict-val {
        color: #a5d6ff;
      }
      
      .heap-obj-card.highlighted {
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35);
        background: rgba(22, 27, 34, 0.85);
      }
      .pointer-anchor.highlighted {
        transform: scale(1.35);
      }
      .connection-line {
        transition: stroke-width 0.15s, opacity 0.15s;
        opacity: 0.45;
      }
      .connection-line.highlighted {
        stroke-width: 3.0;
        opacity: 0.95;
      }
    </style>
    </head>
    <body>

    <div id="visualizer-container">
      <svg id="visualizer-svg" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 10;"></svg>
      
      <div class="column stack-column">
        <div class="column-title">Stack Frames</div>
        __FRAMES_HTML__
      </div>
      
      <div class="column heap-column">
        <div class="column-title">Heap Objects</div>
        __HEAP_HTML__
      </div>
    </div>

    <script>
      const COLORS = ['#58a6ff', '#bc8cff', '#7ee787', '#ff7b72', '#ffa657', '#f2cc60', '#56e3e0'];
      
      function getObjectColor(id) {
          const num = parseInt(id.replace(/\D/g, '')) || 0;
          return COLORS[num % COLORS.length];
      }

      function drawArrows() {
          const svg = document.getElementById('visualizer-svg');
          svg.innerHTML = ''; 
          
          const container = document.getElementById('visualizer-container');
          const containerRect = container.getBoundingClientRect();
          
          const defs = document.createElementNS('http://www.w3.org/2000/svg', 'defs');
          svg.appendChild(defs);
          
          const anchors = document.querySelectorAll('.pointer-anchor');
          anchors.forEach(anchor => {
              const targetId = anchor.getAttribute('data-target');
              const targetEl = document.getElementById('heap-obj-' + targetId);
              if (!targetEl) return;
              
              const anchorRect = anchor.getBoundingClientRect();
              const targetRect = targetEl.getBoundingClientRect();
              
              const x1 = anchorRect.left + anchorRect.width / 2 - containerRect.left;
              const y1 = anchorRect.top + anchorRect.height / 2 - containerRect.top;
              
              const x2 = targetRect.left - containerRect.left;
              const y2 = targetRect.top + targetRect.height / 2 - containerRect.top;
              
              const color = getObjectColor(targetId);
              
              const marker = document.createElementNS('http://www.w3.org/2000/svg', 'marker');
              marker.setAttribute('id', 'arrowhead-' + targetId);
              marker.setAttribute('markerWidth', '5');
              marker.setAttribute('markerHeight', '5');
              marker.setAttribute('refX', '4');
              marker.setAttribute('refY', '2.5');
              marker.setAttribute('orient', 'auto');
              
              const markerPath = document.createElementNS('http://www.w3.org/2000/svg', 'path');
              markerPath.setAttribute('d', 'M0,0 L0,5 L5,2.5 Z');
              markerPath.setAttribute('fill', color);
              marker.appendChild(markerPath);
              defs.appendChild(marker);
              
              const dx = Math.abs(x2 - x1);
              const cpOffset = Math.min(80, dx * 0.45);
              const d = 'M ' + x1 + ' ' + y1 + ' C ' + (x1 + cpOffset) + ' ' + y1 + ', ' + (x2 - cpOffset) + ' ' + y2 + ', ' + x2 + ' ' + y2;
              
              const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
              path.setAttribute('d', d);
              path.setAttribute('stroke', color);
              path.setAttribute('stroke-width', '1.8');
              path.setAttribute('fill', 'none');
              path.setAttribute('marker-end', 'url(#arrowhead-' + targetId + ')');
              path.setAttribute('class', 'connection-line line-' + targetId);
              
              svg.appendChild(path);
          });
      }
      
      function highlightObject(targetId) {
          const targetEl = document.getElementById('heap-obj-' + targetId);
          if (targetEl) {
              targetEl.classList.add('highlighted');
              targetEl.style.borderColor = getObjectColor(targetId);
              targetEl.style.boxShadow = '0 4px 12px ' + getObjectColor(targetId) + '30';
          }
          document.querySelectorAll('.line-' + targetId).forEach(line => {
              line.classList.add('highlighted');
          });
          document.querySelectorAll('.pointer-anchor[data-target="' + targetId + '"]').forEach(anchor => {
              anchor.classList.add('highlighted');
              anchor.style.boxShadow = '0 0 8px ' + getObjectColor(targetId);
          });
      }
      
      function unhighlightObject(targetId) {
          const targetEl = document.getElementById('heap-obj-' + targetId);
          if (targetEl) {
              targetEl.classList.remove('highlighted');
              targetEl.style.boxShadow = '';
              targetEl.style.borderColor = '';
          }
          document.querySelectorAll('.line-' + targetId).forEach(line => {
              line.classList.remove('highlighted');
          });
          document.querySelectorAll('.pointer-anchor[data-target="' + targetId + '"]').forEach(anchor => {
              anchor.classList.remove('highlighted');
              anchor.style.boxShadow = '';
          });
      }
      
      function setupListeners() {
          document.querySelectorAll('.pointer-anchor').forEach(anchor => {
              const targetId = anchor.getAttribute('data-target');
              anchor.replaceWith(anchor.cloneNode(true));
          });
          
          document.querySelectorAll('.pointer-anchor').forEach(anchor => {
              const targetId = anchor.getAttribute('data-target');
              anchor.addEventListener('mouseenter', () => highlightObject(targetId));
              anchor.addEventListener('mouseleave', () => unhighlightObject(targetId));
          });
          
          document.querySelectorAll('.heap-obj-card').forEach(card => {
              const targetId = card.id.replace('heap-obj-', '');
              card.addEventListener('mouseenter', () => highlightObject(targetId));
              card.addEventListener('mouseleave', () => unhighlightObject(targetId));
          });
          
          document.querySelectorAll('.column').forEach(col => {
              col.addEventListener('scroll', drawArrows);
          });
      }
      
      document.addEventListener('DOMContentLoaded', () => {
          setTimeout(() => {
              drawArrows();
              setupListeners();
          }, 50);
      });
      
      window.addEventListener('resize', drawArrows);
      window.addEventListener('load', () => {
          setTimeout(() => {
              drawArrows();
              setupListeners();
          }, 100);
      });
      
      setTimeout(() => {
          drawArrows();
          setupListeners();
      }, 200);
      setTimeout(() => {
          drawArrows();
          setupListeners();
      }, 500);
    </script>
    </body>
    </html>
    """
    
    frames_html = "".join(frame_cards)
    heap_html = "".join(heap_cards) if heap_cards else '<div style="color: #8b949e; font-style: italic; font-size: 0.75rem; padding: 10px;">No heap objects. Primitives are stored inline in stack frames.</div>'
    
    return html_template.replace("__FRAMES_HTML__", frames_html).replace("__HEAP_HTML__", heap_html)


def show():
    st.markdown("## 🐛 Visual Code Flow Debugger")
    st.markdown('<div style="color:#8b949e;margin-bottom:1.5rem;font-size:0.95rem;">Trace code execution flow interactively. Inspect variables, scopes, and call stacks frame-by-frame.</div>', unsafe_allow_html=True)

    # ── Session State Initializer ─────────────────────────────────────────────
    if "dbg_code_custom_val" not in st.session_state:
        st.session_state["dbg_code_custom_val"] = ""
    if "dbg_use_sample_val" not in st.session_state:
        st.session_state["dbg_use_sample_val"] = False
    if "dbg_code_active" not in st.session_state:
        st.session_state["dbg_code_active"] = ""

    # Sync values from widget state if present (before they get destroyed in debug mode)
    if "dbg_code_custom" in st.session_state:
        st.session_state["dbg_code_custom_val"] = st.session_state["dbg_code_custom"]
    if "dbg_use_sample" in st.session_state:
        st.session_state["dbg_use_sample_val"] = st.session_state["dbg_use_sample"]

    if "dbg_lang" not in st.session_state:
        st.session_state["dbg_lang"] = "Python"
    if "dbg_steps" not in st.session_state:
        st.session_state["dbg_steps"] = []
    if "dbg_step_idx" not in st.session_state:
        st.session_state["dbg_step_idx"] = 0
    if "dbg_playing" not in st.session_state:
        st.session_state["dbg_playing"] = False
    if "dbg_speed" not in st.session_state:
        st.session_state["dbg_speed"] = 1.0
    if "dbg_console" not in st.session_state:
        st.session_state["dbg_console"] = ""
    if "dbg_return" not in st.session_state:
        st.session_state["dbg_return"] = None
    if "dbg_inputs" not in st.session_state:
        st.session_state["dbg_inputs"] = ""
    if "dbg_is_active" not in st.session_state:
        st.session_state["dbg_is_active"] = False

    # Synchronize code from review page on first load
    review_code_exists = "last_code" in st.session_state and st.session_state["last_code"]
    if review_code_exists and not st.session_state["dbg_code_custom_val"]:
        st.session_state["dbg_code_custom_val"] = st.session_state["last_code"]
        st.session_state["dbg_lang"] = st.session_state.get("last_lang", "Python")

    # ── MODE 1: EDITOR MODE (Not Active Debugging) ───────────────────────────
    if not st.session_state["dbg_is_active"]:
        col_input, col_config = st.columns([5, 3], gap="large")

        with col_input:
            with st.container(border=True):
                st.markdown("<div style='font-weight:600;font-size:1.05rem;color:#58a6ff;margin-bottom:12px;'>✏️ SOURCE CODE EDITOR</div>", unsafe_allow_html=True)
                
                lang = st.selectbox("Language Mode", ["Python", "JavaScript", "Java", "TypeScript", "Go", "C++"], index=["Python", "JavaScript", "Java", "TypeScript", "Go", "C++"].index(st.session_state["dbg_lang"]))
                st.session_state["dbg_lang"] = lang

                use_sample = st.toggle("Load sample buggy code for debugging", value=st.session_state["dbg_use_sample_val"], key="dbg_use_sample")

                # Handle distinct keys to avoid text_area reset lags
                if use_sample:
                    code_val = SAMPLE_CODE.get(lang, "")
                    text_key = "dbg_code_sample"
                else:
                    code_val = st.session_state.get("dbg_code_custom_val", "")
                    text_key = "dbg_code_custom"

                code_to_debug = st.text_area(
                    "Code Area",
                    value=code_val,
                    height=280,
                    placeholder="Type or paste your source code here to trace...",
                    label_visibility="collapsed",
                    key=text_key
                )
                

        with col_config:
            with st.container(border=True):
                st.markdown("<div style='font-weight:600;font-size:1.05rem;color:#bc8cff;margin-bottom:12px;'>⚙️ DEBUGGER OPTIONS</div>", unsafe_allow_html=True)
                
                inputs_val = st.text_input("Inputs / Function Arguments", value=st.session_state["dbg_inputs"], placeholder="e.g. username='admin', password='123'")
                st.session_state["dbg_inputs"] = inputs_val
                
                st.markdown("<div style='margin-top:10px;color:#8b949e;font-size:0.8rem;'>If using live Ollama simulation, make sure it is running on http://localhost:11434</div>", unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                init_btn = st.button("🚀 Start Debugging Session", use_container_width=True)

        # ── Trigger Initialization ──
        if init_btn:
            active_code = SAMPLE_CODE.get(lang, "") if use_sample else code_to_debug.strip()
            if not active_code.strip():
                st.warning("Please enter some code to debug first!")
                return

            st.session_state["dbg_step_idx"] = 0
            st.session_state["dbg_playing"] = False
            st.session_state["dbg_code_active"] = active_code

            # Check if pre-baked is available for sample code
            if use_sample and lang in PRE_BAKED_TRACES:
                trace = PRE_BAKED_TRACES[lang]
                st.session_state["dbg_steps"] = trace["steps"]
                st.session_state["dbg_return"] = trace.get("returnValue", None)
                st.session_state["dbg_console"] = trace.get("consoleOutput", "")
                st.session_state["dbg_is_active"] = True
                st.rerun()
            else:
                model = st.session_state.get("selected_model", "qwen2:1.5b")
                with st.spinner("AI is parsing execution blocks and generating code trace..."):
                    trace = step_debugger(active_code, lang, inputs_val, model=model)
                
                if trace and "steps" in trace and trace["steps"]:
                    st.session_state["dbg_steps"] = trace["steps"]
                    st.session_state["dbg_return"] = trace.get("returnValue", None)
                    st.session_state["dbg_console"] = trace.get("consoleOutput", "")
                    st.session_state["dbg_is_active"] = True
                    st.rerun()
                else:
                    err_msg = "Failed to generate trace. Ensure Ollama is running, or check for syntax issues."
                    if trace and "summary" in trace:
                        err_msg += f"\n\nDetails: {trace['summary']}"
                    st.error(err_msg)

    # ── MODE 2: ACTIVE DEBUG MODE (Step-by-Step Visualization) ────────────────
    else:
        steps = st.session_state["dbg_steps"]
        step_idx = st.session_state["dbg_step_idx"]
        current_step = steps[step_idx]
        lang = st.session_state["dbg_lang"]
        
        # ── Title bar with active state info ──
        c_title1, c_title2 = st.columns([3, 1])
        with c_title1:
            st.markdown(f"**🔴 Debugging Session Active** — *Language: {lang}*")
        with c_title2:
            if st.button("✏️ Edit Code / Exit", use_container_width=True):
                st.session_state["dbg_is_active"] = False
                st.session_state["dbg_playing"] = False
                st.rerun()

        st.markdown("<hr style='margin:10px 0; opacity:0.15;'>", unsafe_allow_html=True)
        
        col_left, col_right = st.columns([5, 4], gap="large")

        # ── Left Column: Code Editor & Viewer Card ──
        with col_left:
            progress_pct = int(((step_idx + 1) / len(steps)) * 100)
            st.markdown(f"""
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
                <span style="font-weight:600;font-size:0.95rem;color:#58a6ff;display:flex;align-items:center;gap:6px;">
                    <span>📄 INTERACTIVE CODE VIEWER</span>
                </span>
                <span style="font-size:0.82rem;color:#8b949e;font-family:'Plus Jakarta Sans',sans-serif;">Step <b>{step_idx + 1}</b> / <b>{len(steps)}</b> ({progress_pct}%)</span>
            </div>
            """, unsafe_allow_html=True)

            # Thin progress bar directly under title
            st.progress((step_idx + 1) / len(steps))

            # Reconstruct code with active line highlighting
            # Load from active code
            code_source = st.session_state.get("dbg_code_active", "")
            code_lines = code_source.split("\n")
            html_lines = []
            
            for idx, line_content in enumerate(code_lines):
                line_num = idx + 1
                is_active = (line_num == current_step["line"])
                active_class = "dbg-line dbg-line-active" if is_active else "dbg-line"
                
                # Replace spaces with &nbsp; to preserve indentation in HTML
                indent_len = len(line_content) - len(line_content.lstrip())
                spaced_content = "&nbsp;" * indent_len + line_content.lstrip()
                
                # Clean html characters
                spaced_content = spaced_content.replace("<", "&lt;").replace(">", "&gt;")
                
                html_lines.append(
                    f'<div class="{active_class}">'
                    f'<span class="dbg-line-num">{line_num}</span>'
                    f'<span>{spaced_content}</span>'
                    f'</div>'
                )

            code_html = f'<div class="dbg-code-card">{"".join(html_lines)}</div>'
            st.markdown(code_html, unsafe_allow_html=True)

            # ── Controls Bar Directly Below Code Viewer ──
            st.markdown("<div style='margin-top:12px;'></div>", unsafe_allow_html=True)
            ctrl_cols = st.columns([1.1, 1.1, 1.3, 1.3, 0.4, 2.2])
            
            with ctrl_cols[0]:
                if st.button("⏮ Reset", use_container_width=True, key="btn_reset"):
                    st.session_state["dbg_step_idx"] = 0
                    st.session_state["dbg_playing"] = False
                    st.rerun()
                    
            with ctrl_cols[1]:
                back_disabled = (step_idx == 0)
                if st.button("◀ Back", disabled=back_disabled, use_container_width=True, key="btn_back"):
                    st.session_state["dbg_step_idx"] -= 1
                    st.session_state["dbg_playing"] = False
                    st.rerun()
                    
            with ctrl_cols[2]:
                play_label = "⏸ Pause" if st.session_state["dbg_playing"] else "▶ Play"
                if st.button(play_label, use_container_width=True, key="btn_play"):
                    st.session_state["dbg_playing"] = not st.session_state["dbg_playing"]
                    st.rerun()
                    
            with ctrl_cols[3]:
                next_disabled = (step_idx == len(steps) - 1)
                if st.button("Step ▶", disabled=next_disabled, use_container_width=True, key="btn_step"):
                    st.session_state["dbg_step_idx"] += 1
                    st.session_state["dbg_playing"] = False
                    st.rerun()
                    
            # ctrl_cols[4] is spacer
                    
            with ctrl_cols[5]:
                speed = st.selectbox(
                    "Playback Speed",
                    options=[0.25, 0.5, 1.0, 1.5, 2.0, 3.0],
                    index=[0.25, 0.5, 1.0, 1.5, 2.0, 3.0].index(st.session_state["dbg_speed"]),
                    format_func=lambda x: f"⏱️  {x}s / step",
                    label_visibility="collapsed",
                    key="dbg_speed_selector"
                )
                st.session_state["dbg_speed"] = speed

            # Simulated Terminal below Controls
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("""
            <div style="font-weight:600;margin-bottom:6px;font-size:0.9rem;color:#8b949e;display:flex;align-items:center;gap:6px;">
                <span>💻 TERMINAL STDOUT</span>
            </div>
            """, unsafe_allow_html=True)
            
            step_stdout = current_step.get("stdout", "")
            if step_stdout:
                stdout_html = step_stdout.replace("\n", "<br>")
                st.markdown(f'<div class="dbg-terminal">{stdout_html}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="dbg-terminal"><span class="dbg-terminal-empty">No console output generated yet.</span></div>', unsafe_allow_html=True)

        # ── Right Column: Visual Debugging Card ──
        with col_right:
            st.markdown("""
            <div style="font-weight:600;margin-bottom:8px;font-size:0.95rem;color:#bc8cff;display:flex;align-items:center;gap:6px;">
                <span>🐞 VISUAL DEBUGGING STATE</span>
            </div>
            """, unsafe_allow_html=True)
            
            # Show AI Explanation prominently at the top
            st.markdown(f"""
            <div style="background:rgba(22, 27, 34, 0.45);backdrop-filter:blur(12px);border:1px solid rgba(255, 255, 255, 0.08);border-radius:12px;padding:14px;margin-bottom:12px;">
                <div style="color:#58a6ff;font-size:0.75rem;font-weight:600;margin-bottom:4px;letter-spacing:0.05em;">💡 AI EXPLANATION</div>
                <div style="font-size:0.88rem;color:#e6edf3;line-height:1.4;">
                    <b>Line {current_step['line']}:</b> {current_step.get('explanation', 'Executing instruction.')}
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Create clean tabs for the detailed debugger state
            tab_viz, tab_path = st.tabs(["📊 Stack & Heap Visualizer", "🗺️ Execution Path"])

            with tab_viz:
                st.markdown("<div style='margin-top:8px;'></div>", unsafe_allow_html=True)
                variables = current_step.get("variables", {})
                scopes = current_step.get("scope", {})
                stack_list = current_step.get("stack", [])
                
                # Build visual stack and heap structures
                frames_list, heap = build_stack_and_heap(variables, scopes, stack_list)
                
                # Render interactive HTML visualizer
                viz_html = render_stack_and_heap_html(frames_list, heap)
                
                # Render inside Streamlit iframe component
                import streamlit.components.v1 as components
                components.html(viz_html, height=410, scrolling=False)

            with tab_path:
                st.markdown("<div style='margin-top:8px;'></div>", unsafe_allow_html=True)
                # We show the last 4 steps and the next step (if any) to keep it concise and neat
                timeline_nodes = []
                start_flow = max(0, step_idx - 2)
                end_flow = min(len(steps), step_idx + 2)
                
                for s_idx in range(start_flow, end_flow):
                    s = steps[s_idx]
                    node_active = "flow-node flow-node-active" if s_idx == step_idx else "flow-node"
                    step_lbl = f"Step {s_idx+1} · Line {s['line']}: <code>{s['code'].strip()}</code>"
                    timeline_nodes.append(
                        f"<div class='{node_active}'>{step_lbl}</div>"
                    )
                
                st.markdown(f"""
                <div class="flow-timeline">
                    {"".join(timeline_nodes)}
                </div>
                """, unsafe_allow_html=True)
            
            # Show return value at the very end
            if step_idx == len(steps) - 1 and st.session_state["dbg_return"] is not None:
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown(f"""
                <div style='background:rgba(35, 134, 54, 0.15);border:1px solid #238636;border-radius:10px;padding:12px;text-align:center;'>
                    <div style='font-size:0.8rem;color:#3fb950;font-weight:600;'>🏁 PROGRAM EXECUTION TERMINATED</div>
                    <div style='font-family:JetBrains Mono,monospace;font-size:1.1rem;font-weight:700;color:#e6edf3;margin-top:4px;'>
                        Return Value: {st.session_state["dbg_return"]}
                    </div>
                </div>
                """, unsafe_allow_html=True)

            # ── Timer Advancement for Play Mode (Placed at the end to allow page rendering first) ──
            if st.session_state.get("dbg_playing", False):
                if st.session_state["dbg_step_idx"] < len(steps) - 1:
                    time.sleep(st.session_state.get("dbg_speed", 1.0))
                    st.session_state["dbg_step_idx"] += 1
                    st.rerun()
                else:
                    st.session_state["dbg_playing"] = False
                    st.rerun()
