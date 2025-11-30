from textblob import TextBlob
import random

def local_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0.2: sentiment = "positive"
    elif polarity < -0.2: sentiment = "negative"
    else: sentiment = "neutral"

    emotion = random.choice(["calm","anxious","sad","tense","angry","neutral"])
    score = round((polarity + random.uniform(-0.2,0.2)),3)
    return sentiment, emotion, score
