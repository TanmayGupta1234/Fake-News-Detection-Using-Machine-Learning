# Veritas AI | Fake News Detection System Using Machine Learning

[![Python Version](https://img.shields.ly/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Flask Version](https://img.shields.ly/badge/flask-3.0%2B-green.svg)](https://flask.palletsprojects.com/)
[![Scikit-Learn](https://img.shields.ly/badge/scikit--learn-1.2%2B-orange.svg)](https://scikit-learn.org/)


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

