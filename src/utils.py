"""
Utility functions.
"""


def get_word_count(text: str) -> int:
    return len(text.split())


def compression_ratio(original: str, summary: str) -> float:
    original_words = get_word_count(original)
    summary_words = get_word_count(summary)

    if original_words == 0:
        return 0

    return round(
        (summary_words / original_words) * 100,
        2
    )