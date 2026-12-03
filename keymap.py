# Exact macOS keyboard layout mapping: English (QWERTY) <-> Ukrainian

EN_CHARS = "`qwertyuiop[]asdfghjkl;'zxcvbnm,.~QWERTYUIOP{}ASDFGHJKL:\"ZXCVBNM<>?"
UA_CHARS = "ґйцукенгшщзхїфівапролджєячсмитьбюҐЙЦУКЕНГШЩЗХЇФІВАПРОЛДЖЄЯЧСМИТЬБЮ,"

EN_TO_UA = str.maketrans(EN_CHARS, UA_CHARS)
UA_TO_EN = str.maketrans(UA_CHARS, EN_CHARS)

# Bigrams/combinations that are impossible in English but common when typing Ukrainian on EN layout
UA_ON_EN_PATTERNS = {
    "ghb", "plh", "lhz", "zcr", "vty", "rjv", "nht", "cgh", "rjy", "dfi", "yfc", "xfc"
}

# Patterns indicating English typed on Ukrainian layout
EN_ON_UA_PATTERNS = {
    "руд", "цщк", "ері", "еуз", "зкщ", "ьуі", "іек", "сщт"
}


def convert_text(text: str, direction: str = "auto") -> str:
    """Converts text between EN and UA keyboard layouts."""
    if direction == "en_to_ua":
        return text.translate(EN_TO_UA)
    if direction == "ua_to_en":
        return text.translate(UA_TO_EN)

    # Auto-detect direction based on character set
    has_cyrillic = any("а" <= ch.lower() <= "я" or ch.lower() in "ґєії" for ch in text)
    return text.translate(UA_TO_EN if has_cyrillic else EN_TO_UA)


def needs_auto_fix(word: str) -> bool:
    """Heuristic check to determine if a typed word was likely entered in the wrong layout."""
    lower_word = word.lower()
    if len(lower_word) < 3:
        return False
    return any(pattern in lower_word for pattern in UA_ON_EN_PATTERNS | EN_ON_UA_PATTERNS)
