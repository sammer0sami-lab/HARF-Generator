from pptx import Presentation

from engine.billboard_extractor import BillboardExtractor
from engine.inspector import PresentationInspector
from engine.reader import PowerPointReader


class PresentationGenerator:

    def __init__(self,
                 source_ppt,
                 template_ppt):

        self.source_ppt = source_ppt
        self.template_ppt = template_ppt

    def generate(self):

        print("Loading source presentation...")
        source = PowerPointReader(self.source_ppt).load()

        print("Inspecting slides...")
        slides = PresentationInspector().inspect(source)

        extractor = BillboardExtractor()

        billboards = []

        for slide in slides:

            billboard = extractor.extract(slide)

            if billboard.code:
                billboards.append(billboard)

        print(f"\nBillboards found: {len(billboards)}")

        return billboards