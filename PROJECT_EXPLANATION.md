# CodeSense AI: Project & Architecture Explanation

CodeSense AI is a local, agentic AI platform designed for code review, debugging, and conversational code assistance. It leverages large language models (LLMs) running entirely locally via Ollama, combined with a modern web interface built on Streamlit.

## 🛠️ Technology Stack
- **Frontend & UI**: Streamlit (Python). Custom CSS is injected for a rich, dark-mode IDE aesthetic featuring the JetBrains Mono font and a GitHub-dark theme.
- **Backend**: Python 3.
- **AI Inference**: Ollama API. Local LLMs (e.g., Llama 3, Qwen2, Mistral, DeepSeek-Coder) provide intelligence.
- **Data Persistence**: Local file system tracking for history.
- **Visualization**: HTML, CSS, JavaScript, and SVG are utilized inside Streamlit components to render dynamic and interactive visualizations (such as the Stack & Heap memory models).

## 🤖 The 5-Step Agentic Pipeline
The core of CodeSense is its sequential, multi-agent review pipeline located in `utils/agent.py`. Instead of asking a single prompt to do everything, the pipeline delegates specific concerns to specialized "agents" (system prompts).

1. **Syntax & Logic Agent (🔍)**: Analyzes the code for structural correctness, syntax errors, and logical flaws.
2. **Security Agent (🔒)**: Scans for vulnerabilities, focusing on OWASP Top 10 risks (e.g., SQL injection, hardcoded secrets).
3. **Performance Agent (⚡)**: Identifies bottlenecks, Big-O inefficiencies, and memory bloat.
4. **Style Agent (✨)**: Enforces PEP-8/clean code standards, naming conventions, and readability.
5. **Auto-Fix Agent (🛠️)**: Takes the consolidated findings from the previous agents and generates a corrected, refactored version of the code.

Each agent outputs structured JSON, which the Streamlit frontend parses to build an interactive issue checklist and compute an overall **Code Quality Score**.

## 🐞 Visual Python Debugger (Stack & Heap Visualizer)
A major component of CodeSense is the interactive debugger (`pages/debugger.py`). 
- **Python Tracer**: Custom `sys.settrace` logic runs user code line-by-line, capturing local variables, global variables, and stdout at every step.
- **Memory Model**: The tracer intelligently detects primitive types vs. reference types (lists, dicts, objects).
- **Interactive Visualizer**: Generates an interactive, slider-based HTML/JS iframe. It renders a dual-pane UI:
  - **Stack**: Shows frames (Global, local functions) and primitive variable states.
  - **Heap**: Uses custom SVG/CSS to visually link references from the stack to heap-allocated objects, mimicking tools like Python Tutor and CS Circles.

## 💬 Chat with Code
A contextual conversational interface (`pages/chat.py`) allows users to ask open-ended questions about their codebase. It maintains session state and sends the code context alongside the user's prompt to the selected local Ollama model.

## 📊 History & Analytics
The History feature (`pages/history.py`) tracks past code review sessions, storing the original code, the agent feedback, and the quality scores to display trends over time.

## 🎯 Why Local & Agentic?
- **Privacy**: No code is ever sent to a third-party server or cloud provider.
- **Cost**: Completely free to run using open-weights models.
- **Accuracy**: By breaking the review process into discrete, specialized agent tasks, the LLM produces far more comprehensive and structured feedback than a generic zero-shot prompt.
