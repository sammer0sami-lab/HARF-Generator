from models.billboard import Billboard


class BillboardExtractor:

    def extract(self, slide_info):
        """
        Converts one inspected slide into a Billboard object.
        """

        billboard = Billboard(
            slide_number=slide_info.number
        )

        return billboard