"""
HARF Studio Render Engine

This package contains the complete rendering pipeline used to
generate HARF presentations from semantic billboard data.

Pipeline

PresentationRenderer
        │
        ▼
SlideRenderer
        │
        ▼
SlideCloner
        │
        ▼
ShapeCloner
      ├── TextRenderer
      └── ImageRenderer
"""

from .cloner import SlideCloner
from .image_renderer import ImageRenderer
from .presentation_renderer import PresentationRenderer
from .shape_cloner import ShapeCloner
from .slide_renderer import SlideRenderer
from .text_renderer import TextRenderer

__version__ = "0.8"

__all__ = [
    "ImageRenderer",
    "PresentationRenderer",
    "ShapeCloner",
    "SlideCloner",
    "SlideRenderer",
    "TextRenderer",
]