from copy import deepcopy

from pptx.slide import Slide


class SlideCloner:
    """
    Creates a copy of an existing slide.

    At this stage we simply duplicate every XML shape
    from the template slide.
    """

    def clone(self, source_slide: Slide, target_slide: Slide):

        # Copy every shape XML

        for shape in source_slide.shapes:
            new_element = deepcopy(shape.element)
            target_slide.shapes._spTree.insert_element_before(
                new_element,
                "p:extLst",
            )

        return target_slide