from render_engine.text_renderer import TextRenderer


class ShapeCloner:
    """
    Clones supported PowerPoint shapes.

    Current support:

    ✓ Text boxes

    Future:
        • Pictures
        • AutoShapes
        • Tables
        • Charts
    """

    def __init__(self):

        self.text_renderer = TextRenderer()

    def clone(self, source_shape, target_slide):

        if source_shape.has_text_frame:

            return self.text_renderer.render(
                source_shape,
                target_slide,
            )

        return None