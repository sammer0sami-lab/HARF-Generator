from pptx.enum.shapes import MSO_SHAPE_TYPE

from models.slide import SlideInfo
from models.slide_shape import SlideShape


class PresentationInspector:

    def inspect(self, presentation):

        slides = []

        for index, slide in enumerate(presentation.slides, start=1):

            image_count = 0
            text_boxes = 0
            table_count = 0

            texts = []
            shapes = []

            for shape in slide.shapes:

                # ------------------------
                # Statistics
                # ------------------------

                is_picture = shape.shape_type == MSO_SHAPE_TYPE.PICTURE
                is_group = shape.shape_type == MSO_SHAPE_TYPE.GROUP

                if is_picture:
                    image_count += 1

                if shape.has_table:
                    table_count += 1

                # ------------------------
                # Extract text
                # ------------------------

                text = ""

                if hasattr(shape, "text"):
                    text = shape.text.strip()

                    if text:
                        text_boxes += 1
                        texts.append(text)

                # ------------------------
                # Create SlideShape
                # ------------------------

                slide_shape = SlideShape(
                    name=getattr(shape, "name", ""),
                    text=text,
                    shape_type=str(shape.shape_type),
                    left=getattr(shape, "left", 0),
                    top=getattr(shape, "top", 0),
                    width=getattr(shape, "width", 0),
                    height=getattr(shape, "height", 0),
                    has_text=bool(text),
                    is_picture=is_picture,
                    is_group=is_group,
                )

                shapes.append(slide_shape)

            slides.append(
                SlideInfo(
                    number=index,
                    layout_name=slide.slide_layout.name,
                    image_count=image_count,
                    text_boxes=text_boxes,
                    table_count=table_count,
                    texts=texts,
                    shapes=shapes,
                )
            )

        return slides