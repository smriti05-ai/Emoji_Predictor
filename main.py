from fastapi import FastAPI
from pydantic import BaseModel
import tensorflow as tf
import numpy as np
import pickle
from tensorflow.keras.preprocessing.sequence import pad_sequences
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and tokenizer
model = tf.keras.models.load_model("emotion_model.h5")
with open("tokenizer.pickle", "rb") as f:
    tokenizer = pickle.load(f)

print("Model and tokenizer loaded successfully")

# Emoji mapping
emoji_dict = {
    0: '😀', 1: '📸', 2: '😍', 3: '😂', 4: '😉',
    5: '🎄', 6: '📷', 7: '🔥', 8: '😘', 9: '❤️',
    10: '😁', 11: '🇺🇸', 12: '☀️', 13: '✨', 14: '💖',
    15: '💕', 16: '😎', 17: '😊', 18: '💜', 19: '💯'
}

class TextInput(BaseModel):
    text: str

@app.get("/status")
def root():
    return {"message": "Emoji Predictor API is running!"}

@app.get("/", response_class=HTMLResponse)
def serve_page():
    with open("index.html", "r") as f:
        return f.read()

@app.post("/predict")
def predict_emoji(input: TextInput):
    seq = tokenizer.texts_to_sequences([input.text])
    padded = pad_sequences(seq, maxlen=20, padding='post')
    pred = model.predict(padded)
    label = int(np.argmax(pred))
    return {"emoji": emoji_dict[label]}
