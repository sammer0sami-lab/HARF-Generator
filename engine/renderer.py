from engine.template_helper import TemplateHelper


class BillboardRenderer:

    def render(self, slide, billboard):

        # -----------------
        # LOCATION HEADER
        # -----------------
        shape = TemplateHelper.find_shape(slide, "location_header")
        shape.text_frame.paragraphs[0].runs[0].text = billboard.location_en

        # -----------------
        # GPS
        # -----------------
        shape = TemplateHelper.find_shape(slide, "gps_box")
        shape.text_frame.paragraphs[1].runs[0].text = billboard.gps

        # -----------------
        # SIZE
        # -----------------
        shape = TemplateHelper.find_shape(slide, "size_box")
        shape.text_frame.paragraphs[1].runs[0].text = (
            f"{billboard.width:.0f} × {billboard.height:.0f} m"
        )

        # -----------------
        # AREA
        # -----------------
        shape = TemplateHelper.find_shape(slide, "area_box")
        shape.text_frame.paragraphs[1].runs[0].text = (
            f"{billboard.area:.0f} m²"
        )

        # -----------------
        # SIDEBAR
        # -----------------
        shape = TemplateHelper.find_shape(slide, "info_sidebar")
        shape.text_frame.paragraphs[3].runs[0].text = billboard.location_ar