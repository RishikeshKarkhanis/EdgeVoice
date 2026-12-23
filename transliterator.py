import re

from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate


def to_roman(text: str) -> str:

    def convert(match):

        return transliterate(match.group(), sanscript.DEVANAGARI, sanscript.ITRANS)

    text = re.sub(r"[\u0900-\u097F]+", convert, text)

    replacements = {
        "aa": "a",
        "ii": "i",
        "uu": "u",
        "RRi": "ri",
        "shh": "sh",
        "M": "n",
        "H": "h",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text.lower().strip()
