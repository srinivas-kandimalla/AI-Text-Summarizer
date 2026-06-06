"""
Transformer-based text summarization module.
"""

from transformers import pipeline
import streamlit as st


@st.cache_resource
def load_model():
    """
    Load model only once and cache it.
    """
    return pipeline(
        "summarization",
        model="sshleifer/distilbart-cnn-12-6",
        tokenizer="sshleifer/distilbart-cnn-12-6"
    )


class TextSummarizer:
    def __init__(self):
        self.summarizer = load_model()

    def summarize(self, text: str) -> str:
        """
        Generate summary from input text.
        """

        text = text.strip()

        if len(text) < 50:
            return "Please enter at least 50 characters."

        # Limit extremely long input
        text = text[:3000]

        summary = self.summarizer(
            text,
            max_length=150,
            min_length=40,
            do_sample=False,
            truncation=True
        )

        return summary[0]["summary_text"]