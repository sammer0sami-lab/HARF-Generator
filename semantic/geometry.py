from models.slide_shape import SlideShape


class GeometryEngine:
    """
    Spatial helper functions for PowerPoint slides.
    """

    def __init__(self, shapes: list[SlideShape]):
        self.shapes = shapes

    # ---------------------------------------------------------
    # Basic search
    # ---------------------------------------------------------

    def find_by_name(self, name: str):

        for shape in self.shapes:
            if shape.name == name:
                return shape

        return None

    def find_by_text(self, text: str):

        text = text.strip()

        for shape in self.shapes:

            if shape.text.strip() == text:
                return shape

        return None

    def find_contains(self, keyword: str):
        """
        Find the first text shape containing a keyword.
        Example:
            GPS: 33...
            STATUS : Available
        """

        keyword = keyword.upper()

        for shape in self.shapes:

            if not shape.has_text:
                continue

            if keyword in shape.text.upper():
                return shape

        return None

    def find_picture(self):

        for shape in self.shapes:

            if shape.is_picture:
                return shape

        return None

    # ---------------------------------------------------------
    # Distance
    # ---------------------------------------------------------

    def distance(self, a: SlideShape, b: SlideShape):

        dx = abs(a.left - b.left)
        dy = abs(a.top - b.top)

        return dx + dy

    # ---------------------------------------------------------
    # Generic nearest text
    # ---------------------------------------------------------

    def nearest_text(
        self,
        reference: SlideShape,
        ignore_labels: set[str] | None = None,
    ):

        if ignore_labels is None:
            ignore_labels = set()

        candidate = None
        best = float("inf")

        for shape in self.shapes:

            if shape == reference:
                continue

            if not shape.has_text:
                continue

            value = shape.text.strip()

            if not value:
                continue

            if value == "|":
                continue

            if value.upper() in ignore_labels:
                continue

            if value in ignore_labels:
                continue

            d = self.distance(reference, shape)

            if d < best:
                best = d
                candidate = shape

        return candidate

    # ---------------------------------------------------------
    # Directional helpers
    # ---------------------------------------------------------

    def nearest_below(self, reference: SlideShape):

        candidate = None
        best = float("inf")

        for shape in self.shapes:

            if shape == reference:
                continue

            if not shape.has_text:
                continue

            if shape.top <= reference.top:
                continue

            d = self.distance(reference, shape)

            if d < best:
                best = d
                candidate = shape

        return candidate

    def nearest_right(self, reference: SlideShape):

        candidate = None
        best = float("inf")

        for shape in self.shapes:

            if shape == reference:
                continue

            if not shape.has_text:
                continue

            if shape.left <= reference.left:
                continue

            d = self.distance(reference, shape)

            if d < best:
                best = d
                candidate = shape

        return candidate

    # ---------------------------------------------------------
    # Debug helpers
    # ---------------------------------------------------------

    def all_text(self):

        return [s for s in self.shapes if s.has_text]

    def all_pictures(self):

        return [s for s in self.shapes if s.is_picture]