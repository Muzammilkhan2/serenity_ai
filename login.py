import streamlit as st
from database.models import authenticate, register_user

def login_ui():
    st.subheader("Login")
    email = st.text_input("Email")
    pw = st.text_input("Password", type="password")

    if st.button("Login"):
        uid = authenticate(email, pw)
        if uid:
            st.session_state["user_id"] = uid
            st.session_state["email"] = email
            st.success("Logged in successfully")
        else:
            st.error("Invalid credentials")

def register_ui():
    st.subheader("Register")
    email = st.text_input("New Email")
    pw = st.text_input("New Password", type="password")

    if st.button("Create Account"):
        if register_user(email, pw):
            st.success("Account created")
        else:
            st.error("Email already exists")
