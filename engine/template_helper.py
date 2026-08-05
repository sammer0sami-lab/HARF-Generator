from pptx.slide import Slide


class TemplateHelper:

    @staticmethod
    def find_shape(slide: Slide, name: str):

        for shape in slide.shapes:

            if shape.name.lower() == name.lower():
                return shape

        raise ValueError(f"Shape '{name}' not found.")