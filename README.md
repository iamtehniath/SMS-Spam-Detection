# TEXVIGIL AI — Intelligent SMS Threat Detection

TEXVIGIL AI is a student machine-learning project that classifies SMS messages as **spam** or **ham (normal)**. It combines a text-classification pipeline with a Streamlit interface and a dark, security-themed visual design.

> **Safety note:** A model prediction is only an estimate. A message classified as normal may still be malicious, and a spam prediction may be wrong. Do not use this project as the sole basis for deciding whether a sender, link, or message is trustworthy.

## Features

- SMS spam/ham classification through a Streamlit web interface.
- TF-IDF text feature extraction.
- Multinomial Naive Bayes classifier.
- Hyperparameter selection with `GridSearchCV` and 5-fold cross-validation.
- Model selection scored using the spam-class F1-score.
- Evaluation with accuracy, precision, recall, F1-score, and a confusion matrix.
- Custom TEXVIGIL AI branding and a dark navy/cyan interface.

## Technology stack

- Python
- pandas
- scikit-learn
- joblib
- Streamlit

## Project structure

```text
SMS-Spam-Detection/
├── app.py
├── train_model.py
├── spam_model.pkl
├── requirements.txt
└── data/
    ├── SMSSpamCollection
    └── readme
```

`spam_model.pkl` is the trained pipeline loaded by the application. Keep it alongside `app.py`. The training script expects the UCI dataset at `data/SMSSpamCollection`.

## Run locally

1. Install Python.
2. Open a terminal in the project directory.
3. (Recommended) Create and activate a virtual environment.

   **Windows PowerShell:**

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Start the app:

   ```bash
   python -m streamlit run app.py
   ```

Streamlit will print a local address, usually `http://localhost:8501`.

## Retrain the model

Make sure the dataset is present at `data/SMSSpamCollection`, then run:

```bash
python train_model.py
```

The script performs a stratified 80/20 train/test split, uses five-fold cross-validation on the training portion to select hyperparameters, evaluates the selected pipeline on the held-out test portion, and saves the fitted pipeline as `spam_model.pkl`.

## Evaluation snapshot

The latest training run shown during development evaluated **1,115 held-out messages** and produced this confusion matrix, with rows and columns ordered as `ham`, `spam`:

```text
                 Predicted ham   Predicted spam
Actual ham             964               2
Actual spam              13             136
```

Metrics calculated from that matrix:

| Metric | Result |
|---|---:|
| Test accuracy | 98.65% |
| Spam precision | 98.55% |
| Spam recall | 91.28% |
| Spam F1-score | 94.77% |

These are results from one stratified hold-out split of this dataset, not a guarantee of performance on new messages or other datasets. Results can vary with data, preprocessing, split, and model settings. Keep the test set separate from model tuning when conducting future experiments.

## Dataset and attribution

This project uses the **SMS Spam Collection** dataset from the UCI Machine Learning Repository. Please retain the dataset's attribution and licence information when redistributing the dataset. Dataset page: <https://archive.ics.uci.edu/dataset/228/sms+spam+collection>.

## Limitations

- The model learns patterns from a specific labelled SMS dataset and may not generalize to new spam campaigns, languages, slang, or modern phishing tactics.
- A high test score on this dataset does not establish real-world security effectiveness.
- Model probability/score displays are estimates and should not be presented as certainty.
- This project is an educational demonstration, not a production security or message-filtering service.

## Author

**Mohammad Shama Tehniath**

- GitHub: [iamtehniath](https://github.com/iamtehniath)
- LinkedIn: [My LinkedIn Profile](https://www.linkedin.com/in/mohammad-shama-tehniath-329556357)
