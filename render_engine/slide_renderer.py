from render_engine.shape_cloner import ShapeCloner


class SlideRenderer:
    """
    Builds a slide from supported shapes.
    """

    def __init__(self):

        self.shape_cloner = ShapeCloner()

    def render(
        self,
        source_slide,
        target_slide,
    ):

        for shape in source_slide.shapes:

            self.shape_cloner.clone(
                shape,
                target_slide,
            )

        return target_slide