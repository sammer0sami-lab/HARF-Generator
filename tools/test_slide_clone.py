import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from render_engine.presentation_renderer import PresentationRenderer

renderer = PresentationRenderer()

renderer.render(
    "templates/HARF_Master.pptx",
    "output/cloned_template.pptx",
)

print()
print("=" * 60)
print("Slide cloned successfully.")
print("=" * 60)