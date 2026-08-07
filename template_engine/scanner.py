from engine.inspector import PresentationInspector
from engine.reader import PowerPointReader
from layout.analyzer import LayoutAnalyzer
from semantic.analyzer import SemanticAnalyzer
from template_engine.catalog import TemplateCatalog
from template_engine.template import TemplateDefinition


class TemplateScanner:
    """
    Reads HARF_Master.pptx and builds
    a catalog of available layouts.
    """

    def scan(self, template_path):

        catalog = TemplateCatalog()

        presentation = PowerPointReader(template_path).load()

        slides = PresentationInspector().inspect(presentation)

        semantic_engine = SemanticAnalyzer()
        layout_engine = LayoutAnalyzer()

        for slide in slides:

            semantic = semantic_engine.analyze(slide)

            layout = layout_engine.analyze(semantic)

            template = TemplateDefinition(
                slide_number=slide.number,
                name=f"Template_{slide.number}",
                regions=[r.name for r in layout.regions],
                width=layout.width,
                height=layout.height,
            )

            catalog.add(template)

        return catalog