from dataclasses import dataclass

from models.layout import Layout
from models.semantic_slide import SemanticSlide
from template_engine.template import Template


@dataclass
class RenderContext:
    """
    Everything required to render one slide.
    """

    semantic: SemanticSlide
    layout: Layout
    template: Template