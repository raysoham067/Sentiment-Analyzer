import streamlit as st
from transformers import pipeline

# Load sentiment model
@st.cache_resource
def load_model():
    return pipeline("sentiment-analysis")

classifier = load_model()

# UI
st.title("💬 Sentiment Analyzer")
st.write("Enter text and see if it's Positive or Negative!")

user_input = st.text_area("Enter your text:")

if st.button("Analyze"):
    if user_input.strip() != "":
        result = classifier(user_input)[0]

        label = result['label']
        score = result['score']

        st.subheader("Result:")
        st.write(f"**Sentiment:** {label}")
        st.write(f"**Confidence:** {score:.2f}")

        if label == "POSITIVE":
            st.success("😊 Positive Vibes!")
        else:
            st.error("😠 Negative Vibes!")
    else:
        st.warning("Please enter some text.")