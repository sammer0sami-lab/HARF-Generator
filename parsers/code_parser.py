import re


CODE_PATTERN = re.compile(r"^\s*CODE\s*:\s*(.+)$", re.IGNORECASE)


def extract_code(texts: list[str]) -> str:
    """
    Extracts the billboard code from a list of text strings.

    Example:
        CODE: BA-MNS 1
            -> BA-MNS 1
    """

    for text in texts:
        match = CODE_PATTERN.match(text.strip())

        if match:
            return match.group(1).strip()

    return ""