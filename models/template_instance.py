from dataclasses import dataclass, field
from typing import Any

from models.template_field import TemplateField


@dataclass
class TemplateInstance:
    """
    Represents one template slide loaded from HARF_Master.pptx.
    """

    # Index of the slide inside the template presentation
    slide_index: int

    # python-pptx Slide object
    slide: Any

    # Raw placeholders discovered in the slide
    placeholders: dict = field(default_factory=dict)

    # Semantic fields detected by the Template Semantic Analyzer
    fields: list[TemplateField] = field(default_factory=list)

    # Human-readable layout name
    layout_name: str = ""