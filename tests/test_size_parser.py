from parsers.size_parser import extract_size


def test_extract_size():

    texts = [
        "LOCATION",
        "13 x 5m",
        "GPS: ...."
    ]

    assert extract_size(texts) == (13.0, 5.0)


def test_extract_size_with_symbol():

    texts = [
        "15 × 6 m"
    ]

    assert extract_size(texts) == (15.0, 6.0)


def test_extract_size_missing():

    texts = [
        "LOCATION"
    ]

    assert extract_size(texts) == (None, None)