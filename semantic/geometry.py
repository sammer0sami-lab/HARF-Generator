from models.slide_shape import SlideShape


class GeometryEngine:
    """
    Spatial helper functions for PowerPoint slides.

    The semantic analyzer uses this class to locate shapes
    based on their position instead of relying on the order
    of the extracted text.
    """

    def __init__(self, shapes: list[SlideShape]):
        self.shapes = shapes

    # ---------------------------------------------------------
    # Basic search
    # ---------------------------------------------------------

    def find_by_name(self, name: str):
        """
        Find a shape by its PowerPoint name.
        """
        for shape in self.shapes:
            if shape.name == name:
                return shape
        return None

    def find_by_text(self, text: str):
        """
        Find a shape containing the exact text.
        """
        text = text.strip()

        for shape in self.shapes:
            if shape.text.strip() == text:
                return shape

        return None

    def find_picture(self):
        """
        Return the first picture on the slide.
        """
        for shape in self.shapes:
            if shape.is_picture:
                return shape

        return None

    # ---------------------------------------------------------
    # Geometry helpers
    # ---------------------------------------------------------

    def nearest_below(self, reference: SlideShape):
        """
        Finds the closest text shape directly below another shape.
        """

        candidate = None
        best_distance = float("inf")

        for shape in self.shapes:

            if shape == reference:
                continue

            if not shape.has_text:
                continue

            # must be below
            if shape.top <= reference.top:
                continue

            distance = shape.top - reference.top

            if distance < best_distance:
                best_distance = distance
                candidate = shape

        return candidate

    def nearest_right(self, reference: SlideShape):
        """
        Finds the closest text shape to the right.
        """

        candidate = None
        best_distance = float("inf")

        for shape in self.shapes:

            if shape == reference:
                continue

            if not shape.has_text:
                continue

            if shape.left <= reference.left:
                continue

            distance = shape.left - reference.left

            if distance < best_distance:
                best_distance = distance
                candidate = shape

        return candidate

    # ---------------------------------------------------------
    # Debug helpers
    # ---------------------------------------------------------

    def all_text(self):
        """
        Returns all text shapes.
        """
        return [s for s in self.shapes if s.has_text]

    def all_pictures(self):
        """
        Returns all picture shapes.
        """
        return [s for s in self.shapes if s.is_picture]