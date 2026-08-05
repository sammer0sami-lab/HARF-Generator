from parsers.code_parser import extract_code


def test_extract_code():

    texts = [
        "LOCATION",
        "Near Zain",
        "CODE: BA-MNS 1",
        "GPS: 33°19'04.0\"N 44°20'33.0\"E"
    ]

    assert extract_code(texts) == "BA-MNS 1"