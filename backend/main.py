from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import re
import zipfile
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

app = FastAPI()


# ---------------------------
fake = pd.read_csv("Fake.csv")
true = pd.read_csv("True.csv")

fake["label"] = 0
true["label"] = 1

df = pd.concat([fake, true])

# ---------------------------
# 3. CLEAN TEXT
# ---------------------------
def clean_text(text):
    text = re.sub(r'[^a-zA-Z]', ' ', str(text))
    return text.lower()

df["text"] = df["text"].apply(clean_text)

# ---------------------------
# 4. TRAIN MODEL
# ---------------------------
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["text"])

model = LogisticRegression()
model.fit(X, df["label"])

# ---------------------------
# 5. REQUEST FORMAT
# ---------------------------
class News(BaseModel):
    text: str

# ---------------------------
# 6. ROUTES
# ---------------------------
@app.get("/")
def home():
    return {"message": "Backend is running 🚀"}

@app.post("/predict")
def predict(news: News):
    cleaned = clean_text(news.text)
    vec = vectorizer.transform([cleaned])
    result = model.predict(vec)

    return {
        "prediction": "Real News" if result[0] == 1 else "Fake News"
    }
