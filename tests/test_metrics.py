import pytest
import sys
import os
import re


sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyzer.metrics import count_characters, count_characters_no_spaces, count_words, count_paragraphs, count_sentences, average_word_length, estimate_reading_time, update_frequency, most_frequent_word, unique_words
from analyzer.preprocessing import tokenize


def test_count_characters():
    input_text = "hi , my name is Mohamed."
    expected = len(input_text)
    assert count_characters(input_text) == expected


def test_count_characters_no_spaces():
    text = "Hello, world! This is a test."
    expected = len("".join(text.split()))
    assert count_characters_no_spaces(text) == expected

def test_count_word():
    text = "Hello, world! This is a test."
    expected = len(text.split())
    assert count_words(text) == expected



def test_count_paragraphs():
    text = """Hello, World! this is a test.

    My name id Mohamed Anwar.


    I Love Python."""
    expected = 3
    assert count_paragraphs(text) == expected


def test_count_sentences():
    text = "Hello, world! This is a test. How are you?"
    expected = 3
    assert count_sentences(text) == expected

def test_average_word_length():
    text = "Hello, world! This is a test. How are you?"
    words = text.split()
    total_length = sum(len(word) for word in words)
    expected = total_length / len(words) if words else 0
    assert average_word_length(words) == expected

def test_estimate_reading_time():
    text = "Hello, world! This is a test. How are you?"
    expected = round(len(text.split()) / 200, 2)
    assert estimate_reading_time(len(text.split())) == expected


def test_update_frequencies():
    text = "Hello, world! This is a test. How are you?"
    expected = {
        'hello': 1,
        'world': 1,
        'this': 1,
        'is': 1,
        'a': 1,
        'test': 1,
        'how': 1,
        'are': 1,
        'you': 1
    }
    frequencies = {}
    update_frequency(frequencies, tokenize(text))
    assert frequencies == expected
    
def test_most_frequent_word():
    text = "Hello, world! This is a test. How are you? Hello again!"
    expected = "hello"
    frequencies = {}
    update_frequency(frequencies, tokenize(text))
    assert most_frequent_word(frequencies)[0] == expected

def test_unique_words():
    text = "Hello, world! This is a test. How are you? Hello again!"
    expected = len(set(tokenize(text)))
    assert unique_words(tokenize(text)) == expected
    

