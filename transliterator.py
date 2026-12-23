import re

from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

DEVANAGARI_PATTERN = re.compile(r"[\u0900-\u097F]+")


REPLACEMENTS = {
    "aa": "a",
    "ii": "i",
    "uu": "u",
    "RRi": "ri",
    "shh": "sh",
    "M": "n",
    "H": "h",
}


def normalize_hindi(text: str) -> str:

    for old, new in REPLACEMENTS.items():
        text = text.replace(old, new)

    return text.lower()


def convert_word(match: re.Match) -> str:

    roman = transliterate(match.group(), sanscript.DEVANAGARI, sanscript.ITRANS)

    return normalize_hindi(roman)


def to_roman(text: str) -> str:

    if not text:
        return ""

    text = DEVANAGARI_PATTERN.sub(convert_word, text)

    return text.strip()
