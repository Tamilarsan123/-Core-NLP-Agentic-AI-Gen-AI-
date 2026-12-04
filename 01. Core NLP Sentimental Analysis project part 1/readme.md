# Core NLP: Sentiment Analysis (Part 1)

A sentiment analysis project built with core NLP techniques. It cleans raw text, converts it into numerical features, and trains a model to classify text as **positive**, **negative**, or **neutral**.

## Objective

Classify the sentiment of text (reviews, comments, or tweets) using a classical NLP + machine learning pipeline.

## Dataset

- **Source:** `<dataset name / link>`
- **Size:** `<rows>` records
- **Columns:** `<text column>`, `<label column>`
- **Classes:** `<positive / negative / neutral>`

## Workflow

1. **Data loading and exploration** – check shape, nulls, and class distribution
2. **Text preprocessing**
   - Lowercasing
   - Removing punctuation, numbers, URLs, and special characters
   - Tokenization
   - Stopword removal
   - Stemming / Lemmatization
3. **Feature extraction** – Bag of Words / TF-IDF
4. **Model training** – `<Logistic Regression / Naive Bayes / SVM>`
5. **Evaluation** – accuracy, precision, recall, F1-score, confusion matrix
6. **Prediction** – sentiment prediction on new text

## Tech Stack

- Python
- NLTK / spaCy
- Scikit-learn
- Pandas, NumPy
- Matplotlib / Seaborn
- Jupyter Notebook

## Project Structure

```
01. Core NLP Sentimental Analysis project part 1/
├── <notebook>.ipynb      # Main analysis notebook
├── <dataset>.csv         # Dataset
└── README.md
```

## Results

| Model | Accuracy | Precision | Recall | F1-score |
|-------|----------|-----------|--------|----------|
| `<model>` | `<x>` | `<x>` | `<x>` | `<x>` |

## How to Run

```bash
# Clone the repository
git clone https://github.com/Tamilarsan123/-Core-NLP-Agentic-AI-Gen-AI-.git
cd "-Core-NLP-Agentic-AI-Gen-AI-/01. Core NLP Sentimental Analysis project part 1"

# Install dependencies
pip install pandas numpy scikit-learn nltk matplotlib seaborn jupyter

# Download NLTK data
python -m nltk.downloader punkt stopwords wordnet

# Launch the notebook
jupyter notebook
```

## Example

```python
predict_sentiment("The product quality is excellent")
# Output: Positive
```

## Future Work

- Try deep learning models (LSTM, BERT)
- Add a Streamlit app for live predictions
- Handle sarcasm and multi-language text

## Author

**Tamilarasan K**
[GitHub](https://github.com/Tamilarsan123) · [LinkedIn](https://linkedin.com/in/tamilarasan-k-03a27834b)
