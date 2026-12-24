# 😊 Emoji Predictor 😭

This is a web app that predicts an emoji based on the text you type.  
It uses a trained LSTM model built with TensorFlow and uses FastAPI backend.

---

## 📁 Project Structure
emoji-predictor/
├── main.py # FastAPI backend (runs the model)
├── emoji_model.h5 # Trained LSTM model
├── tokenizer.pkl # Tokenizer used while training
├── index.html # Simple frontend to interact with API
├── requirements.txt # Required Python libraries
└── README.md # Project info

---

## ⚙️ How It Works
1. You type a sentence in the input box (like "I love pizza 🍕").
2. The text is sent to the FastAPI backend.
3. The backend converts it into numbers using the saved tokenizer.
4. The LSTM model predicts which emoji fits best.


---

## 🚀 How to Run Locally

### 1. Install Python
Make sure you have **Python 3.8 or higher** installed.

### 2. Install required libraries

pip install -r requirements.txt
3. Start the backend server
Run the following command:
uvicorn main:app --reload
If it runs successfully, you’ll see something like:
Uvicorn running on http://127.0.0.1:8000
4. Open the frontend
Now, open the file index.html in your browser.
Type some text → click “Predict Emoji” → see the predicted emoji appear 😄
🧠 How the Model Was Trained
The model is an LSTM (Long Short-Term Memory) neural network.
It was trained on text–emoji pairs (for example: “I’m happy” → 😃).
After training, the model was saved as emoji_model.h5.
The tokenizer (used to convert text into sequences) was saved as tokenizer.pkl.

Make sure both emoji_model.h5 and tokenizer.pkl are in the same folder as main.py.
If you change your model or tokenizer, replace these files with new ones.
You can modify emoji_dict inside main.py if you add or change emojis.
🧾 Example
Input: I am so happy today!
Output: 😃
Input: This is so tasty!
Output: 😋
