from pptx import Presentation

from render_engine.slide_renderer import SlideRenderer


class PresentationRenderer:
    """
    Renders a new presentation from a template.
    """

    def __init__(self):
        self.slide_renderer = SlideRenderer()

    def render(
        self,
        template_path,
        output_path,
    ):

        template = Presentation(template_path)

        # Create a brand-new presentation
        output = Presentation()

        # Blank slide layout
        blank_layout = output.slide_layouts[6]

        # No need to remove a default slide.
        # New python-pptx versions already start empty.

        source_slide = template.slides[1]

        target_slide = output.slides.add_slide(blank_layout)

        self.slide_renderer.render(
            source_slide,
            target_slide,
        )

        output.save(output_path)

        return output_path