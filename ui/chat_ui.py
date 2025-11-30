import streamlit as st
from modules.nlp_engine import ai_reply, analyze_text
from database.models import log_entry

def chat_screen():
    st.title("Serenity AI – Your mental health companion")

    msg = st.text_area("How are you feeling today?")
    if st.button("Send"):
        sentiment, emotion, score = analyze_text(msg)
        reply = ai_reply(msg)

        st.write("### Assistant:")
        st.write(reply)
        st.write(f"Sentiment: **{sentiment}**, Emotion: **{emotion}**, Score: **{score}**")

        log_entry(st.session_state["user_id"], msg, sentiment, emotion, score)
