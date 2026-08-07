from models.template_field import TemplateField


class FieldDetector:
    """
    Detects semantic fields from HARF template shapes.
    Keeps paragraph indexes for safe replacement.
    """

    def detect(self, template):

        fields = []


        for shape in template.slide.shapes:

            if not hasattr(shape, "text_frame"):
                continue


            if shape.text_frame is None:
                continue


            paragraphs = []


            for index, paragraph in enumerate(
                shape.text_frame.paragraphs
            ):

                text = paragraph.text.strip()

                paragraphs.append(text)



            # Remove empty paragraphs for analysis
            clean = [
                p for p in paragraphs
                if p
            ]


            if not clean:
                continue



            # -----------------------------
            # LOCATION HEADER
            # -----------------------------

            if clean[0].upper() == "LOCATION HEADER":

                fields.append(
                    TemplateField(
                        name="LOCATION_EN",
                        value=clean[0],
                        shape=shape,
                        paragraph_index=0,
                    )
                )

                continue



            # -----------------------------
            # SIZE
            # -----------------------------

            if clean[0].upper() == "SIZE":

                fields.append(
                    TemplateField(
                        name="SIZE",
                        value=clean[1] if len(clean) > 1 else "",
                        shape=shape,
                        paragraph_index=1,
                    )
                )

                continue



            # -----------------------------
            # AREA
            # -----------------------------

            if clean[0].upper() == "AREA":

                fields.append(
                    TemplateField(
                        name="AREA",
                        value=clean[1] if len(clean) > 1 else "",
                        shape=shape,
                        paragraph_index=1,
                    )
                )

                continue



            # -----------------------------
            # GPS
            # -----------------------------

            if clean[0].upper() == "GPS":

                fields.append(
                    TemplateField(
                        name="GPS",
                        value=clean[1] if len(clean) > 1 else "",
                        shape=shape,
                        paragraph_index=1,
                    )
                )

                continue



            # -----------------------------
            # INFORMATION BOX
            # -----------------------------

            if "OUTDOOR BILLBOARD" in clean:

                fields.append(
                    TemplateField(
                        name="TITLE",
                        value="OUTDOOR BILLBOARD",
                        shape=shape,
                        paragraph_index=0,
                    )
                )


                for index, text in enumerate(paragraphs):

                    if text.upper() == "LOCATION":

                        if index + 1 < len(paragraphs):

                            fields.append(
                                TemplateField(
                                    name="LOCATION_AR",
                                    value=paragraphs[index + 1],
                                    shape=shape,
                                    paragraph_index=index + 1,
                                )
                            )


                    if text.upper() == "TYPE":

                        if index + 1 < len(paragraphs):

                            fields.append(
                                TemplateField(
                                    name="TYPE",
                                    value=paragraphs[index + 1],
                                    shape=shape,
                                    paragraph_index=index + 1,
                                )
                            )


        return fields
