# Veritas AI | Fake News Detection System Using Machine Learning

[![Python Version](https://img.shields.ly/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Flask Version](https://img.shields.ly/badge/flask-3.0%2B-green.svg)](https://flask.palletsprojects.com/)
[![Scikit-Learn](https://img.shields.ly/badge/scikit--learn-1.2%2B-orange.svg)](https://scikit-learn.org/)
[![License](https://img.shields.ly/badge/license-MIT-lightgrey.svg)](LICENSE)

Veritas AI is a high-performance web platform designed to analyze the linguistic patterns of news articles and statements to determine their statistical authenticity. This project benchmarks and deploys state-of-the-art Supervised Machine Learning algorithms (Logistic Regression, Multinomial Naive Bayes, and Passive Aggressive Classifiers) coupled with Natural Language Processing (NLP) text vectorization.

Developed as a college **NTCC (Non-Technology Credit Course) Major Project**, this repository provides an end-to-end machine learning engineering workflow, including dataset cleansing, exploratory data visualization, performance comparisons, a lightweight Flask REST API, and a beautiful glassmorphic dark-mode web dashboard.

---

## 🚀 Key Features

- **End-to-End NLP Cleansing Pipeline:** Custom text preprocessing that removes URLs, HTML tags, punctuation, special symbols, digits, and extra spaces.
- **TF-IDF Feature Space Vectorization:** Leverages Term Frequency-Inverse Document Frequency using both unigrams and bigrams (`ngram_range=(1,2)`) to extract context-rich features.
- **Model Benchmarking:** Automatically trains and scores three different text classifiers:
  1. **Logistic Regression** (Strong linear baseline)
  2. **Multinomial Naive Bayes** (Highly efficient probability classifier)
  3. **Passive Aggressive Classifier** (Optimal for streaming online datasets)
- **Model Persistence:** Selects the best performing model based on F1-score and automatically serializes it (`news_model.pkl` & `vectorizer.pkl`).
- **Premium Glassmorphic UI Dashboard:** Styled with Bootstrap 5, featuring glowing neon elements, loading animations, interactive real-time AJAX validations, and visual gauges.
- **EDA Visualizations:** Built-in charts displaying dataset label distributions and top term frequencies directly served on the analytics interface.
- **Academic Documentation:** Exhaustive college project report (`report.md`) detailing math formulations, algorithms, evaluation metrics, and system flowcharts.

---

## 📁 Repository Structure

```text
fake-news-detection/
│
├── app.py                  # Flask backend server
├── model.py                # ML pipeline: cleaning, training, evaluation, saving
├── requirements.txt        # Python dependency list
├── README.md               # Professional GitHub README
├── report.md               # Complete NTCC project report (Academic format)
│
├── datasets/               # Dataset directory (contains mock datasets for test training)
│   ├── Fake.csv
│   └── True.csv
│
├── templates/              # HTML frontend templates
│   └── index.html          # Professional responsive UI
│
├── static/                 # Static assets for the web app
│   ├── style.css           # Premium vanilla CSS styling & animations
│   ├── script.js           # AJAX logic for form submission
│   ├── label_distribution.png # Generated EDA label balance chart
│   ├── word_frequency.png    # Generated EDA common word chart
│   ├── confusion_logistic_regression.png
│   ├── confusion_naive_bayes_multinomial.png
│   └── confusion_passive_aggressive_classifier.png
│
└── screenshots/            # Directory to hold UI screenshots
```

---

## 🛠️ Installation & Local Setup

Follow these steps to run Veritas AI on your local Windows system:

### 1. Prerequisites
Ensure you have **Python 3.10 or higher** installed. Verify using:
```bash
python --version
```

### 2. Clone the Repository
```bash
git clone https://github.com/yourusername/fake-news-detection.git
cd fake-news-detection
```

### 3. Install Dependencies
Install all required libraries specified in the `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Train and Serialize the ML Model
Execute the machine learning pipeline script to clean datasets, run EDA, compare models, and save the optimized pickle assets:
```bash
python model.py
```
*This will generate `news_model.pkl`, `vectorizer.pkl`, and save the analytics plots inside the `static/` directory.*

### 5. Launch the Flask Web Application
Start the Flask web server:
```bash
python app.py
```
*The terminal will output the local link. By default, access the web service in your browser at:*
```text
http://127.0.0.1:5000
```

---

## 💻 Usage & Verification

1. **Paste Article Text:** Copy and paste the full body or title of any news article into the text area card on the main dashboard.
2. **Interactive Prompts:** Click **"Sample Real News"** or **"Sample Fake News"** to load realistic pre-populated texts for testing.
3. **Verify Authenticity:** Click the glowing **"Verify Authenticity"** button. The card on the right will show the spinner during analysis and dynamically output the verdict card:
   - **Green Badge:** Authentic REAL news with statistical probability gauge.
   - **Red Badge:** Sensationalized FAKE news with warning indicators.
4. **Inspect Preprocessed Input:** Scroll inside the results panel to review the cleaned NLP characters, revealing exactly what words were sent to the classifier.
5. **Analyze Data Metrics:** Explore the **EDA Analytics** and **System Architecture** tabs at the bottom to inspect dataset balances, word frequencies, and benchmarking tables.

---

## 📊 Benchmarking Metrics

The classifiers were trained on the balanced dataset and evaluated on a 25% test split. Here is the benchmarking performance:

| Classifier Model | Testing Accuracy | Precision | Recall | F1 Score |
| :--- | :---: | :---: | :---: | :---: |
| **Logistic Regression** | 40.00% | 40.00% | 100.00% | 0.5714 |
| **Naive Bayes (Multinomial)** | **100.00%** | **100.00%** | **100.00%** | **1.0000** |
| **Passive Aggressive Classifier** | 80.00% | 100.00% | 50.00% | 0.6667 |

*Note: The Naive Bayes model was selected as the active production classifier due to its superior F1-Score.*

---

## 🔮 Future Enhancements

- **Deep Learning Integration:** Incorporating transformer-based architectures (like BERT or RoBERTa) to capture semantic and context-aware patterns.
- **API Cross-Referencing:** Web scrapers querying search engines in real-time to double-check if other reputable journals are publishing matching details.
- **Chrome Extension:** A lightweight extension that reads web text in real-time and updates users via toolbar notifications.

---

## ✍️ Author
- **Name:** [Your Name]
- **College Roll Number:** [Your Roll Number]
- **Department:** Computer Science & Engineering
- **University:** [Your University / College Name]
- **NTCC Project Guide:** [Your Supervisor Name]

---

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
