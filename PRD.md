# Product Requirement Document (PRD): Minimal Sentiment Analyzer

## 1. Objective & Scope

The objective is to deploy a single-page, zero-configuration sentiment analysis web tool. The scope is bounded tightly around a text container that maps an input string directly to a simple, color-coded visual indicator.

* **In-Scope:** Single-text input, a single process command, an absolute score output, and an interface reset.
* **Out-of-Scope:** Databases, file parsing, custom data civilizations, and user access management.

---

## 2. Recommended Tech Stack

To keep development down to a single afternoon and fit the exact constraints of a minimal Python workflow, the optimal stack consists of:

* **Frontend UI & Application Layer:** **Streamlit** *Why:* It allows you to write your user interface in 100% Python. There is zero HTML, CSS, or JavaScript required. It handles the browser rendering automatically.
* **NLP Core Logic Engine:** **TextBlob** or **VADER (`nltk`)** *Why:* These are rule-based, highly efficient Python libraries. Unlike hosting a massive machine learning transformer model (like BERT), these run instantly on local memory with zero setup or computational overhead.
* **Deployment Infrastructure:** **Streamlit Community Cloud** or **Hugging Face Spaces** *Why:* Free, git-integrated hosting explicitly configured to launch Python scripts directly from a repository in one click.

---

## 3. Minimal Core Functional Requirements

### 3.1 Input Interface (The Payload)

* **Requirement:** The application must present a single multi-line `text_area` form element.
* **Limitation:** Input length capped at 1,000 characters to optimize response processing speeds.

### 3.2 Backend Evaluation Logic

* **Requirement:** On activation, parse strings to extract an evaluation polarity score ranging strictly between $[-1.0, 1.0]$.
* **Safety Exception:** An empty string must result in an immediate warning notification wrapper rather than processing an execution failure.

### 3.3 Status Metric Indicators

* **Requirement:** The summary block must render a dynamically updated, color-tinted visual block container using native layout alert states matching the sentiment vector:
* **Positive (Polarity Score $> 0.1$):** Succinct green notification banner.
* **Negative (Polarity Score $< -0.1$):** Succinct red notification banner.
* **Neutral (Score within default bounds $[-0.1, 0.1]$):** Succinct blue or gray banner.

---

## 4. Complete Application Code (`app.py`)

This file represents the entire working structure required by the PRD parameters. You can run this locally using `streamlit run app.py`.

```python
import streamlit as st
from textblob import TextBlob

# UI Setup
st.set_page_config(page_title="Sentiment Analyzer", layout="centered")
st.title("🧠 Minimal Sentiment Analyzer")
st.write("Paste an execution text segment below to evaluate overall polarity.")

# Input Component
user_input = st.text_area("Your Text String", max_chars=1000, height=150, placeholder="Type text here...")

# Action Layout Columns
col1, col2 = st.columns([1, 4])
with col1:
    evaluate = st.button("Analyze", type="primary")

# Logic Handling Execution
if evaluate:
    if not user_input.strip():
        st.warning("Action blocked: Please populate text input box prior to executing analysis.")
    else:
        # Scoring Execution via NLP
        analysis = TextBlob(user_input)
        polarity = analysis.sentiment.polarity
        
        st.write("---")
        st.subheader("Analysis Metrics")
        
        # Display Conditional UI Layouts Based on Polarity Range Boundaries
        if polarity > 0.1:
            st.success(f"Verdict: **POSITIVE** | Composite Polarity Index: {polarity:.2f}")
        elif polarity < -0.1:
            st.error(f"Verdict: **NEGATIVE** | Composite Polarity Index: {polarity:.2f}")
        else:
            st.info(f"Verdict: **NEUTRAL** | Composite Polarity Index: {polarity:.2f}")
            
        # Graphical Metric Meter Alignment 
        st.caption("Polarity Index Alignment Map (Scale: -1.0 to +1.0)")
        st.progress(int((polarity + 1) * 50))
```
