from dataclasses import dataclass


@dataclass
class LayoutRegion:
    """
    Represents a logical region on a slide.
    Example: title, photo, sidebar, footer, etc.
    """

    name: str

    left: int
    top: int
    width: int
    height: int

    def right(self) -> int:
        return self.left + self.width

    def bottom(self) -> int:
        return self.top + self.height

    def center_x(self) -> int:
        return self.left + self.width // 2

    def center_y(self) -> int:
        return self.top + self.height // 2
