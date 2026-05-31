from flask import Flask, request, jsonify, render_template
import pickle
import os
import re
import string
import numpy as np
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

# Load model and vectorizer
MODEL_PATH = 'news_model.pkl'
VECTORIZER_PATH = 'vectorizer.pkl'
META_PATH = 'static/model_meta.pkl'

model = None
vectorizer = None
model_metadata = {}

def load_ml_assets():
    global model, vectorizer, model_metadata
    
    # Check if files exist
    if not os.path.exists(MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
        print("WARNING: news_model.pkl or vectorizer.pkl not found! Running model.py training now...")
        import subprocess
        subprocess.run(["python", "model.py"], check=True)
        
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
    with open(VECTORIZER_PATH, 'rb') as f:
        vectorizer = pickle.load(f)
        
    if os.path.exists(META_PATH):
        with open(META_PATH, 'rb') as f:
            model_metadata = pickle.load(f)
    else:
        model_metadata = {"model_name": type(model).__name__, "metrics": {"accuracy": 0.90}}
        
    print(f"Flask Loaded Model: {model_metadata.get('model_name')}")
    print("Flask Loaded Vectorizer successfully.")

# ----------------------------------------------------
# Data Cleaning (Must match model.py preprocessing)
# ----------------------------------------------------
def clean_text(text):
    if not isinstance(text, str):
        return ""
    
    # 1. Lowercase
    text = text.lower()
    
    # 2. Remove URLs
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # 3. Remove HTML tags
    text = re.sub(r'<.*?>', '', text)
    
    # 4. Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # 5. Remove special characters and newlines
    text = re.sub(r'\n', ' ', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    
    # 6. Remove numbers
    text = re.sub(r'\d+', '', text)
    
    # 7. Remove extra spaces
    text = re.sub(r'\s+', ' ', text)
    
    return text.strip()

# ----------------------------------------------------
# URL Scraper Helper
# ----------------------------------------------------
def extract_text_from_url(url):
    """
    Crawls a given website URL and extracts the main text content.
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=8)
        if response.status_code != 200:
            raise ValueError(f"HTTP Status {response.status_code}")
            
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 1. Extract Title
        title_tag = soup.find('h1') or soup.find('title')
        title = title_tag.get_text().strip() if title_tag else "Scraped Web Article"
        
        # 2. Extract paragraph texts
        paragraphs = soup.find_all('p')
        p_texts = [p.get_text().strip() for p in paragraphs if len(p.get_text().strip()) > 20]
        
        if not p_texts:
            # Fallback if standard paragraph tags are not used
            body_text = soup.body.get_text() if soup.body else soup.get_text()
            lines = [line.strip() for line in body_text.splitlines() if len(line.strip()) > 30]
            body_content = " ".join(lines[:10])
        else:
            body_content = " ".join(p_texts[:15])  # Restrict to first 15 paragraphs for speed/robustness
            
        if not body_content.strip():
            raise ValueError("No readable text found on page.")
            
        return title, body_content
        
    except Exception as e:
        raise ValueError(f"Failed to crawl URL: {str(e)}")

# ----------------------------------------------------
# Flask Routes
# ----------------------------------------------------
@app.route('/')
def home():
    model_name = model_metadata.get("model_name", "Machine Learning Model")
    accuracy = model_metadata.get("metrics", {}).get("accuracy", 0.0) * 100
    precision = model_metadata.get("metrics", {}).get("precision", 0.0) * 100
    recall = model_metadata.get("metrics", {}).get("recall", 0.0) * 100
    f1_score = model_metadata.get("metrics", {}).get("f1_score", 0.0) * 100
    
    return render_template(
        'index.html',
        model_name=model_name,
        accuracy=f"{accuracy:.2f}%",
        precision=f"{precision:.2f}%",
        recall=f"{recall:.2f}%",
        f1_score=f"{f1_score:.2f}%"
    )

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Check request type (JSON or Form)
        if request.is_json:
            data = request.get_json()
            raw_text = data.get('text', '')
        else:
            raw_text = request.form.get('text', '')
            
        if not raw_text or len(raw_text.strip()) < 5:
            return jsonify({
                "status": "error",
                "message": "Please enter a valid news article, statement, or URL."
            }), 400
            
        # Detect if raw_text is a URL
        is_url = False
        scraped_title = ""
        url_match = re.match(r'^(https?:\/\/)?([\da-z\.-]+)\.([a-z\.]{2,6})([\/\w \.-]*)*\/?$', raw_text.strip().lower())
        
        # Explicit check for http/https prefix as an easier trigger
        if raw_text.strip().lower().startswith(('http://', 'https://')) or url_match:
            is_url = True
            url_to_fetch = raw_text.strip()
            if not url_to_fetch.startswith(('http://', 'https://')):
                url_to_fetch = 'https://' + url_to_fetch
            try:
                scraped_title, scraped_content = extract_text_from_url(url_to_fetch)
                raw_text = scraped_title + " " + scraped_content
            except Exception as scrape_err:
                return jsonify({
                    "status": "error",
                    "message": f"Web crawler error: {str(scrape_err)}. Please ensure the URL is active and accessible."
                }), 400

        # Clean the text (either parsed from URL or raw text)
        cleaned_text = clean_text(raw_text)
        
        if not cleaned_text:
            return jsonify({
                "status": "error",
                "message": "The text extracted is invalid or contains no readable alphabetic characters."
            }), 400
            
        # Transform using the loaded TfidfVectorizer
        vectorized_text = vectorizer.transform([cleaned_text])
        
        # Predict: 0 = Fake, 1 = Real
        prediction_val = int(model.predict(vectorized_text)[0])
        prediction_label = "REAL" if prediction_val == 1 else "FAKE"
        
        # Calculate confidence
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(vectorized_text)[0]
            confidence = float(max(proba))
        elif hasattr(model, "decision_function"):
            decision = model.decision_function(vectorized_text)[0]
            confidence = float(1 / (1 + np.exp(-abs(decision))))
        else:
            confidence = 1.0
            
        response_data = {
            "status": "success",
            "prediction": prediction_label,
            "confidence": f"{confidence * 100:.2f}%",
            "confidence_val": confidence,
            "model_used": model_metadata.get("model_name", type(model).__name__),
            "cleaned_snippet": cleaned_text[:150] + ("..." if len(cleaned_text) > 150 else "")
        }
        
        if is_url:
            response_data["scraped_title"] = scraped_title
            
        return jsonify(response_data)
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Prediction server error: {str(e)}"
        }), 500

if __name__ == '__main__':
    load_ml_assets()
    app.run(host='127.0.0.1', port=5000, debug=True)
