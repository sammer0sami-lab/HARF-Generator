from models.template_instance import TemplateInstance


class PlaceholderFinder:
    """
    Discovers editable placeholders inside a template slide.
    """

    def discover(self, template: TemplateInstance):

        placeholders = {}

        for shape in template.slide.shapes:

            if not hasattr(shape, "text"):
                continue

            text = shape.text.strip()

            if not text:
                continue

            placeholders[text.upper()] = shape

        template.placeholders = placeholders

        return template