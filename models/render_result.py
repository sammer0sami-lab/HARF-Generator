from dataclasses import dataclass


@dataclass
class RenderResult:
    """
    Result of rendering a slide.
    """

    slide_number: int

    success: bool = True

    warnings: list[str] | None = None
    errors: list[str] | None = None