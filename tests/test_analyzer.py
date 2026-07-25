import pytest 
import sys
import os
import re

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from analyzer.analyzer import analyze


def test_analyze():
    text = "Hello, world! This is a test. How are you? Hello again!"
    result = analyze(text)
    assert result["characters"] == len(text)
    assert result["characters_no_spaces"] == len("".join(text.split()))
    assert result["words"] == len(text.split())
    assert result["sentences"] == 4
    assert result["paragraphs"] == 1
    assert result["unique_words"] == len(set(re.sub(r'[^\w\s]', '', text.lower()).split()))
    assert result["most_frequent"][0] == "hello"
    assert result["average_word_length"] > 0
    assert result["reading_time"] > 0
    
