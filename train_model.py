import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    make_scorer,
    f1_score
)

# Load dataset
DATA_PATH = Path(__file__).parent / "data" / "SMSSpamCollection"

data = pd.read_csv(
    DATA_PATH,
    sep="\t",
    header=None,
    names=["label", "message"],
    encoding="latin-1"
)

X = data["message"]
y = data["label"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create machine learning pipeline
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", MultinomialNB())
])

# Try different model settings
parameters = {
    "tfidf__ngram_range": [(1, 1), (1, 2), (1, 3)],
    "tfidf__sublinear_tf": [True, False],
    "tfidf__min_df": [1, 2],
    "classifier__alpha": [0.01, 0.1, 0.3, 0.5, 1.0]
}

# Select the best settings for spam detection
scorer = make_scorer(f1_score, pos_label="spam")

grid = GridSearchCV(
    pipeline,
    parameters,
    scoring=scorer,
    cv=5,
    n_jobs=-1
)

# Train and tune model
print("Improving the model...")

grid.fit(X_train, y_train)

best_model = grid.best_estimator_

# Evaluate model
predictions = best_model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nBEST PARAMETERS:")
print(grid.best_params_)

print("\nMODEL ACCURACY:")
print(round(accuracy * 100, 2), "%")

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, predictions))

print("\nCONFUSION MATRIX:")
print(confusion_matrix(
    y_test,
    predictions,
    labels=["ham", "spam"]
))

# Save improved model
MODEL_PATH = Path(__file__).parent / "spam_model.pkl"

joblib.dump(best_model, MODEL_PATH)

print("\nImproved model saved successfully!")