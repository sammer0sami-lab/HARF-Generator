from engine.inspector import PresentationInspector
from engine.presentation_generator import PresentationGenerator
from engine.reader import PowerPointReader
from layout.analyzer import LayoutAnalyzer
from layout.matcher import TemplateMatcher
from semantic.analyzer import SemanticAnalyzer
from template_engine.scanner import TemplateScanner


def main():

    print("=" * 60)
    print("HARF Studio v0.7")
    print("=" * 60)

    # --------------------------------------------------
    # Normal HARF pipeline
    # --------------------------------------------------

    generator = PresentationGenerator(
        "input/source.pptx",
        "templates/HARF_Master.pptx",
    )

    billboards = generator.generate()

    print(f"\nBillboards found: {len(billboards)}\n")

    for billboard in billboards[:5]:
        print(billboard)

    # --------------------------------------------------
    # Semantic Engine Preview
    # --------------------------------------------------

    print("\n" + "=" * 60)
    print("Semantic Engine Preview")
    print("=" * 60)

    presentation = PowerPointReader("input/source.pptx").load()

    slides = PresentationInspector().inspect(presentation)

    semantic = SemanticAnalyzer().analyze(slides[2])  # Slide 3

    print(f"\nSlide Number : {semantic.slide_number}")
    print(f"Title        : {semantic.title}")
    print(f"Shapes       : {len(semantic.shapes)}")
    print(f"Photo Found  : {semantic.photo is not None}")

    print("\nDetected Fields")
    print("-" * 60)

    print("Location EN :", semantic.location_en)
    print("Street EN   :", semantic.street_en)
    print("Location AR :", semantic.location_ar)
    print("Street AR   :", semantic.street_ar)
    print("GPS         :", semantic.gps)
    print("Status      :", semantic.status)

    # --------------------------------------------------
    # Layout Engine Preview
    # --------------------------------------------------

    print("\n" + "=" * 60)
    print("Layout Engine Preview")
    print("=" * 60)

    layout = LayoutAnalyzer().analyze(semantic)

    print(f"\nRegions detected: {len(layout.regions)}\n")

    for region in layout.regions:

        print(
            f"{region.name:10} "
            f"({region.left}, {region.top}) "
            f"{region.width}x{region.height}"
        )

    # --------------------------------------------------
    # Template Matcher Preview
    # --------------------------------------------------

    print("\n" + "=" * 60)
    print("Template Matcher")
    print("=" * 60)

    matcher = TemplateMatcher()

    template = matcher.match(layout)

    if template:
        print(f"\nSelected Template : {template.name}")
    else:
        print("\nNo template matched.")

    # --------------------------------------------------
    # Template Scanner Preview
    # --------------------------------------------------

    print("\n" + "=" * 60)
    print("Template Scanner")
    print("=" * 60)

    catalog = TemplateScanner().scan("templates/HARF_Master.pptx")

    print(f"\nTemplates discovered: {len(catalog.all())}\n")

    for template in catalog.all():
        print(
            f"Slide {template.slide_number:2} | "
            f"{template.name:15} | "
            f"Regions: {', '.join(template.regions)}"
        )


if __name__ == "__main__":
    main()