# 🧠 CodeSense AI — Agentic Code Review Tool

A portfolio-grade **Agentic AI** project built with **Streamlit + Ollama**.  
Runs **100% locally** — no API key, no cloud, no cost.

## 🚀 Features

- **5-Step Agentic Pipeline** — Sequential local AI agents:
  - 🔍 Syntax & Logic bugs
  - 🔒 Security vulnerabilities (OWASP)
  - ⚡ Performance bottlenecks
  - ✨ Style & best practices
  - 🛠️ Auto-fix with corrected code
- **Code Quality Score** — Visual score ring (0–100)
- **💬 Chat with Code** — Ask questions in natural language
- **🐞 Visual Python Debugger** — Step-by-step interactive stack & heap visualizer
- **📊 Review History** — Track sessions with score trends
- **Model Selector** — Switch between any locally pulled Ollama model
- **Beautiful Dark IDE UI** — JetBrains Mono, GitHub-dark palette

## 📦 Setup

### 1. Install Ollama
```bash
# Linux / macOS
curl -fsSL https://ollama.com/install.sh | sh

# Windows: download from https://ollama.com/download
```

### 2. Pull a model
```bash
ollama pull llama3          # recommended (good quality)
# or
ollama pull mistral         # faster, lighter
ollama pull codellama       # specialized for code
ollama pull deepseek-coder  # excellent for code review
ollama pull qwen2:1.5b      # highly capable, lightweight
```

### 3. Start Ollama server
```bash
ollama serve
```

### 4. Install Python dependencies & run
```bash
cd codesense
pip install -r requirements.txt
streamlit run app.py
```

That's it — no API key needed!

## 🗂️ Project Structure

```
codesense/
├── app.py              # Entry point, sidebar, model picker
├── requirements.txt
├── pages/
│   ├── review.py       # Agentic review pipeline UI
│   ├── chat.py         # Chat with code
│   ├── debugger.py     # Visual Python Debugger & execution tracer
│   └── history.py      # Review history dashboard
└── utils/
    └── agent.py        # All 5 Ollama agent steps & tracer logic
```

## 🎯 Best Models for Code Review

| Model | Speed | Quality | Command |
|---|---|---|---|
| `llama3` | Medium | ⭐⭐⭐⭐ | `ollama pull llama3` |
| `codellama` | Medium | ⭐⭐⭐⭐⭐ | `ollama pull codellama` |
| `deepseek-coder` | Medium | ⭐⭐⭐⭐⭐ | `ollama pull deepseek-coder` |
| `mistral` | Fast | ⭐⭐⭐ | `ollama pull mistral` |
| `qwen2:1.5b` | Very Fast | ⭐⭐⭐ | `ollama pull qwen2:1.5b` |

## 🛠️ Tech Stack

- **Frontend**: Streamlit + Custom HTML/CSS/JS (for visualizer)
- **AI Backend**: Ollama (local LLM inference)
- **Pattern**: Agentic AI — sequential multi-step orchestration
- **Privacy**: Everything runs on your machine

---
Built with ❤️ | AI & Data Science Portfolio
