from pptx import Presentation

prs = Presentation("templates/HARF_Master.pptx")

slide = prs.slides[1]

for shape in slide.shapes:

    if not hasattr(shape, "text_frame"):
        continue

    print("=" * 80)
    print(shape.name)

    for p, paragraph in enumerate(shape.text_frame.paragraphs):

        print(f"Paragraph {p}")

        for r, run in enumerate(paragraph.runs):

            print(f"   Run {r}: '{run.text}'")