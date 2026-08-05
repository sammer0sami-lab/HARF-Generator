from parsers.common import STATUS_PATTERN


def extract_status(texts: list[str]) -> str:
    """
    Extract billboard status.
    """

    for text in texts:
        match = STATUS_PATTERN.match(text.strip())

        if match:
            return match.group(1).strip()

    return ""