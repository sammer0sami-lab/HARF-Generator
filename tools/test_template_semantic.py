import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from template_fill import TemplateLoader
from template_semantic.detector import FieldDetector

loader = TemplateLoader()
templates = loader.load("templates/HARF_Master.pptx")

template = templates[1]

detector = FieldDetector()
fields = detector.detect(template)

print("=" * 60)
print("Template Semantic Engine")
print("=" * 60)
print()

for field in fields:
    print(f"{field.name:<15} -> {field.value}")