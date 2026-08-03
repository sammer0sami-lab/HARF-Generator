from pptx.enum.shapes import MSO_SHAPE_TYPE
from models.slide import SlideInfo


class PresentationInspector:
    def inspect(self, presentation):
        slides = []

        for index, slide in enumerate(presentation.slides, start=1):

            image_count = 0
            text_boxes = 0
            table_count = 0
            texts = []

            for shape in slide.shapes:

                # Images
                if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                    image_count += 1

                # Tables
                if shape.has_table:
                    table_count += 1

                # Text
                if hasattr(shape, "text"):
                    text = shape.text.strip()

                    if text:
                        text_boxes += 1
                        texts.append(text)

            layout = slide.slide_layout.name

            slides.append(
                SlideInfo(
                    number=index,
                    layout_name=layout,
                    image_count=image_count,
                    text_boxes=text_boxes,
                    table_count=table_count,
                    texts=texts,
                )
            )

        return slides