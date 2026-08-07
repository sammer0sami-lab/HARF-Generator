import os
import sys

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(__file__))
)


from engine.billboard_extractor import BillboardExtractor
from engine.inspector import PresentationInspector
from engine.reader import PowerPointReader

from template_fill import (
    TemplateFiller,
    TemplateLoader,
)

from template_semantic.detector import FieldDetector


print("=" * 60)
print("HARF Template Fill Test")
print("=" * 60)
print()


# -----------------------------------------------------
# Load source presentation
# -----------------------------------------------------

reader = PowerPointReader(
    "input/source.pptx"
)

presentation = reader.load()


# -----------------------------------------------------
# Inspect slides
# -----------------------------------------------------

inspector = PresentationInspector()

slides = inspector.inspect(
    presentation
)


print("Slides loaded:", len(slides))


# -----------------------------------------------------
# Extract billboard
# -----------------------------------------------------

extractor = BillboardExtractor()

billboard = extractor.extract(
    slides[2]
)


print()
print("Billboard")
print("-" * 60)

print("CODE      :", billboard.code)
print("LOCATION  :", billboard.location_en)
print("ARABIC    :", billboard.location_ar)
print("SIZE      :", billboard.width, "x", billboard.height)
print("AREA      :", billboard.area)
print("GPS       :", billboard.gps)


# -----------------------------------------------------
# Load template
# -----------------------------------------------------

loader = TemplateLoader()

templates = loader.load(
    "templates/HARF_Master.pptx"
)

template = templates[1]


print()
print("Templates loaded:", len(templates))


# -----------------------------------------------------
# Detect fields
# -----------------------------------------------------

detector = FieldDetector()

fields = detector.detect(
    template
)


template.placeholders = {
    field.name: field
    for field in fields
}


print()
print("Detected Fields")
print("-" * 60)

for field in fields:

    print(
        f"{field.name:<15} -> {field.value} | paragraph {field.paragraph_index}"
    )


# -----------------------------------------------------
# Fill template
# -----------------------------------------------------

filler = TemplateFiller()

filler.fill(
    template,
    billboard
)


# -----------------------------------------------------
# Result
# -----------------------------------------------------

print()
print("=" * 60)
print("FILLED TEMPLATE RESULT")
print("=" * 60)


for field in template.placeholders.values():

    paragraph = (
        field.shape
        .text_frame
        .paragraphs[field.paragraph_index]
        .text
    )

    print(
        f"{field.name:<15} -> {paragraph}"
    )
