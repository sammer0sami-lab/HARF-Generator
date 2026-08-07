from dataclasses import dataclass
from typing import Any


@dataclass
class TemplateField:
    """
    Represents one semantic editable field inside a PowerPoint template.
    """

    name: str

    # Current placeholder value
    value: str

    # PowerPoint shape containing the field
    shape: Any

    # Type of field
    field_type: str = "text"

    # Exact paragraph index inside the textbox
    paragraph_index: int = 0
