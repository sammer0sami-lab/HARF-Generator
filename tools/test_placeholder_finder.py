import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from template_fill import TemplateLoader
from template_fill.placeholder_finder import PlaceholderFinder

loader = TemplateLoader()
templates = loader.load("templates/HARF_Master.pptx")

finder = PlaceholderFinder()

template = finder.discover(templates[1])

print("=" * 60)
print("Placeholder Finder")
print("=" * 60)

print()

print("Placeholders discovered:")

print()

for key in sorted(template.placeholders):
    print(key)
