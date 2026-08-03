from dataclasses import dataclass


@dataclass
class Billboard:
    slide_number: int

    code: str = ""

    location_en: str = ""
    street_en: str = ""

    location_ar: str = ""
    street_ar: str = ""

    width: float | None = None
    height: float | None = None
    area: float | None = None

    gps: str = ""

    status: str = ""

    image_path: str = ""