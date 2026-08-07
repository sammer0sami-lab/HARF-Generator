from dataclasses import dataclass
from typing import Any


@dataclass
class TemplateField:
    """
    Represents one editable field inside a template slide.
    """

    name: str

    value: str

    shape: Any

    field_type: str
