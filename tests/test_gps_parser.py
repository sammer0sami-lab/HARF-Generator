from parsers.gps_parser import extract_gps


def test_extract_gps():

    texts = [
        "LOCATION",
        'GPS: 33°19\'04.0"N 44°20\'33.0"E'
    ]

    assert extract_gps(texts) == '33°19\'04.0"N 44°20\'33.0"E'


def test_extract_gps_missing():

    assert extract_gps(["LOCATION"]) == ""