import pandas as pd
import numpy as np
import re
import string
import pickle
import os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report

# Ensure static and screenshots folders exist
os.makedirs('static', exist_ok=True)
os.makedirs('screenshots', exist_ok=True)

# ----------------------------------------------------
# Step 3: Data Cleaning Implementation
# ----------------------------------------------------
def clean_text(text):
    """
    Cleans raw text by performing the following operations:
    1. Converts text to lowercase.
    2. Removes URLs (links).
    3. Removes HTML tags.
    4. Removes punctuation.
    5. Removes special characters.
    6. Removes numbers.
    7. Removes extra whitespaces and strips leading/trailing spaces.
    """
    if not isinstance(text, str):
        return ""
    
    # 1. Lowercase
    text = text.lower()
    
    # 2. Remove URLs
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # 3. Remove HTML tags
    text = re.sub(r'<.*?>', '', text)
    
    # 4. Remove punctuation (using string.punctuation)
    # We create a translation table that maps all punctuation to None
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # 5. Remove special characters and newlines
    text = re.sub(r'\n', ' ', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)  # Keep only letters and spaces
    
    # 6. Remove numbers
    text = re.sub(r'\d+', '', text)
    
    # 7. Remove extra spaces
    text = re.sub(r'\s+', ' ', text)
    
    return text.strip()

# ----------------------------------------------------
# Main Pipeline
# ----------------------------------------------------
def run_ml_pipeline():
    print("="*60)
    print("Starting Fake News Detection Machine Learning Pipeline")
    print("="*60)
    
    # Load datasets
    fake_path = 'datasets/Fake.csv'
    true_path = 'datasets/True.csv'
    
    if not os.path.exists(fake_path) or not os.path.exists(true_path):
        raise FileNotFoundError("Missing datasets/Fake.csv or datasets/True.csv! Please run generate_datasets.py first.")
        
    print("[1/9] Loading True and Fake datasets...")
    df_fake = pd.read_csv(fake_path)
    df_true = pd.read_csv(true_path)
    
    # Assign labels: 0 for Fake, 1 for Real
    df_fake['label'] = 0
    df_true['label'] = 1
    
    # Merge datasets
    df = pd.concat([df_fake, df_true], ignore_index=True)
    
    # ----------------------------------------------------
    # Step 2: Dataset Understanding
    # ----------------------------------------------------
    print("\n" + "-"*40)
    print("Step 2: Dataset Understanding & Metadata")
    print("-"*40)
    print(f"Total Combined Rows: {df.shape[0]}")
    print(f"Columns in merged dataframe: {list(df.columns)}")
    print(f"Fake news sample shape: {df_fake.shape}")
    print(f"True news sample shape: {df_true.shape}")
    print("\nMissing values check:")
    print(df.isnull().sum())
    
    # Add a combined text column (Title + Text) for better features
    # This is a highly recommended practice in Fake News detection since titles carry significant sensationalism
    df['full_content'] = df['title'] + " " + df['text']
    
    # ----------------------------------------------------
    # Step 4: Exploratory Data Analysis (EDA)
    # ----------------------------------------------------
    print("\n" + "-"*40)
    print("Step 4: Exploratory Data Analysis (EDA)")
    print("-"*40)
    
    # Label Distribution Analysis
    label_counts = df['label'].value_counts()
    print(f"Label Counts:\n{label_counts}")
    
    # Generate Pie and Bar Charts for Label Distribution
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Color palette
    colors = ['#ff4d4d', '#2ecc71'] # Red for Fake, Green for True
    
    # Pie chart
    axes[0].pie(label_counts, labels=['Fake (0)', 'True (1)'], autopct='%1.1f%%', startangle=90, colors=colors, 
                wedgeprops={'edgecolor': 'white', 'linewidth': 2})
    axes[0].set_title('Percentage Distribution of Labels', fontsize=14, fontweight='bold', pad=15)
    
    # Bar chart
    sns.barplot(x=['Fake (0)', 'True (1)'], y=label_counts.values, palette=colors, ax=axes[1], hue=['Fake (0)', 'True (1)'], legend=False)
    axes[1].set_title('Count Distribution of Labels', fontsize=14, fontweight='bold', pad=15)
    axes[1].set_xlabel('News Category', fontsize=12)
    axes[1].set_ylabel('Number of Articles', fontsize=12)
    
    # Add value labels to bars
    for i, v in enumerate(label_counts.values):
        axes[1].text(i, v + 0.2, str(v), ha='center', fontweight='bold', fontsize=12)
        
    plt.tight_layout()
    plt.savefig('static/label_distribution.png', dpi=300)
    plt.close()
    print("Saved label distribution chart as 'static/label_distribution.png'")
    
    # Word Frequency Analysis
    print("\nCleaning text data for word frequency visualization...")
    df['cleaned_content'] = df['full_content'].apply(clean_text)
    
    # Tokenize and count words (simple python counts for stopword removal)
    stopwords = {'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're", "you've", "you'll", "you'd",
                 'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', "she's", 'her', 'hers',
                 'herself', 'it', "it's", 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which',
                 'who', 'whom', 'this', 'that', "that'll", 'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been',
                 'being', 'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if',
                 'or', 'because', 'as', 'until', 'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between',
                 'into', 'through', 'during', 'before', 'after', 'above', 'below', 'to', 'from', 'up', 'down', 'in', 'out',
                 'on', 'off', 'over', 'under', 'again', 'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why',
                 'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not',
                 'only', 'own', 'same', 'so', 'than', 'too', 'very', 's', 't', 'can', 'will', 'just', 'don', "don't", 'should',
                 "should've", 'now', 'd', 'll', 'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn', "couldn't",
                 'didn', "didn't", 'doesn', "doesn't", 'hadn', "hadn't", 'hasn', "hasn't", 'haven', "haven't", 'isn', "isn't",
                 'ma', 'mightn', "mightn't", 'mustn', "mustn't", 'needn', "needn't", 'shan', "shan't", 'shouldn', "shouldn't",
                 'wasn', "wasn't", 'weren', "weren't", 'won', "won't", 'wouldn', "wouldn't", 'said', 'would', 'also', 'could'}
    
    all_words = []
    for text in df['cleaned_content']:
        words = text.split()
        filtered_words = [w for w in words if w not in stopwords and len(w) > 2]
        all_words.extend(filtered_words)
        
    word_series = pd.Series(all_words)
    top_words = word_series.value_counts().head(15)
    print(f"\nTop 15 Most Common Words (excluding stopwords):\n{top_words}")
    
    # Word Frequency Plot
    plt.figure(figsize=(12, 6))
    sns.barplot(x=top_words.values, y=top_words.index, palette='viridis', hue=top_words.index, legend=False)
    plt.title('Top 15 Most Common Words in News Articles', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Frequency Count', fontsize=12)
    plt.ylabel('Words', fontsize=12)
    plt.tight_layout()
    plt.savefig('static/word_frequency.png', dpi=300)
    plt.close()
    print("Saved word frequency chart as 'static/word_frequency.png'")
    
    # ----------------------------------------------------
    # Step 6: Train-Test Split
    # ----------------------------------------------------
    print("\n" + "-"*40)
    print("Step 6: Train-Test Split (75% Train, 25% Test)")
    print("-"*40)
    
    X = df['cleaned_content']
    y = df['label']
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    
    print(f"X_train Shape (Training features): {X_train.shape}")
    print(f"X_test Shape (Testing features): {X_test.shape}")
    print(f"y_train distribution:\n{y_train.value_counts(normalize=True)}")
    
    # ----------------------------------------------------
    # Step 5: Feature Engineering (TF-IDF Vectorization)
    # ----------------------------------------------------
    print("\n" + "-"*40)
    print("Step 5: Feature Engineering (TF-IDF)")
    print("-"*40)
    
    # We use TF-IDF with unigrams + bigrams and a max of 5000 features
    vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
    
    print("Fitting TF-IDF vectorizer on training text...")
    X_train_tfidf = vectorizer.fit_transform(X_train)
    print("Transforming testing text...")
    X_test_tfidf = vectorizer.transform(X_test)
    
    print(f"Vocabulary Size: {len(vectorizer.vocabulary_)}")
    print(f"TF-IDF sparse matrix shape (train): {X_train_tfidf.shape}")
    
    # ----------------------------------------------------
    # Step 7 & 8: Model Training and Evaluation
    # ----------------------------------------------------
    print("\n" + "-"*40)
    print("Step 7 & 8: Model Training and Evaluation")
    print("-"*40)
    
    # Define models
    models = {
        "Logistic Regression": LogisticRegression(random_state=42, C=1.0),
        "Naive Bayes (Multinomial)": MultinomialNB(alpha=1.0),
        "Passive Aggressive Classifier": PassiveAggressiveClassifier(max_iter=50, random_state=42, C=1.0)
    }
    
    model_performance = {}
    trained_models = {}
    
    for name, model in models.items():
        print(f"\nTraining {name}...")
        model.fit(X_train_tfidf, y_train)
        
        # Predictions
        y_pred = model.predict(X_test_tfidf)
        
        # Calculate Metrics
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, average='binary')
        rec = recall_score(y_test, y_pred, average='binary')
        f1 = f1_score(y_test, y_pred, average='binary')
        cm = confusion_matrix(y_test, y_pred)
        
        print(f"Metrics for {name}:")
        print(f"  Accuracy  : {acc:.4f}")
        print(f"  Precision : {prec:.4f}")
        print(f"  Recall    : {rec:.4f}")
        print(f"  F1 Score  : {f1:.4f}")
        print(f"  Confusion Matrix:\n{cm}")
        
        # Save metrics for benchmarking
        model_performance[name] = {
            "accuracy": acc,
            "precision": prec,
            "recall": rec,
            "f1_score": f1,
            "confusion_matrix": cm
        }
        
        trained_models[name] = model
        
        # Generate Confusion Matrix Chart for each model
        plt.figure(figsize=(6, 5))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                    xticklabels=['Fake (0)', 'True (1)'], 
                    yticklabels=['Fake (0)', 'True (1)'],
                    annot_kws={"size": 14, "weight": "bold"})
        plt.title(f'Confusion Matrix: {name}', fontsize=12, fontweight='bold')
        plt.ylabel('Actual Category', fontsize=10)
        plt.xlabel('Predicted Category', fontsize=10)
        plt.tight_layout()
        
        # Save graph in static directory
        filename = f"static/confusion_{name.lower().replace(' ', '_').replace('(', '').replace(')', '')}.png"
        plt.savefig(filename, dpi=300)
        plt.close()
        print(f"Saved confusion matrix chart to '{filename}'")
        
    # Model Comparison Summary
    print("\n" + "="*50)
    print("Model Comparison Summary")
    print("="*50)
    comparison_df = pd.DataFrame(model_performance).T
    print(comparison_df[['accuracy', 'precision', 'recall', 'f1_score']])
    
    # Select the Best Model based on F1-Score (balances precision and recall)
    best_model_name = comparison_df['f1_score'].idxmax()
    best_model = trained_models[best_model_name]
    best_score = comparison_df.loc[best_model_name, 'f1_score']
    
    print(f"\n>>> Best Model Selected: {best_model_name} (F1 Score: {best_score:.4f})")
    
    # ----------------------------------------------------
    # Step 9: Save Best Model & Vectorizer (Persistence)
    # ----------------------------------------------------
    print("\n" + "-"*40)
    print("Step 9: Model Persistence (Saving Model)")
    print("-"*40)
    
    # Save the selected best model
    with open('news_model.pkl', 'wb') as model_file:
        pickle.dump(best_model, model_file)
    print("Saved best model to 'news_model.pkl'")
    
    # Save the TF-IDF Vectorizer
    with open('vectorizer.pkl', 'wb') as vec_file:
        pickle.dump(vectorizer, vec_file)
    print("Saved TF-IDF Vectorizer to 'vectorizer.pkl'")
    
    # Create metadata file for Flask app to know which model is being used
    meta = {
        "model_name": best_model_name,
        "metrics": model_performance[best_model_name]
    }
    # Convert numpy matrices to lists so they are JSON serializable
    meta["metrics"]["confusion_matrix"] = meta["metrics"]["confusion_matrix"].tolist()
    
    with open('static/model_meta.pkl', 'wb') as meta_file:
        pickle.dump(meta, meta_file)
        
    print("\nML training process completed successfully!")
    print("="*60)

if __name__ == '__main__':
    run_ml_pipeline()
