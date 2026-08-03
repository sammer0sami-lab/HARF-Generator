from dataclasses import dataclass, field


@dataclass
class SlideInfo:
    number: int
    layout_name: str
    image_count: int
    text_boxes: int
    table_count: int
    texts: list[str] = field(default_factory=list)