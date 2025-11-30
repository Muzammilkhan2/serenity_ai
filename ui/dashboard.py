import streamlit as st
import pandas as pd
from database.models import get_logs

def dashboard():
    st.title("Mood Dashboard")

    logs = get_logs(st.session_state["user_id"])
    df = pd.DataFrame(logs, columns=["Message","Sentiment","Emotion","Score","Time"])
    st.line_chart(df["Score"])
    st.write(df)
