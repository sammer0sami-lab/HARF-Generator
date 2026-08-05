from parsers.common import SIZE_PATTERN


def extract_size(texts: list[str]) -> tuple[float | None, float | None]:
    """
    Returns:

        (width, height)

    Example:

        '13 x 5 m'
            -> (13.0, 5.0)
    """

    for text in texts:

        match = SIZE_PATTERN.search(text)

        if match:
            width = float(match.group(1))
            height = float(match.group(2))

            return width, height

    return None, None