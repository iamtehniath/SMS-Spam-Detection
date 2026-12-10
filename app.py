from pathlib import Path

import joblib
import streamlit as st


# ------------------------------------------------------------
# TEXVIGIL AI - SMS THREAT DETECTION
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "spam_model.pkl"

st.set_page_config(
    page_title="TEXVIGIL AI | Message Security",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ------------------------------------------------------------
# LOAD THE TRAINED MODEL
# ------------------------------------------------------------

@st.cache_resource
def load_model(model_path: str):
    """Load the trained scikit-learn pipeline once per app session."""
    return joblib.load(model_path)


if not MODEL_PATH.exists():
    st.error(
        "The trained model file 'spam_model.pkl' was not found. "
        "Make sure it is saved in the same folder as app.py."
    )
    st.stop()

try:
    model = load_model(str(MODEL_PATH))
except Exception as exc:
    st.error(f"The model could not be loaded: {exc}")
    st.stop()


# ------------------------------------------------------------
# VISUAL DESIGN
# ------------------------------------------------------------

st.markdown(
    """
<style>
:root {
    --tv-bg: #081426;
    --tv-panel: #10243b;
    --tv-panel-2: #142d47;
    --tv-cyan: #2ce5f4;
    --tv-text: #eaf4ff;
    --tv-muted: #a9bfd3;
    --tv-border: #28506c;
}

.stApp {
    background: radial-gradient(circle at 80% 5%, #153657 0%, #0b1d32 38%, #081426 78%);
    color: var(--tv-text);
}

[data-testid="stHeader"] {
    background: rgba(8, 20, 38, 0.92);
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #061225 0%, #0d2036 100%);
    border-right: 1px solid var(--tv-border);
}

[data-testid="stSidebar"] * {
    color: var(--tv-text);
}

[data-testid="stSidebar"] hr {
    border-color: var(--tv-border);
}

.tv-brand-card {
    background: linear-gradient(120deg, rgba(20, 48, 75, 0.98), rgba(9, 28, 49, 0.98));
    border: 1px solid #286082;
    border-radius: 20px;
    padding: 28px 32px;
    margin-bottom: 28px;
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.18);
}

.tv-kicker {
    color: var(--tv-cyan);
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.tv-title {
    color: #ffffff;
    font-size: clamp(34px, 5vw, 52px);
    font-weight: 850;
    letter-spacing: 1.5px;
    line-height: 1.15;
    margin-top: 10px;
}

.tv-title-accent {
    color: var(--tv-cyan);
}

.tv-subtitle {
    color: var(--tv-cyan);
    font-size: 16px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-top: 8px;
}

.tv-tagline {
    color: #d5e5f3;
    font-size: 14px;
    margin-top: 12px;
}

.tv-section-note {
    color: var(--tv-muted);
    margin-top: -8px;
    margin-bottom: 18px;
}

.tv-panel {
    background: rgba(16, 36, 59, 0.92);
    border: 1px solid var(--tv-border);
    border-radius: 16px;
    padding: 22px;
}

.tv-result-spam {
    background: rgba(105, 28, 43, 0.32);
    border: 1px solid #f06a7b;
    border-left: 6px solid #ff647c;
    border-radius: 14px;
    padding: 18px 20px;
    color: #ffe9ed;
    margin: 16px 0;
}

.tv-result-ham {
    background: rgba(15, 92, 73, 0.28);
    border: 1px solid #42d6a0;
    border-left: 6px solid #42d6a0;
    border-radius: 14px;
    padding: 18px 20px;
    color: #e3fff4;
    margin: 16px 0;
}

.tv-result-title {
    font-size: 21px;
    font-weight: 800;
    margin-bottom: 5px;
}

.tv-small {
    color: var(--tv-muted);
    font-size: 12px;
}

[data-testid="stWidgetLabel"] p,
[data-testid="stTextArea"] label,
[data-testid="stTextArea"] label p {
    color: var(--tv-cyan) !important;
    font-weight: 750 !important;
}

[data-testid="stTextArea"] textarea {
    background: #0a1b2e !important;
    color: #ffffff !important;
    border: 1px solid #2ce5f4 !important;
    border-radius: 12px !important;
}

[data-testid="stTextArea"] textarea::placeholder {
    color: #b6cadb !important;
    opacity: 1 !important;
}

.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(90deg, #087eae, #19bad2) !important;
    color: #ffffff !important;
    border: 0 !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    min-height: 44px;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #2ce5f4 !important;
    color: #071626 !important;
}

[data-testid="stMetric"] {
    background: rgba(20, 45, 71, 0.92);
    border: 1px solid var(--tv-border);
    border-radius: 14px;
    padding: 16px;
}

[data-testid="stMetricLabel"] {
    color: var(--tv-muted) !important;
}

[data-testid="stMetricValue"] {
    color: var(--tv-cyan) !important;
}

[data-testid="stAlert"] {
    border-radius: 12px;
}

footer {
    visibility: hidden;
}
</style>
""",
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# SIDEBAR / BRAND LOGO
# ------------------------------------------------------------

with st.sidebar:
    st.markdown(
        """
<div style="text-align:center; padding:10px 0 18px 0;">
  <svg width="86" height="96" viewBox="0 0 100 112" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="TEXVIGIL shield and message logo">
    <path d="M50 5 L88 20 V48 C88 72 72 91 50 104 C28 91 12 72 12 48 V20 Z"
          fill="#0D2740" stroke="#2CE5F4" stroke-width="4" />
    <rect x="29" y="39" width="42" height="30" rx="5"
          fill="none" stroke="#2CE5F4" stroke-width="3" />
    <path d="M30 42 L50 58 L70 42" fill="none"
          stroke="#FFFFFF" stroke-width="3" stroke-linejoin="round" />
  </svg>
  <div style="font-size:23px;font-weight:850;color:#ffffff;">
    TEXVIGIL <span style="color:#2CE5F4;">AI</span>
  </div>
  <div style="font-size:10px;letter-spacing:1.5px;color:#9CC7D8;">
    INTELLIGENT MESSAGE SECURITY
  </div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.divider()
    st.markdown("### About TEXVIGIL")
    st.write(
        "An AI-powered SMS classification system designed to identify "
        "potentially unwanted and suspicious messages."
    )

    st.divider()
    st.markdown("### Technology")
    st.write("Python")
    st.write("Machine Learning")
    st.write("Natural Language Processing")
    st.write("TF-IDF")
    st.write("Multinomial Naive Bayes")
    st.write("Streamlit")

    st.divider()
    st.caption("DETECT  •  ANALYSE  •  PROTECT")


# ------------------------------------------------------------
# MAIN BRAND HEADER
# ------------------------------------------------------------

st.markdown(
    """
<div class="tv-brand-card">
  <div class="tv-kicker">◈ &nbsp; Intelligent Message Security System</div>
  <div class="tv-title">◈ TEXVIGIL <span class="tv-title-accent">AI</span></div>
  <div class="tv-subtitle">SMS THREAT DETECTION PLATFORM</div>
  <div class="tv-tagline">Every Message Has a Signal. Detect the Threat.</div>
</div>
""",
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# MESSAGE INPUT AND PREDICTION
# ------------------------------------------------------------

st.header("Message Intelligence")
st.markdown(
    '<div class="tv-section-note">Analyse an SMS message using the trained machine learning model.</div>',
    unsafe_allow_html=True,
)

with st.form("message_analysis_form", clear_on_submit=False):
    message = st.text_area(
        "MESSAGE INPUT",
        height=150,
        placeholder="Paste or type your SMS message here...",
        help="Enter the SMS text you want the model to classify.",
    )
    submitted = st.form_submit_button("◈  ANALYSE MESSAGE", use_container_width=False)

if submitted:
    cleaned_message = message.strip()

    if not cleaned_message:
        st.warning("Please enter an SMS message before selecting Analyse Message.")
    else:
        try:
            predicted_label = str(model.predict([cleaned_message])[0]).strip().lower()

            if predicted_label == "spam":
                st.markdown(
                    """
<div class="tv-result-spam">
  <div class="tv-result-title">⚠ POTENTIAL SPAM DETECTED</div>
  <div>The model classified this message as spam. Treat unexpected links, prize claims and requests for personal information with caution.</div>
</div>
""",
                    unsafe_allow_html=True,
                )
            elif predicted_label in {"ham", "normal", "legitimate"}:
                st.markdown(
                    """
<div class="tv-result-ham">
  <div class="tv-result-title">✓ LIKELY NORMAL MESSAGE</div>
  <div>The model classified this message as normal. This does not guarantee that the message or sender is safe.</div>
</div>
""",
                    unsafe_allow_html=True,
                )
            else:
                st.warning(f"The model returned an unexpected label: {predicted_label}")

            # Show class probability estimates when supported by the saved model.
            if hasattr(model, "predict_proba") and hasattr(model, "classes_"):
                probabilities = model.predict_proba([cleaned_message])[0]
                scores = {
                    str(label).strip().lower(): float(score)
                    for label, score in zip(model.classes_, probabilities)
                }
                spam_score = scores.get("spam")
                normal_score = scores.get("ham", scores.get("normal"))

                if spam_score is not None or normal_score is not None:
                    st.subheader("Model Score Estimates")
                    score_col1, score_col2 = st.columns(2)

                    if spam_score is not None:
                        with score_col1:
                            st.metric("Spam model score", f"{spam_score:.1%}")
                            st.progress(max(0.0, min(1.0, spam_score)))

                    if normal_score is not None:
                        with score_col2:
                            st.metric("Normal model score", f"{normal_score:.1%}")
                            st.progress(max(0.0, min(1.0, normal_score)))

                    st.caption(
                        "These are model probability estimates, not guaranteed certainty "
                        "that a message is safe or malicious."
                    )

        except Exception as exc:
            st.error(f"The message could not be analysed: {exc}")


# ------------------------------------------------------------
# MODEL PERFORMANCE
# ------------------------------------------------------------

st.divider()
st.header("Model Performance")
st.caption("Recorded results from the held-out test dataset used during model evaluation.")

metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
with metric_col1:
   st.metric("Test Accuracy", "98.65%")
with metric_col2:
    st.metric("Spam Precision", "98.55%")
with metric_col3:
    st.metric("Spam Recall", "91.28%")
with metric_col4:
    st.metric("Spam F1-Score", "94.77%")

st.markdown(
    "**Model:** Multinomial Naive Bayes  &nbsp;|&nbsp; "
    "**Features:** TF-IDF  &nbsp;|&nbsp; "
    "**Dataset:** UCI SMS Spam Collection",
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# SECURITY NOTICE AND FOOTER
# ------------------------------------------------------------

st.info(
    "SECURITY NOTICE: TEXVIGIL AI provides machine-learning predictions. "
    "Predictions can be wrong. Do not rely on this tool alone to decide "
    "whether a message, link or sender is trustworthy."
)

st.markdown(
    """
<div style="text-align:center;padding:26px 10px;color:#a9bfd3;">
  <div style="font-size:20px;font-weight:850;color:#2CE5F4;">◈ TEXVIGIL AI</div>
  <div style="margin-top:8px;">Intelligent SMS Threat Detection System</div>
  <div style="margin-top:5px;">Detect. Analyse. Protect.</div>
  <div style="margin-top:14px;font-size:12px;">Built with Python, Machine Learning and Streamlit.</div>
</div>
""",
    unsafe_allow_html=True,
)
