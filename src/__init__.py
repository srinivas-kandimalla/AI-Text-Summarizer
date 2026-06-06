"""
Text Summarization Using Transformers
A production-grade NLP application for text summarization using Hugging Face Transformers.
"""

__version__ = "1.0.0"
__author__ = "ML Engineer"
__description__ = "Text Summarization Using Transformers - Industry-Level Application"

from .summarizer import TextSummarizer, get_summarizer
from .utils import TextProcessor, FileHandler, ValidationHelper, FormatHelper
from .visualization import SummarizationVisualizer, get_visualizer

__all__ = [
    'TextSummarizer',
    'get_summarizer',
    'TextProcessor',
    'FileHandler',
    'ValidationHelper',
    'FormatHelper',
    'SummarizationVisualizer',
    'get_visualizer',
]
