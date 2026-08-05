from dataclasses import dataclass, field

from models.slide_shape import SlideShape


@dataclass
class SemanticSlide:
    """
    High-level semantic representation of a slide.
    """

    slide_number: int

    shapes: list[SlideShape] = field(default_factory=list)

    title: str = ""

    location_en: str = ""
    street_en: str = ""

    location_ar: str = ""
    street_ar: str = ""

    gps: str = ""
    status: str = ""

    width: float | None = None
    height: float | None = None
    area: float | None = None

    photo: SlideShape | None = None