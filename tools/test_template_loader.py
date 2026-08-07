import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from template_fill import TemplateLoader


loader = TemplateLoader()

templates = loader.load("templates/HARF_Master.pptx")

print("=" * 60)
print("HARF Template Loader")
print("=" * 60)

print()

print(f"Templates loaded: {len(templates)}")

print()

for template in templates:
    print(
        f"Slide {template.slide_index:>2}"
    )
