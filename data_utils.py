def count_lines(text: str) -> int:
    """Возвращает количество строк в тексте."""
    return len(text.strip().splitlines())


def count_words(text: str) -> int:
    """Возвращает количество слов в тексте."""
    return len(text.split())


def find_word(text: str, word: str) -> bool:
    """Проверяет, есть ли слово в тексте."""
    return word.lower() in text.lower()
