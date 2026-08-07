from pptx import Presentation

from models.template_instance import TemplateInstance


class TemplateLoader:
    """
    Loads all template slides from HARF_Master.pptx.
    """

    def load(self, template_path: str):

        presentation = Presentation(template_path)

        templates = []

        for index, slide in enumerate(presentation.slides, start=1):

            template = TemplateInstance(
                slide_index=index,
                slide=slide,
            )

            templates.append(template)

        return templates