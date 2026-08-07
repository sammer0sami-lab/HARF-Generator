from dataclasses import dataclass, field
from models.layout_region import LayoutRegion


@dataclass
class Layout:
    """
    Represents the overall layout structure of a slide.
    """

    slide_number: int

    width: int = 0
    height: int = 0

    regions: list[LayoutRegion] = field(default_factory=list)

    def add_region(self, region: LayoutRegion):
        self.regions.append(region)

    def get(self, name: str):
        for region in self.regions:
            if region.name == name:
                return region
        return None
