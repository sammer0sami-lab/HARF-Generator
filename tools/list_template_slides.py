from pptx import Presentation

prs = Presentation("templates/HARF_Master.pptx")

for i, slide in enumerate(prs.slides):
    print("=" * 60)
    print(f"Slide {i}")

    for shape in slide.shapes:
        if hasattr(shape, "text"):
            text = shape.text.strip()
            if text:
                print(f"- {text[:80]}")