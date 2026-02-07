import pandas as pd
import re as reg

data = pd.read_csv("sms.csv")

def clean_text(text):
    text = text.lower()
    text = reg.sub(r'[^a-zA-Z ]', '', text)
    words = text.split()
    stop_words = ['is', 'are', 'the', 'now', 'here', 'us', 'me']
    words = [word for word in words if word not in stop_words]
    return " ".join(words)

data['clean_text']=data['text'].apply(clean_text)
print(data[['text', 'clean_text']])

