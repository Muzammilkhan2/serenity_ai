from config.settings import USE_GPT, API_KEY
from modules.sentiment_local import local_sentiment
import openai

if USE_GPT:
    openai.api_key = API_KEY

def ai_reply(prompt):
    if not USE_GPT:
        return "I'm here for you. It sounds like you're going through something difficult."

    try:
        resp = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role":"system","content":"You are a warm, supportive mental-health assistant."},
                {"role":"user","content":prompt}
            ]
        )
        return resp.choices[0].message.content
    except:
        return "I’m here with you. Let's try again."

def analyze_text(text):
    return local_sentiment(text)
