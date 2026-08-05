LABELS = {
    "LOCATION",
    "STREET",
    "SIZE",
    "GPS",
    "STATUS",
    "الموقع",
    "الشارع",
    "القياس",
}


def clean(text):
    return text.strip()


def next_value(texts, start):

    for i in range(start + 1, len(texts)):

        t = clean(texts[i])

        if not t:
            continue

        if t == "|":
            continue

        if t.upper() in LABELS:
            continue

        if t in LABELS:
            continue

        return t

    return ""


def extract_locations(texts):

    result = {
        "location_en": "",
        "street_en": "",
        "location_ar": "",
        "street_ar": "",
    }

    for i, t in enumerate(texts):

        value = clean(t)

        if value.upper() == "LOCATION":
            result["location_en"] = next_value(texts, i)

        elif value.upper() == "STREET":
            result["street_en"] = next_value(texts, i)

        elif value == "الموقع":
            result["location_ar"] = next_value(texts, i)

        elif value == "الشارع":
            result["street_ar"] = next_value(texts, i)

    return result