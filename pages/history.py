import streamlit as st


def show():
    st.markdown("## 📊 Review History")
    st.markdown('<div style="color:#8b949e;margin-bottom:1.5rem;font-size:0.95rem;">Review history logs, session performance metrics, and static review patterns.</div>', unsafe_allow_html=True)

    history = st.session_state.get("history", [])

    if not history:
        st.markdown("""
        <div style="text-align:center;padding:3.5rem 2rem;color:#8b949e;background:rgba(22, 27, 34, 0.4);border:1px dashed rgba(255,255,255,0.08);border-radius:16px;">
            <div style="font-size:3rem;margin-bottom:12px;">📋</div>
            <div style="font-size:1.1rem;font-weight:600;color:#e6edf3;">No reviews yet</div>
            <div style="font-size:0.85rem;margin-top:6px;color:#8b949e;">Run a code review from the Review page to see historical session trends here.</div>
        </div>
        """, unsafe_allow_html=True)
        return

    # Summary stats
    avg_score = int(sum(h["score"] for h in history) / len(history))
    total_issues = sum(h["issues"] for h in history)

    c1, c2, c3 = st.columns(3)
    c1.markdown(f'<div class="card" style="text-align:center;border-color:rgba(88,166,255,0.15);"><div style="font-size:2.2rem;font-weight:700;color:#58a6ff;font-family:JetBrains Mono,monospace;">{len(history)}</div><div style="color:#8b949e;font-size:0.82rem;font-weight:600;">RUNS REVIEWED</div></div>', unsafe_allow_html=True)
    c2.markdown(f'<div class="card" style="text-align:center;border-color:rgba(63,185,80,0.15);"><div style="font-size:2.2rem;font-weight:700;color:#3fb950;font-family:JetBrains Mono,monospace;">{avg_score}</div><div style="color:#8b949e;font-size:0.82rem;font-weight:600;">AVG QUALITY SCORE</div></div>', unsafe_allow_html=True)
    c3.markdown(f'<div class="card" style="text-align:center;border-color:rgba(248,81,73,0.15);"><div style="font-size:2.2rem;font-weight:700;color:#f85149;font-family:JetBrains Mono,monospace;">{total_issues}</div><div style="color:#8b949e;font-size:0.82rem;font-weight:600;">TOTAL ISSUES</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Score trend bar chart using Streamlit
    if len(history) > 1:
        import pandas as pd
        df = pd.DataFrame({
            "Review #": [f"#{i+1}" for i in range(len(history)-1, -1, -1)],
            "Score": [h["score"] for h in reversed(history)]
        })
        st.markdown("<div style='font-weight:600;font-size:0.95rem;color:#e6edf3;margin-bottom:8px;'>📈 Quality Score Trend</div>", unsafe_allow_html=True)
        st.bar_chart(df.set_index("Review #")["Score"], color="#58a6ff")
        st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("<div style='font-weight:600;font-size:0.95rem;color:#e6edf3;margin-bottom:8px;'>📋 Detailed Review Logs</div>", unsafe_allow_html=True)
    for i, h in enumerate(history):
        score = h["score"]
        if score >= 75:
            score_color, score_icon = "#3fb950", "🟢"
        elif score >= 45:
            score_color, score_icon = "#e3b341", "🟡"
        else:
            score_color, score_icon = "#f85149", "🔴"

        st.markdown(f"""
        <div class="card" style="display:flex;align-items:center;justify-content:space-between;gap:1.5rem;">
            <div style="display:flex;align-items:center;gap:16px;flex:1;">
                <div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.08);border-radius:8px;
                            padding:8px 14px;font-family:'JetBrains Mono',monospace;font-size:0.82rem;color:#8b949e;font-weight:600;">
                    #{len(history)-i}
                </div>
                <div>
                    <div style="font-weight:700;font-size:0.92rem;color:#e6edf3;">{h.get('lang','')} review run</div>
                    <div style="color:#8b949e;font-size:0.8rem;font-family:'JetBrains Mono',monospace;margin-top:4px;">{h.get('snippet','')[:60]}...</div>
                </div>
            </div>
            <div style="display:flex;align-items:center;gap:20px;">
                <div style="text-align:center;min-width:70px;">
                    <div style="font-size:1.2rem;font-weight:700;color:{score_color};">{score_icon} {score}</div>
                    <div style="font-size:0.7rem;color:#8b949e;font-weight:600;margin-top:2px;">SCORE</div>
                </div>
                <div style="text-align:center;min-width:70px;">
                    <div style="font-size:1.2rem;font-weight:700;color:#e3b341;font-family:JetBrains Mono,monospace;">{h.get('issues',0)}</div>
                    <div style="font-size:0.7rem;color:#8b949e;font-weight:600;margin-top:2px;">ISSUES</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    clear_col, _ = st.columns([1.5, 4.5])
    with clear_col:
        if st.button("🗑️ Clear Review Log", use_container_width=True):
            st.session_state["history"] = []
            st.rerun()
