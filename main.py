from core.reader import PowerPointReader


def main():

    print("=" * 60)
    print("HARF Studio v0.1")
    print("=" * 60)

    reader = PowerPointReader("input/source.pptx")

    presentation = reader.load()

    print(f"Presentation loaded successfully.")
    print(f"Slides : {len(presentation.slides)}")


if __name__ == "__main__":
    main()