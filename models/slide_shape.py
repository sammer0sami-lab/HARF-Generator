from dataclasses import dataclass


@dataclass
class SlideShape:
    """
    Represents a single shape in a PowerPoint slide.
    """

    name: str = ""
    text: str = ""

    shape_type: str = ""

    left: int = 0
    top: int = 0
    width: int = 0
    height: int = 0

    has_text: bool = False
    is_picture: bool = False
    is_group: bool = False