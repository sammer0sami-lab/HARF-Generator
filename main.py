from engine.inspector import PresentationInspector
from engine.presentation_generator import PresentationGenerator
from engine.reader import PowerPointReader
from semantic.analyzer import SemanticAnalyzer


def main():

    print("=" * 60)
    print("HARF Studio v0.5")
    print("=" * 60)

    # ==========================================================
    # Generate billboards from the source presentation
    # ==========================================================

    print("\nGenerating billboards...\n")

    generator = PresentationGenerator(
        "input/source.pptx",
        "templates/HARF_Master.pptx",
    )

    billboards = generator.generate()

    print(f"Billboards found: {len(billboards)}\n")

    for billboard in billboards[:5]:
        print(billboard)

    # ==========================================================
    # Semantic Engine Preview
    # ==========================================================

    print("\n" + "=" * 60)
    print("Semantic Engine Preview")
    print("=" * 60)

    presentation = PowerPointReader("input/source.pptx").load()

    slides = PresentationInspector().inspect(presentation)

    analyzer = SemanticAnalyzer()

    semantic = analyzer.analyze(slides[2])   # Slide 3

    print(f"\nSlide Number : {semantic.slide_number}")
    print(f"Title        : {semantic.title}")
    print(f"Shapes       : {len(semantic.shapes)}")
    print(f"Photo Found  : {semantic.photo is not None}")

    print("\nDetected Fields")
    print("-" * 60)
    print(f"Location EN : {semantic.location_en}")
    print(f"Street EN   : {semantic.street_en}")
    print(f"Location AR : {semantic.location_ar}")
    print(f"Street AR   : {semantic.street_ar}")
    print(f"GPS         : {semantic.gps}")
    print(f"Status      : {semantic.status}")


if __name__ == "__main__":
    main()