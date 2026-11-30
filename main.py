import os
import re

import numpy as np
import streamlit as st
from tensorflow.keras.datasets import imdb
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import sequence

MAX_LEN = 500
MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "simple_rnn_imdb.h5")

st.set_page_config(page_title="IMDB Sentiment Analysis", page_icon="🎬", layout="centered")


@st.cache_resource(show_spinner="Loading model...")
def load_assets():
    model = load_model(MODEL_PATH)
    word_index = imdb.get_word_index()
    try:
        vocab_size = int(model.layers[0].input_dim)
    except Exception:
        vocab_size = 10000
    return model, word_index, vocab_size


model, word_index, VOCAB_SIZE = load_assets()


def preprocess(text: str) -> np.ndarray:
    words = re.findall(r"[a-z']+", text.lower())
    encoded = []
    for w in words:
        idx = word_index.get(w)
        token = idx + 3 if idx is not None else 2
        if token >= VOCAB_SIZE:
            token = 2
        encoded.append(token)
    return sequence.pad_sequences([encoded], maxlen=MAX_LEN)


def predict(text: str) -> float:
    return float(model.predict(preprocess(text), verbose=0)[0][0])


st.title("🎬 IMDB Movie Review Sentiment Analysis")
st.write("Type a movie review and a Simple RNN trained on the IMDB dataset will tell you if it sounds positive or negative.")

review = st.text_area(
    "Your review",
    value="This movie was fantastic! The acting was great and the story kept me hooked.",
    height=150,
)

if st.button("Classify", type="primary"):
    if not review.strip():
        st.warning("Enter a review first.")
    else:
        score = predict(review)
        positive = score > 0.5
        confidence = score if positive else 1 - score
        if positive:
            st.success("Positive 😊")
        else:
            st.error("Negative 😞")
        st.progress(min(max(confidence, 0.0), 1.0))
        st.caption(f"Model score: {score:.3f} (above 0.5 is positive). Confidence: {confidence:.0%}")

with st.expander("How it works"):
    st.write(
        "The review is lowercased and tokenized, each word is mapped to an integer with the IMDB word index, "
        f"the sequence is padded to {MAX_LEN} tokens, and the Simple RNN outputs a score between 0 and 1."
    )
