from .detector import FieldDetector


class TemplateSemanticAnalyzer:
    """
    Converts a template slide into semantic fields.
    """

    def analyze(self, template):

        detector = FieldDetector()

        template.fields = detector.detect(template)

        return template
