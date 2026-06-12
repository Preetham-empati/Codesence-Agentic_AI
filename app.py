import streamlit as st

st.set_page_config(
    page_title="CodeSense AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    background-color: #0b0d13;
    color: #e6edf3;
}
.stApp {
    background: radial-gradient(circle at 10% 10%, #151b2d 0%, #0b0d13 70%);
    background-attachment: fixed;
}

[data-testid="stSidebar"] {
    background: rgba(13, 17, 23, 0.7);
    backdrop-filter: blur(15px);
    border-right: 1px solid rgba(255, 255, 255, 0.05);
}
[data-testid="stSidebar"] * { color: #e6edf3 !important; }

h1, h2, h3 { font-family: 'Plus Jakarta Sans', sans-serif; font-weight: 700; letter-spacing: -0.02em; }
h1 { font-size: 2.2rem; background: linear-gradient(135deg, #00f2fe, #4facfe, #ab54f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
h2 { font-size: 1.6rem; background: linear-gradient(135deg, #ab54f7, #f652a0); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }

.card {
    background: rgba(22, 27, 34, 0.45);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2);
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}
.card:hover {
    border-color: rgba(88, 166, 255, 0.4);
    box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.35);
    transform: translateY(-2px);
}

.sev-critical { background:#da363322; color:#f85149; border:1px solid #da3633; border-radius:6px; padding:2px 10px; font-size:0.78rem; font-weight:600; }
.sev-warning  { background:#9e6a0322; color:#e3b341; border:1px solid #9e6a03; border-radius:6px; padding:2px 10px; font-size:0.78rem; font-weight:600; }
.sev-info     { background:#1f6feb22; color:#58a6ff; border:1px solid #1f6feb; border-radius:6px; padding:2px 10px; font-size:0.78rem; font-weight:600; }
.sev-good     { background:#23863622; color:#3fb950; border:1px solid #238636; border-radius:6px; padding:2px 10px; font-size:0.78rem; font-weight:600; }

.score-ring {
    width:105px; height:105px; border-radius:50%;
    display:flex; align-items:center; justify-content:center;
    font-size:1.6rem; font-weight:700;
    font-family:'JetBrains Mono',monospace; margin:0 auto;
    transition: all 0.3s ease;
}
.score-high   { background:conic-gradient(#3fb950 var(--pct),#21262d 0); box-shadow:0 0 25px rgba(63, 185, 80, 0.25); color:#3fb950; }
.score-medium { background:conic-gradient(#e3b341 var(--pct),#21262d 0); box-shadow:0 0 25px rgba(227, 179, 65, 0.25); color:#e3b341; }
.score-low    { background:conic-gradient(#f85149 var(--pct),#21262d 0); box-shadow:0 0 25px rgba(248, 81, 73, 0.25); color:#f85149; }

.stCodeBlock, pre {
    background:#080a0f !important; border:1px solid rgba(255, 255, 255, 0.05) !important;
    border-radius:10px !important; font-family:'JetBrains Mono',monospace !important; font-size:0.85rem !important;
}

.stButton > button {
    background: linear-gradient(135deg,#1f6feb,#388bfd);
    color:white; border:none; border-radius:10px;
    padding:0.6rem 1.6rem; font-weight:600; font-family:'Plus Jakarta Sans',sans-serif;
    box-shadow: 0 4px 12px rgba(31, 111, 235, 0.2);
    transition:all 0.25s ease;
}
.stButton > button:hover {
    background:linear-gradient(135deg,#388bfd,#58a6ff);
    transform:translateY(-1.5px); box-shadow:0 6px 20px rgba(56, 139, 253, 0.35);
}

.stTextArea textarea, .stSelectbox select {
    background:#161b22 !important; border:1px solid #30363d !important;
    border-radius:10px !important; color:#e6edf3 !important;
    font-family:'JetBrains Mono',monospace !important;
}

.stProgress > div > div { background:linear-gradient(90deg,#58a6ff,#bc8cff) !important; border-radius:6px; }

.streamlit-expanderHeader {
    background:rgba(22, 27, 34, 0.4) !important; border:1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius:10px !important; color:#e6edf3 !important; font-weight:500;
}

.chat-user {
    background: rgba(31, 111, 235, 0.08);
    border: 1px solid rgba(31, 111, 235, 0.2);
    border-left: 4px solid #58a6ff;
    border-radius: 12px;
    padding: 0.9rem 1.2rem;
    margin: 0.75rem 0;
    font-size: 0.92rem;
}
.chat-ai {
    background: rgba(188, 140, 255, 0.08);
    border: 1px solid rgba(188, 140, 255, 0.2);
    border-left: 4px solid #bc8cff;
    border-radius: 12px;
    padding: 0.9rem 1.2rem;
    margin: 0.75rem 0;
    font-size: 0.92rem;
}

.stTabs [data-baseweb="tab-list"] { background:rgba(22, 27, 34, 0.5); border-radius:12px; padding:6px; gap:6px; border:1px solid rgba(255, 255, 255, 0.05); }
.stTabs [data-baseweb="tab"]      { background:transparent; color:#8b949e; border-radius:8px; font-weight:500; }
.stTabs [aria-selected="true"]    { background:#1f6feb !important; color:white !important; }

hr { border-color: rgba(255, 255, 255, 0.08); }
#MainMenu, footer, header { visibility:hidden; }
.block-container { padding-top:1.5rem; }

/* ── Debugger Specific CSS ────────────────────────────────────────────────── */
.dbg-code-card {
    background: #080a0f;
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 12px;
    padding: 1rem;
    font-family: 'JetBrains Mono', monospace;
    max-height: 480px;
    overflow-y: auto;
}
.dbg-line {
    display: flex;
    padding: 3px 8px;
    border-left: 3px solid transparent;
    font-size: 0.88rem;
    line-height: 1.4;
    white-space: pre-wrap;
    color: #8b949e;
    transition: all 0.2s ease;
}
.dbg-line-active {
    background: rgba(31, 111, 235, 0.22);
    border-left: 3px solid #58a6ff;
    color: #ffffff;
    font-weight: 600;
    animation: pulseActiveLine 2s infinite ease-in-out;
}
@keyframes pulseActiveLine {
    0% { background: rgba(31, 111, 235, 0.18); }
    50% { background: rgba(31, 111, 235, 0.32); }
    100% { background: rgba(31, 111, 235, 0.18); }
}
.dbg-line-num {
    width: 32px;
    text-align: right;
    margin-right: 12px;
    color: #484f58;
    user-select: none;
    border-right: 1px solid rgba(255, 255, 255, 0.08);
    padding-right: 8px;
}
.dbg-line-active .dbg-line-num {
    color: #58a6ff;
    border-right: 1px solid #58a6ff;
}

.dbg-terminal {
    background: #04060a !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 10px !important;
    font-family: 'JetBrains Mono', monospace !important;
    padding: 14px;
    color: #39ff14;
    font-size: 0.85rem;
    min-height: 90px;
    max-height: 150px;
    overflow-y: auto;
    box-shadow: inset 0 0 10px rgba(0,0,0,0.8);
}
.dbg-terminal-empty {
    color: #8b949e;
    font-style: italic;
}

.scope-badge-local {
    background: rgba(188, 140, 255, 0.12);
    color: #d3b3ff;
    border: 1px solid rgba(188, 140, 255, 0.3);
    border-radius: 6px;
    padding: 2px 8px;
    font-size: 0.72rem;
    font-weight: 600;
}
.scope-badge-global {
    background: rgba(88, 166, 255, 0.12);
    color: #a5d6ff;
    border: 1px solid rgba(88, 166, 255, 0.3);
    border-radius: 6px;
    padding: 2px 8px;
    font-size: 0.72rem;
    font-weight: 600;
}

.flow-timeline {
    display: flex;
    flex-direction: column;
    gap: 12px;
    position: relative;
    padding-left: 20px;
    margin-top: 10px;
}
.flow-timeline::before {
    content: '';
    position: absolute;
    left: 5px;
    top: 5px;
    bottom: 5px;
    width: 2px;
    background: rgba(255, 255, 255, 0.08);
}
.flow-node {
    position: relative;
    font-size: 0.82rem;
    color: #8b949e;
    transition: all 0.2s ease;
}
.flow-node::before {
    content: '';
    position: absolute;
    left: -19px;
    top: 5px;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    background: #161b22;
    border: 2px solid rgba(255, 255, 255, 0.08);
    transition: all 0.2s ease;
}
.flow-node-active {
    color: #e6edf3;
    font-weight: 600;
}
.flow-node-active::before {
    background: #58a6ff;
    box-shadow: 0 0 10px rgba(88, 166, 255, 0.6);
    border-color: #0b0d13;
}
</style>
""", unsafe_allow_html=True)


# ── Sidebar ──────────────────────────────────────────────────────────────────
from utils.agent import list_models, DEFAULT_MODEL

with st.sidebar:
    st.markdown("""
    <div style='text-align:center;padding:1rem 0 0.5rem;'>
        <div style='font-size:2.5rem;'>🧠</div>
        <div style='font-size:1.25rem;font-weight:700;background:linear-gradient(135deg,#00f2fe,#4facfe,#ab54f7);
                    -webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:-0.03em;'>CodeSense AI</div>
        <div style='font-size:0.75rem;color:#8b949e;margin-top:4px;'>Agentic Code Review & Visual Debugger</div>
    </div>
    <hr style='border-color:rgba(255,255,255,0.08);margin:0.5rem 0;'>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigate",
        ["🔍  Code Review", "💬  Chat with Code", "🐛  Visual Debugger", "📊  History"],
        label_visibility="collapsed"
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Model picker ──────────────────────────────────────────────────────
    st.markdown('<div style="color:#8b949e;font-size:0.78rem;font-weight:600;margin-bottom:4px;letter-spacing:0.05em;">🤖 LOCAL MODEL</div>', unsafe_allow_html=True)
    available = list_models()

    if available:
        model_choice = st.selectbox(
            "Model", available,
            index=available.index(DEFAULT_MODEL) if DEFAULT_MODEL in available else 0,
            label_visibility="collapsed",
            key="selected_model"
        )
        st.markdown(f'<div style="color:#3fb950;font-size:0.75rem;">● Ollama connected — {len(available)} model(s)</div>', unsafe_allow_html=True)
    else:
        model_choice = DEFAULT_MODEL
        st.markdown(f'<div style="color:#8b949e;font-size:0.78rem;background:#1c2128;border:1px solid #30363d;border-radius:6px;padding:6px 10px;">{DEFAULT_MODEL}</div>', unsafe_allow_html=True)
        st.markdown('<div style="color:#f85149;font-size:0.75rem;">● Ollama not detected</div>', unsafe_allow_html=True)
        with st.expander("Setup help"):
            st.markdown("""
```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull a model
ollama pull llama3

# Start server
ollama serve
```
            """)

    if not available:
        st.session_state["selected_model"] = DEFAULT_MODEL

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='background:rgba(22, 27, 34, 0.45);border:1px solid rgba(255,255,255,0.06);border-radius:12px;padding:1rem;font-size:0.8rem;color:#8b949e;'>
        <div style='color:#58a6ff;font-weight:600;margin-bottom:6px;'>⚡ Agent Pipeline</div>
        <div>① Syntax &amp; logic scan</div>
        <div>② Security audit</div>
        <div>③ Performance check</div>
        <div>④ Style &amp; best practices</div>
        <div>⑤ Auto-fix generation</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='font-size:0.72rem;color:#30363d;text-align:center;'>
        Runs 100% locally · No API key needed<br>
        Powered by Ollama
    </div>
    """, unsafe_allow_html=True)


# ── Page routing ─────────────────────────────────────────────────────────────
if "🔍" in page:
    from pages.review import show
    show()
elif "💬" in page:
    from pages.chat import show
    show()
elif "🐛" in page:
    from pages.debugger import show
    show()
elif "📊" in page:
    from pages.history import show
    show()
