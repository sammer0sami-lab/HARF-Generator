from models.billboard import Billboard
from parsers.code_parser import extract_code
from parsers.gps_parser import extract_gps
from parsers.location_parser import extract_locations
from parsers.size_parser import extract_size
from parsers.status_parser import extract_status


class BillboardExtractor:

    def extract(self, slide_info):

        # Extract size
        width, height = extract_size(slide_info.texts)

        # Calculate area
        area = None
        if width is not None and height is not None:
            area = width * height

        # Extract locations
        locations = extract_locations(slide_info.texts)

        # Build Billboard object
        billboard = Billboard(
            slide_number=slide_info.number,

            code=extract_code(slide_info.texts),

            location_en=locations["location_en"],
            street_en=locations["street_en"],
            location_ar=locations["location_ar"],
            street_ar=locations["street_ar"],

            gps=extract_gps(slide_info.texts),
            status=extract_status(slide_info.texts),

            width=width,
            height=height,
            area=area,
        )

        return billboard