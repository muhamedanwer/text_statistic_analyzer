"""Text analyzer: expose helpers to compute simple text statistics."""

from preprocessing import tokenize
from metrics import (
    count_characters,
    count_characters_no_spaces,
    count_words,
    count_sentences,
    count_paragraphs,
    unique_words,
    estimate_reading_time,
    update_frequency,
    most_frequent_word,
    average_word_length,
)
from typing import Generator
from io_utils import load_lines


def analyze(lines: Generator[str, None, None]) -> dict:
    """Analyze text and return a statistics dictionary."""
    text = ""
    frequency = {}
    tokens = []
    for line in lines:
        text += line
        line_tokens = tokenize(line.strip())
        tokens.extend(line_tokens)
        update_frequency(frequency, line_tokens)
    return {
        "characters": count_characters(text),
        "characters_no_spaces": count_characters_no_spaces(text),
        "words": count_words(text),
        "sentences": count_sentences(text),
        "paragraphs": count_paragraphs(text),
        "unique_words": unique_words(tokens),
        "most_frequent": most_frequent_word(frequency),
        "average_word_length": average_word_length(tokens),
        "reading_time": estimate_reading_time(count_words(text)),
    }


if __name__ == "__main__":
    text = """
    Python Python Python

    AI AI

    NLP
    """
    frequency = {}
    tokens = tokenize(text)
    update_frequency(frequency, tokens)
    print(frequency)
    print(most_frequent_word(frequency))
    analysis_result = analyze(load_lines("sample_data/Sample.txt"))
    print(analysis_result)
