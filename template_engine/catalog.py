from template_engine.template import TemplateDefinition


class TemplateCatalog:
    """
    Stores all discovered templates.
    """

    def __init__(self):

        self.templates: list[TemplateDefinition] = []

    def add(self, template: TemplateDefinition):

        self.templates.append(template)

    def all(self):

        return self.templates

    def find(self, name: str):

        for template in self.templates:

            if template.name == name:
                return template

        return None