from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

prs = Presentation("input/source.pptx")

slide = prs.slides[2]      # Billboard slide 3

print("=" * 80)
print("Slide 3 Shape Map")
print("=" * 80)

for i, shape in enumerate(slide.shapes):

    print(f"\nShape #{i}")
    print("-" * 80)

    print("Type   :", shape.shape_type)
    print("Name   :", shape.name)

    print("Left   :", shape.left)
    print("Top    :", shape.top)
    print("Width  :", shape.width)
    print("Height :", shape.height)

    if hasattr(shape, "text_frame"):
        text = shape.text.strip()

        if text:
            print("\nTEXT")
            print(text)