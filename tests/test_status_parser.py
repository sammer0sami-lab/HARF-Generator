from parsers.status_parser import extract_status


def test_extract_status():

    texts = [
        "LOCATION",
        "STATUS : Available"
    ]

    assert extract_status(texts) == "Available"


def test_extract_status_date():

    texts = [
        "STATUS : 31/12/2026"
    ]

    assert extract_status(texts) == "31/12/2026"


def test_extract_status_missing():

    assert extract_status(["LOCATION"]) == ""