import json
import requests
import streamlit as st
import re
import ast
import types
import io

# ── Ollama config ─────────────────────────────────────────────────────────────
OLLAMA_URL = "http://localhost:11434/api/chat"
DEFAULT_MODEL = "qwen2:1.5b"   # change to any model you have pulled


def _call(system: str, user: str, model: str = DEFAULT_MODEL) -> str:
    """Call Ollama local API (OpenAI-compatible chat endpoint)."""
    body = {
        "model": model,
        "stream": False,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user",   "content": user},
        ],
        "options": {
            "temperature": 0.1,
            "num_predict": 2048,
        }
    }
    try:
        r = requests.post(OLLAMA_URL, json=body, timeout=240)
        if r.status_code != 200:
            err_msg = ""
            try:
                err_data = r.json()
                if isinstance(err_data, dict) and "error" in err_data:
                    err_msg = err_data["error"]
            except Exception:
                pass
            if not err_msg:
                err_msg = r.text.strip() if r.text else f"HTTP {r.status_code} Client Error"
            # Clean double quotes and newlines to preserve JSON integrity
            err_msg = err_msg.replace('"', "'").replace("\n", " ")
            return f'{{"issues":[],"summary":"⚠️ Ollama Error: {err_msg}. Please run: `ollama pull {model}`"}}'
        data = r.json()
        return data["message"]["content"]
    except requests.exceptions.ConnectionError:
        return '{"issues":[],"summary":"⚠️ Ollama not running. Start it with: ollama serve"}'
    except Exception as e:
        return f'{{"issues":[],"summary":"Error: {str(e)}"}}'


def _parse_json(raw: str) -> dict:
    """Robustly parse JSON from model output (strips markdown fences if any)."""
    import re
    import ast
    
    text = raw.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        text = "\n".join(lines[1:-1]) if lines[-1].strip() == "```" else "\n".join(lines[1:])
    text = text.strip()
    
    # 1. Try direct JSON load
    try:
        return json.loads(text)
    except Exception:
        pass
        
    # 2. Try JSON load after replacing Python-isms with JSON-isms
    try:
        cleaned_json = text
        cleaned_json = re.sub(r'\bNone\b', 'null', cleaned_json)
        cleaned_json = re.sub(r'\bTrue\b', 'true', cleaned_json)
        cleaned_json = re.sub(r'\bFalse\b', 'false', cleaned_json)
        return json.loads(cleaned_json)
    except Exception:
        pass

    # 3. Try ast.literal_eval after replacing JSON-isms with Python-isms
    try:
        cleaned_py = text
        cleaned_py = re.sub(r'\btrue\b', 'True', cleaned_py)
        cleaned_py = re.sub(r'\bfalse\b', 'False', cleaned_py)
        cleaned_py = re.sub(r'\bnull\b', 'None', cleaned_py)
        parsed = ast.literal_eval(cleaned_py)
        if isinstance(parsed, dict):
            return parsed
    except Exception:
        pass

    # 4. Try extracting first JSON object structure
    start = text.find("{")
    end   = text.rfind("}") + 1
    if start != -1 and end > start:
        inner = text[start:end]
        try:
            return json.loads(inner)
        except Exception:
            try:
                cleaned_inner = re.sub(r'\bNone\b', 'null', inner)
                cleaned_inner = re.sub(r'\bTrue\b', 'true', cleaned_inner)
                cleaned_inner = re.sub(r'\bFalse\b', 'false', cleaned_inner)
                return json.loads(cleaned_inner)
            except Exception:
                try:
                    cleaned_inner_py = re.sub(r'\btrue\b', 'True', inner)
                    cleaned_inner_py = re.sub(r'\bfalse\b', 'False', cleaned_inner_py)
                    cleaned_inner_py = re.sub(r'\bnull\b', 'None', cleaned_inner_py)
                    parsed = ast.literal_eval(cleaned_inner_py)
                    if isinstance(parsed, dict):
                        return parsed
                except Exception:
                    pass

    return {"issues": [], "summary": text[:300]}



# ── Step 1 : Syntax & Logic ──────────────────────────────────────────────────
def step_syntax(code: str, language: str, model: str) -> dict:
    sys = (
        "You are a senior software engineer doing static analysis. "
        "Analyze the code for syntax errors, logical bugs, and runtime exceptions. "
        "Respond ONLY with a raw JSON object — no markdown, no explanation. "
        'Schema: {"issues":[{"line":null,"title":"","description":"","severity":"critical|warning|info"}],"summary":""}'
    )
    raw = _call(sys, f"Language: {language}\n\nCode:\n{code}", model)
    return _parse_json(raw)


# ── Step 2 : Security ────────────────────────────────────────────────────────
def step_security(code: str, language: str, model: str) -> dict:
    sys = (
        "You are an application security engineer. "
        "Scan the code for OWASP vulnerabilities: SQL injection, hardcoded secrets, insecure patterns, command injection, etc. "
        "Respond ONLY with a raw JSON object — no markdown, no explanation. "
        'Schema: {"issues":[{"line":null,"title":"","description":"","severity":"critical|warning|info"}],"summary":""}'
    )
    raw = _call(sys, f"Language: {language}\n\nCode:\n{code}", model)
    return _parse_json(raw)


# ── Step 3 : Performance ─────────────────────────────────────────────────────
def step_performance(code: str, language: str, model: str) -> dict:
    sys = (
        "You are a performance optimization expert. "
        "Identify bottlenecks: O(n²) loops, N+1 DB queries, memory leaks, blocking I/O, redundant computation. "
        "Respond ONLY with a raw JSON object — no markdown, no explanation. "
        'Schema: {"issues":[{"line":null,"title":"","description":"","severity":"critical|warning|info"}],"summary":""}'
    )
    raw = _call(sys, f"Language: {language}\n\nCode:\n{code}", model)
    return _parse_json(raw)


# ── Step 4 : Style & Best Practices ─────────────────────────────────────────
def step_style(code: str, language: str, model: str) -> dict:
    sys = (
        "You are a code quality reviewer. "
        "Check naming conventions, DRY principle, missing docstrings, and language-specific best practices. "
        "Respond ONLY with a raw JSON object — no markdown, no explanation. "
        'Schema: {"issues":[{"line":null,"title":"","description":"","severity":"critical|warning|info"}],"summary":""}'
    )
    raw = _call(sys, f"Language: {language}\n\nCode:\n{code}", model)
    return _parse_json(raw)


# ── Step 5 : Auto-Fix ────────────────────────────────────────────────────────
def step_autofix(code: str, language: str, all_issues: list, model: str) -> dict:
    issue_text = "\n".join(
        f"- [{i['severity'].upper()}] {i['title']}: {i['description']}"
        for i in all_issues[:12]
    )
    sys = (
        "You are an expert refactoring engineer. "
        "Given the original code and a list of issues, produce a corrected version. "
        "Respond ONLY with a raw JSON object — no markdown, no explanation. "
        'Schema: {"fixed_code":"","changes":[{"title":"","description":""}]}'
    )
    prompt = f"Language: {language}\n\nIssues:\n{issue_text}\n\nOriginal code:\n{code}"
    raw = _call(sys, prompt, model)
    result = _parse_json(raw)
    if "fixed_code" not in result:
        result["fixed_code"] = code
    if "changes" not in result:
        result["changes"] = []
    return result


# ── Score ────────────────────────────────────────────────────────────────────
def compute_score(all_issues: list) -> int:
    penalty = sum(
        {"critical": 15, "warning": 7, "info": 2}.get(i.get("severity", "info"), 2)
        for i in all_issues
    )
    return max(0, min(100, 100 - penalty))


# ── Master runner ─────────────────────────────────────────────────────────────
def run_agent(code: str, language: str, model: str = DEFAULT_MODEL, progress_cb=None) -> dict:
    steps = [
        ("🔍 Scanning syntax & logic...",   step_syntax),
        ("🔒 Running security audit...",     step_security),
        ("⚡ Checking performance...",       step_performance),
        ("✨ Reviewing style & practices...", step_style),
    ]
    results    = {}
    all_issues = []

    for i, (msg, fn) in enumerate(steps):
        if progress_cb:
            progress_cb(int((i / len(steps)) * 80), msg)
        res = fn(code, language, model)
        key = ["syntax", "security", "performance", "style"][i]
        results[key] = res
        all_issues.extend(res.get("issues", []))

    if progress_cb:
        progress_cb(85, "🛠️ Generating auto-fix...")
    fix = step_autofix(code, language, all_issues, model)
    results["autofix"]    = fix
    results["all_issues"] = all_issues
    results["score"]      = compute_score(all_issues)

    if progress_cb:
        progress_cb(100, "✅ Done!")
    return results


# ── Chat helper ──────────────────────────────────────────────────────────────
def chat_with_code(code: str, language: str, history: list, user_msg: str, model: str = DEFAULT_MODEL) -> str:
    sys_prompt = (
        f"You are CodeSense AI, an expert code mentor. "
        f"The user is asking about their {language} code. "
        "Be concise and helpful. Use inline code with backticks."
    )
    messages = [{"role": "system", "content": sys_prompt}]
    for h in history[-6:]:   # keep last 6 turns to stay within context
        messages.append({"role": h["role"], "content": h["content"]})
    messages.append({
        "role": "user",
        "content": f"Code:\n```{language}\n{code}\n```\n\nQuestion: {user_msg}"
    })
    body = {"model": model, "stream": False, "messages": messages}
    try:
        r = requests.post(OLLAMA_URL, json=body, timeout=120)
        r.raise_for_status()
        return r.json()["message"]["content"]
    except requests.exceptions.ConnectionError:
        return "⚠️ Cannot connect to Ollama. Make sure it's running with `ollama serve`."
    except Exception as e:
        return f"Error: {e}"


# ── List available models ─────────────────────────────────────────────────────
@st.cache_data(ttl=15)
def list_models() -> list[str]:
    try:
        r = requests.get("http://localhost:11434/api/tags", timeout=5)
        r.raise_for_status()
        return [m["name"] for m in r.json().get("models", [])]
    except Exception:
        return []


# ── Coercion Helper for JS/Java String Concatenation ──────────────────────────
class Coerce:
    def __init__(self, val):
        self.val = val
    def __add__(self, other):
        if isinstance(other, str):
            return str(self.val) + other
        if isinstance(other, Coerce):
            return self.val + other.val
        return self.val + other
    def __radd__(self, other):
        if isinstance(other, str):
            return other + str(self.val)
        if isinstance(other, Coerce):
            return other.val + self.val
        return other + self.val
    def __sub__(self, other):
        val2 = other.val if isinstance(other, Coerce) else other
        return self.val - val2
    def __rsub__(self, other):
        val2 = other.val if isinstance(other, Coerce) else other
        return val2 - self.val
    def __mul__(self, other):
        if isinstance(other, str):
            return other * self.val
        val2 = other.val if isinstance(other, Coerce) else other
        return self.val * val2
    def __rmul__(self, other):
        if isinstance(other, str):
            return other * self.val
        val2 = other.val if isinstance(other, Coerce) else other
        return val2 * self.val
    def __str__(self): return str(self.val)
    def __repr__(self): return repr(self.val)


def post_process_stdout(steps: list, language: str) -> list:
    """Safely and incrementally evaluate print/console statements across languages."""
    cumulative = ""
    is_js_or_java = language.lower() in ["javascript", "js", "java", "typescript"]
    
    for step in steps:
        code_str = step.get("code", "").strip()
        match = re.search(r'(?:print|console\.log|System\.out\.print(?:ln)?)\((.*)\)', code_str)
        if match:
            expr = match.group(1).strip()
            variables = step.get("variables", {})
            eval_locals = {}
            for k, v in variables.items():
                parsed_val = v
                if isinstance(v, str):
                    try:
                        parsed_val = ast.literal_eval(v)
                    except Exception:
                        parsed_val = v
                
                # Wrap in Coerce for JS/Java string coercion
                if is_js_or_java and isinstance(parsed_val, (int, float)) and not isinstance(parsed_val, bool):
                    eval_locals[k] = Coerce(parsed_val)
                else:
                    eval_locals[k] = parsed_val
            
            try:
                # Safely evaluate expression inside sandbox
                printed_val = eval(expr, {"__builtins__": None}, eval_locals)
                cumulative += str(printed_val) + "\n"
            except Exception:
                pass
        
        # Sync to step stdout
        step_stdout = step.get("stdout", "")
        if not step_stdout and cumulative:
            step["stdout"] = cumulative
        elif step_stdout:
            # If the model did populate stdout, make sure it accumulates
            if cumulative and not step_stdout.startswith(cumulative):
                step["stdout"] = cumulative + step_stdout
            else:
                cumulative = step_stdout
    return steps


def is_serializable_var(val):
    """Filter out non-primitive types like modules, functions, classes, and builtins."""
    if isinstance(val, (types.ModuleType, types.FunctionType, types.MethodType, type)):
        return False
    return True


class PythonTracer:
    def __init__(self, code_str):
        self.code_str = code_str
        self.steps = []
        self.lines = code_str.split('\n')
        self.stdout_capture = io.StringIO()
        
    def trace_calls(self, frame, event, arg):
        if frame.f_code.co_filename == '<string>':
            if event == 'line':
                line_no = frame.f_lineno
                code_line = self.lines[line_no - 1] if 0 < line_no <= len(self.lines) else ""
                
                printed = self.stdout_capture.getvalue()
                
                is_global = (frame.f_code.co_name == '<module>')
                vars_dict = {}
                scope_dict = {}
                for k, v in frame.f_locals.items():
                    if not k.startswith('__') and is_serializable_var(v):
                        vars_dict[k] = repr(v)
                        scope_dict[k] = "Global" if is_global else "Local"
                
                if not is_global:
                    for k, v in frame.f_globals.items():
                        if not k.startswith('__') and is_serializable_var(v) and k not in vars_dict:
                            if k not in ['sys', 'traceback', 'io', 'types', 'ast', 're', 'json', 'requests', 'st', 'st_state']:
                                vars_dict[k] = repr(v)
                                scope_dict[k] = "Global"
                
                stack_frames = []
                curr_frame = frame
                while curr_frame:
                    if curr_frame.f_code.co_filename == '<string>':
                        stack_frames.append(curr_frame.f_code.co_name)
                    curr_frame = curr_frame.f_back
                stack_frames.reverse()
                
                # Generate simple programmatic explanations
                expl = "Executing instruction."
                c_strip = code_line.strip()
                if c_strip.startswith("for ") or c_strip.startswith("while "):
                    expl = "Loop iteration condition check."
                elif c_strip.startswith("print("):
                    expl = "Printing to standard output console."
                elif c_strip.startswith("if ") or c_strip.startswith("elif "):
                    expl = "Evaluating conditional path."
                elif "=" in c_strip:
                    expl = "Variable assignment / update."
                elif c_strip.startswith("def "):
                    expl = "Defining function declaration."
                elif c_strip.startswith("return "):
                    expl = "Returning value from function frame."
                
                self.steps.append({
                    "line": line_no,
                    "code": code_line,
                    "variables": vars_dict,
                    "scope": scope_dict,
                    "explanation": expl,
                    "stdout": printed,
                    "stack": stack_frames if stack_frames else ["<module>"]
                })
        return self.trace_calls

    def run(self):
        import sys
        import traceback
        
        old_stdout = sys.stdout
        sys.stdout = self.stdout_capture
        globals_dict = {}
        
        try:
            compiled = compile(self.code_str, '<string>', 'exec')
            sys.settrace(self.trace_calls)
            exec(compiled, globals_dict)
        except Exception as e:
            error_msg = f"Runtime Error: {str(e)}"
            self.stdout_capture.write(f"\n{error_msg}")
            # Append a single step showing the exception
            self.steps.append({
                "line": 1,
                "code": self.lines[0] if self.lines else "",
                "variables": {},
                "scope": {},
                "explanation": f"⚠️ Error: {str(e)}",
                "stdout": error_msg,
                "stack": ["<module>"]
            })
        finally:
            sys.settrace(None)
            sys.stdout = old_stdout
            
        final_stdout = self.stdout_capture.getvalue()
        
        # Get final variables
        final_vars = {}
        final_scopes = {}
        for k, v in globals_dict.items():
            if not k.startswith('__') and is_serializable_var(v):
                final_vars[k] = repr(v)
                final_scopes[k] = "Global"
        
        # Shifting logic: Shift variables and stdout of step i to step i+1
        # to reflect the execution state immediately after each line runs.
        steps_count = len(self.steps)
        for i in range(steps_count):
            if i < steps_count - 1:
                self.steps[i]["stdout"] = self.steps[i+1]["stdout"]
                self.steps[i]["variables"] = self.steps[i+1]["variables"]
                self.steps[i]["scope"] = self.steps[i+1]["scope"]
            else:
                self.steps[i]["stdout"] = final_stdout
                self.steps[i]["variables"] = final_vars
                self.steps[i]["scope"] = final_scopes
                
        return {
            "steps": self.steps[:150],  # Limit to 150 execution steps to prevent browser lags
            "returnValue": "None",
            "consoleOutput": final_stdout
        }


# ── Debugger Trace Generator ──────────────────────────────────────────────────
def step_debugger(code: str, language: str, inputs: str = "", model: str = DEFAULT_MODEL) -> dict:
    """Simulate execution of code step-by-step using local LLM or Python tracer."""
    # If language is Python, run programmatic Python tracer for absolute accuracy & infinite loops tracing
    if language.lower() in ["python", "py"]:
        tracer = PythonTracer(code)
        return tracer.run()
        
    sys_prompt = (
        "You are an advanced visual debugger trace generator. "
        "Your task is to analyze the provided source code and simulate its step-by-step execution path for the given inputs. "
        "If no inputs are specified, choose standard inputs or typical run parameters to trace a meaningful execution flow. "
        "You must respond ONLY with a raw JSON object containing the execution trace. Do NOT wrap the JSON in markdown code blocks like ```json ... ```, and do not provide any extra conversational text. "
        "The JSON object must have exactly the following structure:\n"
        "{\n"
        "  \"steps\": [\n"
        "    {\n"
        "      \"line\": 1,\n"
        "      \"code\": \"def login(username, password):\",\n"
        "      \"variables\": {\"username\": \"admin\", \"password\": \"password123\"},\n"
        "      \"scope\": {\"username\": \"Local\", \"password\": \"Local\"},\n"
        "      \"explanation\": \"Function login is called with parameters.\",\n"
        "      \"stdout\": \"\",\n"
        "      \"stack\": [\"login\"]\n"
        "    }\n"
        "  ],\n"
        "  \"returnValue\": \"True\",\n"
        "  \"consoleOutput\": \"Successfully connected to DB.\"\n"
        "}\n\n"
        "Rules for the trace:\n"
        "1. 'line' is the 1-indexed line number in the code currently executing.\n"
        "2. 'code' is the exact source text of that line.\n"
        "3. 'variables' is a dictionary of all active variables and their current values in scope during this step.\n"
        "4. 'scope' is a dictionary mapping each active variable name to its scope: 'Local' or 'Global'.\n"
        "5. 'explanation' is a 1-sentence breakdown of what happens on this line (e.g. assignments, loops, condition evaluations, function returns).\n"
        "6. 'stdout' is the incremental standard output printed by the code up to this step (if any).\n"
        "7. 'stack' is the call stack list of active function names (e.g., ['main'] or ['main', 'login']).\n"
        "Ensure the execution trace is concise (between 4 and 8 steps). If there is a loop, trace only the first 1 or 2 iterations and then skip to the end of the loop, keeping the JSON structure compact and very fast to generate."
    )
    prompt = f"Language: {language}\nInputs/Arguments: {inputs}\n\nCode:\n{code}"
    raw = _call(sys_prompt, prompt, model)
    trace = _parse_json(raw)
    if trace and "steps" in trace and trace["steps"]:
        trace["steps"] = post_process_stdout(trace["steps"], language)
    return trace
