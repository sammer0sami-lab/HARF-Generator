from parsers.common import GPS_PATTERN


def extract_gps(texts: list[str]) -> str:
    """
    Extract GPS coordinates from slide text.
    """

    for text in texts:
        match = GPS_PATTERN.match(text.strip())

        if match:
            return match.group(1).strip()

    return ""