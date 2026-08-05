from dataclasses import dataclass, field

from models.slide_shape import SlideShape


@dataclass
class SlideInfo:
    """
    Represents a PowerPoint slide after inspection.
    """

    number: int
    layout_name: str

    image_count: int
    text_boxes: int
    table_count: int

    # Backward compatibility
    texts: list[str] = field(default_factory=list)

    # New semantic foundation
    shapes: list[SlideShape] = field(default_factory=list)