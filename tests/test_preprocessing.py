import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyzer.preprocessing import clean_text, tokenize


def test_clean_text():
    text = "Hello, World! This is a test."
    cleaned = clean_text(text)
    assert cleaned == "hello world this is a test"


def test_tokenize():
    text = "Hello, world! This is a test."
    expected_tokens = ["hello", "world", "this", "is", "a", "test"]
    assert tokenize(text) == expected_tokens
    

def test_tokenize_empty_string():
    text = ""
    expected_tokens = []
    assert tokenize(text) == expected_tokens
        

def test_clean_text_with_empty_string():
    text = ""
    cleaned = clean_text(text)
    assert cleaned == ""

def test_clean_text_with_numbers_and_punctuation():
    text = "Python 3.8 is great! #AI @NLP"
    cleaned = clean_text(text)
    assert cleaned == "python 38 is great ai nlp"
    
def test_tokenize_with_numbers_and_punctuation():
    text = "Python 3.8 is great! #AI @NLP"
    expected_tokens = ["python", "38", "is", "great", "ai", "nlp"]
    assert tokenize(text) == expected_tokens

if __name__ == "__main__":
    test_tokenize()
    test_tokenize_empty_string()
    test_clean_text()
    test_clean_text_with_empty_string()
    test_clean_text_with_numbers_and_punctuation()
    test_tokenize_with_numbers_and_punctuation()
