from models.semantic_slide import SemanticSlide
from semantic.geometry import GeometryEngine

LABELS = {
    "LOCATION",
    "STREET",
    "SIZE",
    "GPS",
    "STATUS",
    "الموقع",
    "الشارع",
    "القياس",
}


class SemanticAnalyzer:
    """
    Converts a SlideInfo into a SemanticSlide using
    PowerPoint geometry instead of text order.
    """

    def analyze(self, slide):

        semantic = SemanticSlide(
            slide_number=slide.number,
            shapes=slide.shapes,
        )

        geometry = GeometryEngine(slide.shapes)

        # -----------------------------------------------------
        # Photo
        # -----------------------------------------------------

        semantic.photo = geometry.find_picture()

        # -----------------------------------------------------
        # Title
        # -----------------------------------------------------

        for shape in slide.shapes:

            if shape.has_text:
                semantic.title = shape.text
                break

        # -----------------------------------------------------
        # Helper
        # -----------------------------------------------------

        def extract(label_text):

            label = geometry.find_by_text(label_text)

            if not label:
                return ""

            value = geometry.nearest_text(
                label,
                ignore_labels=LABELS,
            )

            if value:
                return value.text

            return ""

        # -----------------------------------------------------
        # English
        # -----------------------------------------------------

        semantic.location_en = extract("LOCATION")
        semantic.street_en = extract("STREET")

        # GPS textbox already contains its value
        gps = geometry.find_contains("GPS")
        if gps:
            semantic.gps = (
                gps.text
                .replace("GPS", "")
                .replace(":", "")
                .strip()
            )

        # STATUS textbox already contains its value
        status = geometry.find_contains("STATUS")
        if status:
            semantic.status = (
                status.text
                .replace("STATUS", "")
                .replace(":", "")
                .strip()
            )

        # -----------------------------------------------------
        # Arabic
        # -----------------------------------------------------

        semantic.location_ar = extract("الموقع")
        semantic.street_ar = extract("الشارع")

        return semantic