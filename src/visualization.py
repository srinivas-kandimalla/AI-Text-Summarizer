"""
Visualization utilities for Text Summarization Using Transformers.
"""

from pathlib import Path

import matplotlib.pyplot as plt


def plot_word_count_comparison(
    original_count: int,
    summary_count: int,
    output_dir: str = "outputs"
) -> None:
    """
    Create word count comparison chart.
    """

    Path(output_dir).mkdir(parents=True, exist_ok=True)

    labels = ["Original Text", "Summary"]
    values = [original_count, summary_count]

    plt.figure(figsize=(8, 5))
    plt.bar(labels, values)
    plt.title("Word Count Comparison")
    plt.ylabel("Word Count")

    plt.tight_layout()
    plt.savefig(
        f"{output_dir}/word_count_comparison.png"
    )
    plt.close()


def plot_compression_ratio(
    original_count: int,
    summary_count: int,
    output_dir: str = "outputs"
) -> None:
    """
    Create compression ratio chart.
    """

    Path(output_dir).mkdir(parents=True, exist_ok=True)

    retained = summary_count
    removed = original_count - summary_count

    plt.figure(figsize=(6, 6))
    plt.pie(
        [retained, removed],
        labels=["Summary Words", "Removed Words"],
        autopct="%1.1f%%"
    )

    plt.title("Compression Ratio")

    plt.tight_layout()
    plt.savefig(
        f"{output_dir}/compression_ratio.png"
    )
    plt.close()


def generate_visualizations(
    original_count: int,
    summary_count: int
) -> None:
    """
    Generate all project visualizations.
    """

    plot_word_count_comparison(
        original_count,
        summary_count
    )

    plot_compression_ratio(
        original_count,
        summary_count
    )