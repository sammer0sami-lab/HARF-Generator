from models.layout import Layout
from models.layout_region import LayoutRegion


class LayoutAnalyzer:
    """
    Detects the logical layout of a semantic slide.

    This version is intentionally simple. It identifies
    the major regions of the slide so later versions can
    match them against HARF templates.
    """

    def analyze(self, semantic_slide):

        layout = Layout(
            slide_number=semantic_slide.slide_number,
        )

        # -----------------------------------------
        # Title
        # -----------------------------------------

        if semantic_slide.title:

            title_shape = None

            for shape in semantic_slide.shapes:

                if shape.text == semantic_slide.title:
                    title_shape = shape
                    break

            if title_shape:

                layout.add_region(
                    LayoutRegion(
                        name="title",
                        left=title_shape.left,
                        top=title_shape.top,
                        width=title_shape.width,
                        height=title_shape.height,
                    )
                )

        # -----------------------------------------
        # Photo
        # -----------------------------------------

        if semantic_slide.photo:

            photo = semantic_slide.photo

            layout.add_region(
                LayoutRegion(
                    name="photo",
                    left=photo.left,
                    top=photo.top,
                    width=photo.width,
                    height=photo.height,
                )
            )

        return layout