import streamlit as st
import pandas as pd
from transformers import pipeline

st.set_page_config(page_title="ClaimCheck AI", page_icon="🧠", layout="wide")

st.title("ClaimCheck AI")
st.subheader("Local Hallucination Risk Analyzer")

st.write(
    "Analyze AI-generated text for potentially unreliable or unverifiable claims."
)

# Load local model
@st.cache_resource
def load_model():
    return pipeline(
        "text-generation",
        model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
        max_new_tokens=256
    )

generator = load_model()

text = st.text_area(
    "Paste AI-generated response",
    height=250,
    placeholder="Paste text here..."
)

def analyze_text(input_text):

    prompt = f"""
Analyze the following AI-generated response.

1. Extract factual claims.
2. Label each claim as Low, Medium, or High hallucination risk.
3. Briefly explain why.
4. Rewrite the response more cautiously.

Response:
{input_text}
"""

    result = generator(prompt)[0]["generated_text"]

    return result

if st.button("Analyze Hallucination Risk"):

    if not text.strip():
        st.warning("Please enter text first.")

    else:
        with st.spinner("Analyzing claims..."):
            result = analyze_text(text)

        st.markdown("## Analysis")
        st.write(result)