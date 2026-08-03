from core.reader import PowerPointReader
from core.inspector import PresentationInspector


def main():

    print("=" * 60)
    print("HARF Studio v0.2")
    print("=" * 60)

    reader = PowerPointReader("input/source.pptx")
    presentation = reader.load()

    inspector = PresentationInspector()
    slides = inspector.inspect(presentation)

    print(f"\nSlides found: {len(slides)}\n")

    for slide in slides[:5]:  # only first 5 slides for now
        print("-" * 60)
        print(f"Slide {slide.number}")
        print(f"Layout      : {slide.layout_name}")
        print(f"Images      : {slide.image_count}")
        print(f"Text Boxes  : {slide.text_boxes}")
        print(f"Tables      : {slide.table_count}")

        if slide.texts:
            print("\nText:")
            for text in slide.texts:
                print(f"  • {text[:80]}")

    print("\nInspection complete.")


if __name__ == "__main__":
    main()