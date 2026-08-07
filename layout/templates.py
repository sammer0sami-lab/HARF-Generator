from dataclasses import dataclass, field


@dataclass
class LayoutTemplate:
    """
    Represents one HARF layout template.

    This is NOT a PowerPoint template.

    It is simply a description of what a template
    contains so the matcher can compare layouts.
    """

    name: str

    required_regions: list[str] = field(default_factory=list)

    optional_regions: list[str] = field(default_factory=list)

    priority: int = 0