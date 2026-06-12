import streamlit as st
import time
import json
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils.agent import run_agent

SAMPLE_CODE = {
    "Python": '''import sqlite3
import hashlib

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # Get user from database
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    user = cursor.fetchone()
    
    if user:
        stored_pass = user[2]
        if password == stored_pass:  # comparing plaintext passwords
            return True
    return False

def get_all_data(user_id):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    results = []
    all_ids = cursor.execute("SELECT id FROM records").fetchall()
    for row in all_ids:
        item = cursor.execute(f"SELECT * FROM records WHERE id = {row[0]}").fetchone()
        results.append(item)  # N+1 query problem
    return results

SECRET_KEY = "hardcoded_secret_12345"  # hardcoded secret
API_TOKEN  = "sk-prod-abc123xyz"
''',
    "JavaScript": '''const express = require('express');
const app = express();
const DB_PASSWORD = "admin123";  // hardcoded

app.get('/user', (req, res) => {
    const userId = req.query.id;
    // SQL injection vulnerability
    const query = `SELECT * FROM users WHERE id = ${userId}`;
    db.query(query, (err, result) => {
        res.send(result);
    });
});

function processItems(items) {
    var results = [];
    for (var i = 0; i < items.length; i++) {
        for (var j = 0; j < items.length; j++) {
            // O(n^2) - unnecessary nested loop
            if (items[i].id == items[j].parentId) {
                results.push(items[i]);
            }
        }
    }
    return results;
}

app.listen(3000);
''',
    "Java": '''public class UserService {
    private String dbPassword = "secret123";  // hardcoded
    
    public String getUserData(String userId) {
        try {
            // No input validation
            String query = "SELECT * FROM users WHERE id = " + userId;
            ResultSet rs = executeQuery(query);
            String data = "";
            while (rs.next()) {
                data = data + rs.getString("name") + ",";  // string concatenation in loop
            }
            return data;
        } catch (Exception e) {
            e.printStackTrace();  // sensitive info exposure
            return null;
        }
    }
    
    public void sendEmail(String to, String message) {
        // No input sanitization
        Runtime.getRuntime().exec("sendmail " + to + " " + message);  // command injection
    }
}
'''
}


def severity_badge(sev: str) -> str:
    classes = {"critical": "sev-critical", "warning": "sev-warning", "info": "sev-info"}
    icons   = {"critical": "🔴", "warning": "🟡", "info": "🔵"}
    cls = classes.get(sev, "sev-info")
    icon = icons.get(sev, "ℹ️")
    return f'<span class="{cls}">{icon} {sev.upper()}</span>'


def score_html(score: int) -> str:
    if score >= 75:
        cls, label = "score-high", "Good"
    elif score >= 45:
        cls, label = "score-medium", "Fair"
    else:
        cls, label = "score-low", "Poor"
    pct = f"{score * 3.6}deg"
    return f"""
    <div style='text-align:center;'>
        <div class='score-ring {cls}' style='--pct:{pct};'>
            <div style='background:#0d1117;width:72px;height:72px;border-radius:50%;
                        display:flex;align-items:center;justify-content:center;flex-direction:column;'>
                <span style='font-size:1.4rem;font-weight:700;font-family:JetBrains Mono,monospace;'>{score}</span>
            </div>
        </div>
        <div style='margin-top:8px;font-size:0.85rem;color:#8b949e;font-weight:500;'>{label} Quality</div>
    </div>
    """


def render_issues(issues: list, category: str, icon: str):
    if not issues:
        st.markdown(f'<div class="card"><span class="sev-good">✅ No {category} issues found</span></div>', unsafe_allow_html=True)
        return
    for issue in issues:
        line_info = f" · Line {issue.get('line')}" if issue.get("line") else ""
        badge = severity_badge(issue.get("severity", "info"))
        st.markdown(f"""
        <div class="card">
            <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px;">
                {badge}
                <span style="font-weight:600;font-size:0.95rem;">{issue.get('title','Issue')}</span>
                <span style="color:#8b949e;font-size:0.8rem;font-family:'JetBrains Mono',monospace;">{line_info}</span>
            </div>
            <div style="color:#8b949e;font-size:0.88rem;line-height:1.5;">{issue.get('description','')}</div>
        </div>
        """, unsafe_allow_html=True)


def show():
    st.markdown("## 🔍 Code Review Agent")
    st.markdown('<div style="color:#8b949e;margin-bottom:1.5rem;font-size:0.95rem;">Analyze code statically and automatically generate optimized fixes with local LLM agents.</div>', unsafe_allow_html=True)

    col_left, col_right = st.columns([5, 3], gap="large")

    with col_left:
        with st.container(border=True):
            st.markdown("<div style='font-weight:600;font-size:1rem;margin-bottom:12px;color:#58a6ff;'>📄 Code Entry</div>", unsafe_allow_html=True)
            lang = st.selectbox("Language Mode", ["Python", "JavaScript", "Java", "TypeScript", "Go", "C++"], label_visibility="visible")

            use_sample = st.toggle("Load sample buggy code for review", value=False)

            code_val = SAMPLE_CODE.get(lang, "") if use_sample else st.session_state.get("code_input", "")

            code = st.text_area(
                "Code Area",
                value=code_val,
                height=340,
                placeholder="# Paste your code here...",
                key="code_input" if not use_sample else "code_sample",
                label_visibility="collapsed"
            )
            if use_sample:
                code = SAMPLE_CODE.get(lang, "")

            st.markdown("<div style='margin-top:10px;'></div>", unsafe_allow_html=True)
            run_btn = st.button("🚀 Run Orchestrator Pipeline", use_container_width=True)

    with col_right:
        st.markdown(f"""
        <div class="card" style="border:1px solid rgba(88, 166, 255, 0.15);background:linear-gradient(180deg, rgba(31, 111, 235, 0.05) 0%, rgba(22, 27, 34, 0.4) 100%);">
            <div style="font-weight:700;color:#58a6ff;margin-bottom:12px;font-size:1.05rem;letter-spacing:-0.01em;">⚡ Agent Pipeline Steps</div>
            <div style="font-size:0.86rem;color:#8b949e;line-height:1.9;">
                <div style="margin-bottom:4px;"><span style="color:#58a6ff;margin-right:8px;">①</span><b style="color:#e6edf3;">Syntax & Logic</b> — static bug inspection</div>
                <div style="margin-bottom:4px;"><span style="color:#e3b341;margin-right:8px;">②</span><b style="color:#e6edf3;">Security Audit</b> — security vulnerabilities (OWASP)</div>
                <div style="margin-bottom:4px;"><span style="color:#ff7b72;margin-right:8px;">③</span><b style="color:#e6edf3;">Performance</b> — computational complexity & bottlenecks</div>
                <div style="margin-bottom:4px;"><span style="color:#bc8cff;margin-right:8px;">④</span><b style="color:#e6edf3;">Style & Lint</b> — standards, formatting, naming conventions</div>
                <div style="margin-bottom:4px;"><span style="color:#3fb950;margin-right:8px;">⑤</span><b style="color:#e6edf3;">Refactoring Fix</b> — auto-generation of corrected code</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if "last_score" in st.session_state:
            st.markdown("<div class='card' style='text-align:center;'>", unsafe_allow_html=True)
            st.markdown(score_html(st.session_state["last_score"]), unsafe_allow_html=True)
            n = st.session_state.get("last_issue_count", 0)
            st.markdown(f'<div style="text-align:center;color:#8b949e;font-size:0.85rem;margin-top:8px;font-weight:500;">{n} code issue{"s" if n!=1 else ""} found</div>', unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

    # ── Agent run ──────────────────────────────────────────────────────────
    if run_btn:
        code_to_review = code.strip()
        if not code_to_review:
            st.warning("Please paste some code first.")
            return

        st.markdown("<br>", unsafe_allow_html=True)
        progress_bar = st.progress(0)
        status_text  = st.empty()

        def update(pct, msg):
            progress_bar.progress(pct)
            status_text.markdown(f'<div style="color:#58a6ff;font-size:0.88rem;font-weight:500;">{msg}</div>', unsafe_allow_html=True)

        model = st.session_state.get("selected_model", "qwen2:1.5b")
        with st.spinner(""):
            results = run_agent(code_to_review, lang, model=model, progress_cb=update)

        progress_bar.empty()
        status_text.empty()

        st.session_state["last_results"] = results
        st.session_state["last_code"]    = code_to_review
        st.session_state["last_lang"]    = lang
        st.session_state["last_score"]   = results["score"]
        st.session_state["last_issue_count"] = len(results["all_issues"])

        # Save to history
        if "history" not in st.session_state:
            st.session_state["history"] = []
        st.session_state["history"].insert(0, {
            "lang": lang,
            "score": results["score"],
            "issues": len(results["all_issues"]),
            "snippet": code_to_review[:80].replace("\n", " "),
        })

    # ── Results ────────────────────────────────────────────────────────────
    if "last_results" in st.session_state:
        results = st.session_state["last_results"]
        st.markdown("<hr style='margin:2rem 0; opacity:0.15;'>", unsafe_allow_html=True)

        # Summary row
        score = results["score"]
        all_issues = results["all_issues"]
        critical = sum(1 for i in all_issues if i.get("severity") == "critical")
        warnings = sum(1 for i in all_issues if i.get("severity") == "warning")
        infos    = sum(1 for i in all_issues if i.get("severity") == "info")

        c1, c2, c3, c4 = st.columns(4)
        c1.markdown(score_html(score), unsafe_allow_html=True)
        c2.markdown(f'<div class="card" style="text-align:center;border-color:rgba(248,81,73,0.15);background:rgba(248,81,73,0.02);"><div style="font-size:2.2rem;font-weight:700;color:#f85149;font-family:JetBrains Mono,monospace;">{critical}</div><div style="color:#8b949e;font-size:0.82rem;font-weight:600;letter-spacing:0.02em;">CRITICAL BUGS</div></div>', unsafe_allow_html=True)
        c3.markdown(f'<div class="card" style="text-align:center;border-color:rgba(227,179,65,0.15);background:rgba(227,179,65,0.02);"><div style="font-size:2.2rem;font-weight:700;color:#e3b341;font-family:JetBrains Mono,monospace;">{warnings}</div><div style="color:#8b949e;font-size:0.82rem;font-weight:600;letter-spacing:0.02em;">WARNINGS</div></div>', unsafe_allow_html=True)
        c4.markdown(f'<div class="card" style="text-align:center;border-color:rgba(88,166,255,0.15);background:rgba(88,166,255,0.02);"><div style="font-size:2.2rem;font-weight:700;color:#58a6ff;font-family:JetBrains Mono,monospace;">{infos}</div><div style="color:#8b949e;font-size:0.82rem;font-weight:600;letter-spacing:0.02em;">INFO ITEMS</div></div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        tab1, tab2, tab3, tab4, tab5 = st.tabs(["🔍 Syntax & Logic", "🔒 Security", "⚡ Performance", "✨ Style", "🛠️ Auto-Fix"])

        with tab1:
            st.markdown(f'<div style="color:#8b949e;margin-bottom:1.2rem;font-size:0.9rem;font-style:italic;">{results["syntax"].get("summary","")}</div>', unsafe_allow_html=True)
            render_issues(results["syntax"].get("issues", []), "syntax", "🔍")

        with tab2:
            st.markdown(f'<div style="color:#8b949e;margin-bottom:1.2rem;font-size:0.9rem;font-style:italic;">{results["security"].get("summary","")}</div>', unsafe_allow_html=True)
            render_issues(results["security"].get("issues", []), "security", "🔒")

        with tab3:
            st.markdown(f'<div style="color:#8b949e;margin-bottom:1.2rem;font-size:0.9rem;font-style:italic;">{results["performance"].get("summary","")}</div>', unsafe_allow_html=True)
            render_issues(results["performance"].get("issues", []), "performance", "⚡")

        with tab4:
            st.markdown(f'<div style="color:#8b949e;margin-bottom:1.2rem;font-size:0.9rem;font-style:italic;">{results["style"].get("summary","")}</div>', unsafe_allow_html=True)
            render_issues(results["style"].get("issues", []), "style", "✨")

        with tab5:
            fix = results.get("autofix", {})
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            if fix.get("changes"):
                st.markdown("<div style='font-weight:600;color:#3fb950;font-size:0.95rem;margin-bottom:10px;'>🛠️ Refactored Changes Summary</div>", unsafe_allow_html=True)
                for ch in fix["changes"]:
                    st.markdown(f"<div style='margin-bottom:8px;font-size:0.88rem;'><b style='color:#e6edf3;'>● {ch.get('title','')}</b> — <span style='color:#8b949e;'>{ch.get('description','')}</span></div>", unsafe_allow_html=True)
                st.markdown("<hr style='margin:1rem 0; opacity:0.1;'>", unsafe_allow_html=True)
            
            if fix.get("fixed_code"):
                st.markdown("<div style='font-weight:600;color:#58a6ff;font-size:0.95rem;margin-bottom:10px;'>💡 Corrected Code Patch</div>", unsafe_allow_html=True)
                st.code(fix["fixed_code"], language=st.session_state.get("last_lang", "python").lower())
            st.markdown("</div>", unsafe_allow_html=True)
