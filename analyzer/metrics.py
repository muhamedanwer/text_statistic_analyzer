import re

def count_characters(text : str) -> int:
    return len(text)


def count_characters_no_spaces(text: str) -> int:
    no_spaces = ''.join(text.split())
    return len(no_spaces)


def count_words(text: str) -> int:
    return len(text.split())


def update_frequency(frequencies: dict[str | None, int], tokens: list[str | None]) -> None:
    for word in tokens:
        if word in frequencies:
            frequencies[word] +=1
        else:
            frequencies[word] = 1


def most_frequent_word(frequencies: dict[str | None, int]) -> tuple[str | None, int]:

    max_key = None
    max_val = 0
    for key, val in frequencies.items():
        if val > max_val:
            max_val = val
            max_key = key
    return max_key, max_val


def count_sentences(text: str) -> int:
    sentences = re.split(r'[.!?]+', text)
    return len([s for s in sentences if s.strip()])


def count_paragraphs(text: str) -> int:
    paragraphs = re.split(r'\n\s*\n+', text)
    return len([p for p in paragraphs if p.strip()])


def average_word_length(tokens: list[str]) -> float:
    if not tokens:
        return 0.0

    sum_letters = 0
    for word in tokens:
        sum_letters += len(word)
    return sum_letters/len(tokens)


def estimate_reading_time(word_count: int) -> float:
    return round(word_count / 200, 2)


def unique_words(tokens:list[str]) -> int:
    '''
    Returns the number of unique words in a list of strings.
    '''
    return len(set(tokens))

