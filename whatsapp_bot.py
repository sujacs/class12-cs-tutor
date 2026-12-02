import streamlit as st
from tutor_brain import get_tutor_reply

st.set_page_config(page_title="Class 12 CS AI Tutor", page_icon="💻", layout="centered")
st.title("💻 CBSE Class 12 CS AI Tutor")
st.caption("Python • MySQL & Connectivity • Computer Networks")

with st.sidebar:
    st.header("Quick Start Topics")
    selected_unit = st.selectbox(
        "Choose a Unit",
        ["Python File Handling & Stacks", "MySQL Queries & Connectivity", "Computer Networks (5-Mark Case Study)"]
    )
    mode = st.radio("Activity", ["Revise Concept", "Practice 1 Board Question", "Debug Code / Query"])
    
    if st.button("Start Selected Topic"):
        prompt = f"Let's do '{mode}' on {selected_unit}."
        st.session_state.setdefault("ui_chat", []).append(("user", prompt))
        reply = get_tutor_reply("windows_local_user", prompt)
        st.session_state["ui_chat"].append(("assistant", reply))

    if st.button("Clear Chat"):
        st.session_state["ui_chat"] = []
        get_tutor_reply("windows_local_user", "RESET")
        st.rerun()

if "ui_chat" not in st.session_state:
    st.session_state["ui_chat"] = []

for role, text in st.session_state["ui_chat"]:
    with st.chat_message(role):
        st.markdown(text)

if user_input := st.chat_input("Ask a doubt, paste Python/SQL code, or type your answer..."):
    st.session_state["ui_chat"].append(("user", user_input))
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        reply = get_tutor_reply("windows_local_user", user_input)
        st.markdown(reply)
        st.session_state["ui_chat"].append(("assistant", reply))
