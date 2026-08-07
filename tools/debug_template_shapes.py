import os
import sys

sys.path.insert(
    0,
    os.path.dirname(
        os.path.dirname(__file__)
    )
)


from template_fill.template_loader import TemplateLoader


print("=" * 60)
print("TEMPLATE SHAPE DEBUG")
print("=" * 60)



loader = TemplateLoader()

templates = loader.load(
    "templates/HARF_Master.pptx"
)


template = templates[1]


print("Slide:", template.slide_index)

print()


for index, shape in enumerate(template.slide.shapes):

    print("-" * 60)

    print("SHAPE:", index)

    print(
        "TYPE:",
        shape.shape_type
    )


    if hasattr(shape, "text"):

        print("TEXT:")
        print(
            repr(shape.text)
        )


    if hasattr(shape, "text_frame"):

        print()

        print("PARAGRAPHS:")

        for p_index, p in enumerate(
            shape.text_frame.paragraphs
        ):

            print(
                p_index,
                repr(p.text)
            )


print("=" * 60)
