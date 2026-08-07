from dataclasses import dataclass, field


@dataclass
class TemplateDefinition:
    """
    One template discovered from HARF_Master.pptx.
    """

    slide_number: int

    name: str

    regions: list[str] = field(default_factory=list)

    width: int = 0
    height: int = 0