import re
from typing import Optional


def split_words(text: str) -> list[str]:
    """Разбивает текст на последовательности букв в нижнем регистре."""
    return re.findall(r"[^\W\d_]+", text.lower())


def count_word_frequencies(words: list[str]) -> dict[str, int]:
    """Подсчитывает вхождения слов, не изменяя исходный список."""
    return dict(map(lambda word: (word, words.count(word)), dict.fromkeys(words)))
 

def top_word(freq: dict[str, int]) -> Optional[str]:
    """Возвращает наиболее частое слово или None для пустого словаря."""
    return max(freq, key=freq.get, default=None)


print("Слова:", split_words("Кот, пёс, КОТ!"))
print("Частоты:", count_word_frequencies(split_words("Кот, пёс, КОТ!")))
print(
    "Самое частое слово:",
    top_word(count_word_frequencies(split_words("Кот, пёс, КОТ!"))),
)
