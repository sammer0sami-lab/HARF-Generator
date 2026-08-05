from pptx import Presentation

prs = Presentation("templates/HARF_Master.pptx")

slide = prs.slides[2]   # billboard slide

print("=" * 80)

for i, shape in enumerate(slide.shapes):

    print(f"Shape #{i}")
    print(f"Name       : {shape.name}")
    print(f"Type       : {shape.shape_type}")

    print(f"Left       : {shape.left}")
    print(f"Top        : {shape.top}")
    print(f"Width      : {shape.width}")
    print(f"Height     : {shape.height}")

    if hasattr(shape, "text"):
        print("Text:")
        print(shape.text)

    print("-" * 80)