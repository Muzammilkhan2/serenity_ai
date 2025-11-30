import streamlit as st
from database.db import init_db
from auth.login import login_ui, register_ui
from ui.chat_ui import chat_screen
from ui.dashboard import dashboard

st.set_page_config(page_title="SerenityAI", layout="wide")
init_db()

if "user_id" not in st.session_state:
    tab1, tab2 = st.tabs(["Login","Register"])
    with tab1: login_ui()
    with tab2: register_ui()
else:
    page = st.sidebar.selectbox("Menu", ["Chat", "Dashboard"])
    if page == "Chat":
        chat_screen()
    else:
        dashboard()
