import streamlit as st
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils.agent import chat_with_code


def show():
    st.markdown("## 💬 Chat with Your Code")
    st.markdown('<div style="color:#8b949e;margin-bottom:1.5rem;font-size:0.95rem;">Interact with the AI agent using natural language queries to explain, optimize, test, or refactor code.</div>', unsafe_allow_html=True)

    # Code context panel
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        with st.container(border=True):
            st.markdown("<div style='font-weight:600;font-size:1rem;color:#58a6ff;margin-bottom:10px;'>📄 Code Context</div>", unsafe_allow_html=True)
            has_code = "last_code" in st.session_state and st.session_state["last_code"]

            if has_code:
                st.markdown(f'<div style="color:#3fb950;font-size:0.8rem;font-weight:600;margin-bottom:8px;">● Active review context loaded</div>', unsafe_allow_html=True)
                lang = st.session_state.get("last_lang", "Python")
                code = st.session_state["last_code"]
                st.code(code[:500] + ("..." if len(code) > 500 else ""), language=lang.lower())
            else:
                lang = st.selectbox("Language Mode", ["Python", "JavaScript", "Java", "TypeScript"], key="chat_lang")
                code = st.text_area("Paste code to chat about", height=200, placeholder="# Paste your code here...", key="chat_code_input", label_visibility="collapsed")

    with col2:
        with st.container(border=True):
            st.markdown("<div style='font-weight:600;font-size:1rem;color:#bc8cff;margin-bottom:10px;'>💡 Quick Actions</div>", unsafe_allow_html=True)
            quick = [
                "Explain what this code does",
                "What are the bugs in this code?",
                "How can I make this more efficient?",
                "Add error handling to this code",
                "Write unit tests for this",
                "Refactor using best practices",
            ]
            
            # Show buttons in a neat 2-column grid
            q_cols = st.columns(2)
            for idx, q in enumerate(quick):
                with q_cols[idx % 2]:
                    if st.button(q, key=f"qp_{q}", use_container_width=True):
                        st.session_state["quick_prompt"] = q

    st.markdown("<hr style='margin:1.5rem 0; opacity:0.15;'>", unsafe_allow_html=True)

    # Chat history
    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = []

    chat_container = st.container()
    with chat_container:
        if not st.session_state["chat_history"]:
            st.markdown("""
            <div style="text-align:center;padding:2.5rem;color:#8b949e;background:rgba(22, 27, 34, 0.3);border:1px dashed rgba(255,255,255,0.08);border-radius:12px;">
                <div style="font-size:2rem;margin-bottom:10px;">💬</div>
                <div style="font-size:0.95rem;font-weight:600;color:#e6edf3;">No messages yet</div>
                <div style="font-size:0.82rem;margin-top:4px;color:#8b949e;">Type a question below or choose a quick action.</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            for msg in st.session_state["chat_history"]:
                if msg["role"] == "user":
                    st.markdown(f'<div class="chat-user"><b style="color:#58a6ff;font-size:0.8rem;letter-spacing:0.05em;display:block;margin-bottom:4px;">YOU</b>{msg["content"]}</div>', unsafe_allow_html=True)
                else:
                    content = msg["content"].replace("\n", "<br>")
                    st.markdown(f'<div class="chat-ai"><b style="color:#bc8cff;font-size:0.8rem;letter-spacing:0.05em;display:block;margin-bottom:4px;">CODESENSE AI</b>{content}</div>', unsafe_allow_html=True)

    # Input
    st.markdown("<br>", unsafe_allow_html=True)
    inp_col, btn_col = st.columns([5, 1])

    default_q = st.session_state.pop("quick_prompt", "")
    with inp_col:
        user_msg = st.text_input("Ask about your code...", value=default_q, placeholder="Ask a question about the active code block...", label_visibility="collapsed", key="chat_input")
    with btn_col:
        send = st.button("Send →", use_container_width=True)

    clear_col, _ = st.columns([1.5, 4.5])
    with clear_col:
        if st.button("🗑️ Clear chat history", use_container_width=True):
            st.session_state["chat_history"] = []
            st.rerun()

    if send and user_msg.strip():
        active_code = code if not has_code else st.session_state["last_code"]
        active_lang = lang if not has_code else st.session_state.get("last_lang", "Python")

        if not active_code.strip():
            st.warning("Please paste some code first.")
            return

        st.session_state["chat_history"].append({"role": "user", "content": user_msg})

        with st.spinner("AI is thinking..."):
            reply = chat_with_code(
                active_code, active_lang,
                st.session_state["chat_history"][:-1],
                user_msg,
                model=st.session_state.get("selected_model", "qwen2:1.5b")
            )

        st.session_state["chat_history"].append({"role": "assistant", "content": reply})
        st.rerun()
