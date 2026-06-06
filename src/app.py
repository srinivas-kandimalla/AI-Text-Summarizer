import streamlit as st

from summarizer import TextSummarizer
from utils import get_word_count, compression_ratio
from visualization import generate_visualizations


st.set_page_config(
    page_title="Text Summarization Using Transformers",
    page_icon="📝",
    layout="wide"
)


@st.cache_resource
def get_summarizer():
    return TextSummarizer()


st.title("📝 Text Summarization Using Transformers")

col1, col2 = st.columns([3, 1])

with col1:
    text_input = st.text_area(
        "Enter text to summarize",
        height=300,
        placeholder="Paste your article, blog post, or document here..."
    )

with col2:
    st.subheader("📊 Text Statistics")

    if text_input:
        st.metric(
            "Word Count",
            get_word_count(text_input)
        )
    else:
        st.info("Enter text to see statistics")


col_a, col_b, col_c = st.columns(3)

summarize_btn = col_a.button(
    "🚀 Summarize",
    use_container_width=True
)

clear_btn = col_b.button(
    "🗑️ Clear",
    use_container_width=True
)

save_btn = col_c.button(
    "💾 Save Summary",
    use_container_width=True
)


if clear_btn:
    st.rerun()


if summarize_btn:

    if not text_input.strip():
        st.warning("Please enter some text.")

    else:

        with st.spinner("Loading model and generating summary..."):

            summarizer = get_summarizer()

            summary = summarizer.summarize(text_input)

            original_words = get_word_count(text_input)

            summary_words = get_word_count(summary)

            ratio = compression_ratio(
                text_input,
                summary
            )

            generate_visualizations(
                original_words,
                summary_words
            )

        st.success("Summary generated successfully!")

        st.subheader("📄 Summary Output")

        st.text_area(
            "Generated Summary",
            summary,
            height=200
        )

        st.subheader("📈 Summary Statistics")

        metric1, metric2, metric3 = st.columns(3)

        metric1.metric(
            "Original Words",
            original_words
        )

        metric2.metric(
            "Summary Words",
            summary_words
        )

        metric3.metric(
            "Compression %",
            ratio
        )

        if save_btn:

            with open(
                "outputs/summary.txt",
                "w",
                encoding="utf-8"
            ) as file:
                file.write(summary)

            st.success(
                "Summary saved to outputs/summary.txt"
            )