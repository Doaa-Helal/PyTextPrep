"""Text helpers used by the Franco step.

From pytextprep, Copyright (c) 2026 Mohamed Samir, MIT License.
"""
import re

_TOKENS = re.compile(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*")
_ARABIC_FORMS = {
    **dict.fromkeys([*range(0x064B, 0x0653), 0x0670, 0x0640]),  # drop tashkeel
    **dict.fromkeys([0x0622, 0x0623, 0x0625], "ا"),
    0x0649: "ي",
    0x0629: "ه",
}


def normalize_whitespace(text: str) -> str:
    """Collapse whitespace runs to one space and trim the ends."""
    return re.sub(r"\s+", " ", text).strip()


def word_tokenize(text: str) -> list[str]:
    """Return the Latin words, dropping punctuation."""
    return _TOKENS.findall(text)


def normalize_arabic(text: str) -> str:
    """Drop tashkeel and fold alef, alef maksura and taa marbuta forms."""
    return text.translate(_ARABIC_FORMS)
