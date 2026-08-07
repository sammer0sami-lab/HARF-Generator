from models.billboard import Billboard

from .text_filler import TextFiller


class TemplateFiller:
    """
    Fills HARF template fields with billboard data.
    """

    def __init__(self):

        self.text = TextFiller()


    def fill(
        self,
        template,
        billboard: Billboard
    ):

        mapping = {

            "LOCATION_HEADER":
                billboard.location_en,

            "LOCATION_EN":
                billboard.location_en,

            "LOCATION_AR":
                billboard.location_ar,

            "SIZE":
                f"{billboard.width:g} × {billboard.height:g} m",

            "AREA":
                f"{billboard.area:g} m²",

            "GPS":
                billboard.gps,

            "TYPE":
                "Static / Single Face",

            "TITLE":
                billboard.code,

        }


        processed = set()


        for field in template.placeholders.values():


            if field.name not in mapping:
                continue


            key = (
                id(field.shape),
                field.value,
                field.name
            )


            if key in processed:
                continue


            processed.add(key)


            self.text.replace(
                field,
                mapping[field.name]
            )


        return template
