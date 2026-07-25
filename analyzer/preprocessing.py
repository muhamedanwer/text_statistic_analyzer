import re


def clean_text(text: str) -> str:
    '''
    Cleans the input text by converting it to lowercase and removing
    punctuation.

    Args:
        text (str): The input text to clean.

    Returns:
        str: The cleaned text.
    '''
    lower_case = text.lower()
    return re.sub(r'[^\w\s]', '', lower_case)


def tokenize(text: str) -> list[str]:
    '''
    Tokenizes the input text into a list of strings.

    Args:
        text (str): The input text to tokenize.

    Returns:
        list[str]: A list of tokenized strings.
    '''
    return clean_text(text).split()
