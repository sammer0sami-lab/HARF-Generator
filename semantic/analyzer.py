from models.semantic_slide import SemanticSlide
from semantic.geometry import GeometryEngine


class SemanticAnalyzer:
    """
    Converts a raw SlideInfo into a SemanticSlide.

    This class understands the logical structure of a slide
    rather than simply reading text in sequence.
    """

    def analyze(self, slide):

        semantic = SemanticSlide(
            slide_number=slide.number,
            shapes=slide.shapes,
        )

        geometry = GeometryEngine(slide.shapes)

        # -----------------------------------------------------
        # First image
        # -----------------------------------------------------

        semantic.photo = geometry.find_picture()

        # -----------------------------------------------------
        # First title
        # -----------------------------------------------------

        for shape in slide.shapes:
            if shape.has_text:
                semantic.title = shape.text
                break

        # -----------------------------------------------------
        # English fields
        # -----------------------------------------------------

        location = geometry.find_by_text("LOCATION")
        street = geometry.find_by_text("STREET")
        gps = geometry.find_by_text("GPS")
        status = geometry.find_by_text("STATUS")

        if location:
            value = geometry.nearest_below(location)
            if value:
                semantic.location_en = value.text

        if street:
            value = geometry.nearest_below(street)
            if value:
                semantic.street_en = value.text

        if gps:
            value = geometry.nearest_below(gps)
            if value:
                semantic.gps = value.text

        if status:
            value = geometry.nearest_below(status)
            if value:
                semantic.status = value.text

        # -----------------------------------------------------
        # Arabic fields
        # -----------------------------------------------------

        location_ar = geometry.find_by_text("الموقع")
        street_ar = geometry.find_by_text("الشارع")

        if location_ar:
            value = geometry.nearest_below(location_ar)
            if value:
                semantic.location_ar = value.text

        if street_ar:
            value = geometry.nearest_below(street_ar)
            if value:
                semantic.street_ar = value.text

        return semantic