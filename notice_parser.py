import re
from datetime import datetime


DATE_PATTERNS = (
    (re.compile(r"\b\d{4}-\d{2}-\d{2}\b"), ("%Y-%m-%d",)),
    (re.compile(r"\b\d{1,2}/\d{1,2}/\d{4}\b"), ("%d/%m/%Y", "%m/%d/%Y")),
    (
        re.compile(
            r"\b\d{1,2}(?:st|nd|rd|th)?\s+"
            r"(?:January|February|March|April|May|June|July|August|September|"
            r"October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|"
            r"Oct|Nov|Dec),?\s+\d{4}\b",
            re.IGNORECASE,
        ),
        ("%d %B %Y", "%d %b %Y"),
    ),
)

DEADLINE_KEYWORDS = (
    "deadline",
    "due date",
    "last date",
    "submit by",
    "no later than",
)

ELIGIBILITY_KEYWORDS = (
    "eligible",
    "eligibility",
    "qualification",
    "must have",
    "minimum",
    "criteria",
    "required",
)

ACTION_KEYWORDS = (
    "apply",
    "submit",
    "register",
    "upload",
    "attend",
    "contact",
    "pay",
    "bring",
)


def split_sentences(text):
    """Split notice text at sentence punctuation and line breaks."""
    parts = re.split(r"(?<=[.!?])\s+|[\r\n]+", text.strip())
    sentences = []
    seen = set()

    for part in parts:
        sentence = " ".join(part.split())
        key = sentence.casefold()
        if sentence and key not in seen:
            sentences.append(sentence)
            seen.add(key)

    return sentences


def _is_valid_date(value, formats):
    value = re.sub(r"(?<=\d)(?:st|nd|rd|th)\b", "", value, flags=re.IGNORECASE)
    for date_format in formats:
        try:
            datetime.strptime(value.replace(",", ""), date_format)
            return True
        except ValueError:
            continue
    return False


def contains_date(sentence):
    """Return whether a sentence contains a valid supported calendar date."""
    for pattern, formats in DATE_PATTERNS:
        for match in pattern.finditer(sentence):
            if _is_valid_date(match.group(), formats):
                return True
    return False


def _contains_keyword(sentence, keywords):
    lowered = sentence.casefold()
    return any(keyword in lowered for keyword in keywords)


def analyze_notice(text):
    """Return unique sentences matched to deadline, eligibility, and action."""
    sentences = split_sentences(text)
    return {
        "Possible deadlines": [
            sentence
            for sentence in sentences
            if contains_date(sentence)
            or _contains_keyword(sentence, DEADLINE_KEYWORDS)
        ],
        "Possible eligibility requirements": [
            sentence
            for sentence in sentences
            if _contains_keyword(sentence, ELIGIBILITY_KEYWORDS)
        ],
        "Possible actions": [
            sentence
            for sentence in sentences
            if _contains_keyword(sentence, ACTION_KEYWORDS)
        ],
    }
