from pptx import Presentation
from pathlib import Path

ppt_path = Path("input/source.pptx")

if not ppt_path.exists():
    print(f"❌ File not found: {ppt_path}")
    exit()

prs = Presentation(str(ppt_path))

print("=" * 60)
print(f"Presentation: {ppt_path.name}")
print(f"Slides: {len(prs.slides)}")
print("=" * 60)

for i, slide in enumerate(prs.slides, start=1):
    print(f"\nSlide {i}")

    for shape in slide.shapes:
        if hasattr(shape, "text"):
            text = shape.text.strip()
            if text:
                print(f"  TEXT: {text[:100]}")