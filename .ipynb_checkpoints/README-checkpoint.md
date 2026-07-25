

# Text Statistic Analyzer

A lightweight Python project for analyzing text documents and extracting useful statistics from natural language data. It provides counts for characters, words, sentences, paragraphs, unique words, reading time, and frequency analysis.

## Features

- Count total characters and characters excluding spaces
- Count words, sentences, and paragraphs
- Identify unique words and the most frequent word
- Calculate average word length
- Estimate reading time based on an average reading speed of 200 words per minute
- Clean and tokenize text for accurate frequency analysis

## Project Structure

- `analyzer.py` — core text analysis functions
- `main.py` — project entry point (currently reserved for command-line or application logic)
- `data/Sample.txt` — example text file for testing and demonstration
- `README.md` — project documentation

## Usage

Import the analyzer and call `analyze()` with a text string:

```python
from analyzer import analyze

text = "Hello world! This is a sample text."
stats = analyze(text)
print(stats)
```

Example result:

```python
{
    'characters': 44,
    'characters_no_spaces': 36,
    'words': 8,
    'sentences': 2,
    'paragraphs': 1,
    'unique_words': 8,
    'most_frequent': ('hello', 1),
    'average_word_length': 4.5,
    'reading_time': 0.04
}
```

## Installation

This project uses standard Python libraries only. To run it, make sure you have Python 3.9 or newer installed.

```bash
python3 --version
```

No additional dependencies are required.

## Running with a text file

You can read a text file and analyze its contents by adding a simple script in `main.py` or using the analyzer functions directly.

Example:

```python
from analyzer import load_lines, analyze

text = ''.join(load_lines('data/Sample.txt'))
stats = analyze(text)
print(stats)
```

## Development

- Extend `main.py` to add command-line support or a user interface
- Add tests for each analyzer function
- Enhance tokenization and sentence detection for more robust NLP support

## License

This project is open source and available for publishing.

