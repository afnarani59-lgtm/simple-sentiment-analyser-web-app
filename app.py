import streamlit as st
from textblob import TextBlob

# UI Setup
st.set_page_config(page_title="Sentiment Analyzer", layout="centered")
st.title("🧠 Minimal Sentiment Analyzer")
st.write("Paste an execution text segment below to evaluate overall polarity.")

# Input Component
user_input = st.text_area(
    "Your Text String",
    max_chars=1000,
    height=150,
    placeholder="Type text here..."
)

# Action Layout Columns
col1, col2 = st.columns([1, 4])
with col1:
    evaluate = st.button("Analyze", type="primary")

# Logic Handling Execution
if evaluate:
    if not user_input.strip():
        st.warning("Action blocked: Please populate text input box prior to executing analysis.")
    else:
        analysis = TextBlob(user_input)
        polarity = analysis.sentiment.polarity

        st.write("---")
        st.subheader("Analysis Metrics")

        if polarity > 0.1:
            st.success(f"Verdict: **POSITIVE** | Composite Polarity Index: {polarity:.2f}")
        elif polarity < -0.1:
            st.error(f"Verdict: **NEGATIVE** | Composite Polarity Index: {polarity:.2f}")
        else:
            st.info(f"Verdict: **NEUTRAL** | Composite Polarity Index: {polarity:.2f}")

        st.caption("Polarity Index Alignment Map (Scale: -1.0 to +1.0)")
        st.progress(int((polarity + 1) * 50))
