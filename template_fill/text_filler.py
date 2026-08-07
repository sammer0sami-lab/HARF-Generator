class TextFiller:
    """
    Safely replaces text inside one specific paragraph.
    """

    def replace(
        self,
        field,
        new_value
    ):

        shape = field.shape


        if not hasattr(shape, "text_frame"):
            return


        paragraphs = shape.text_frame.paragraphs


        index = field.paragraph_index


        if index >= len(paragraphs):
            return


        paragraph = paragraphs[index]


        old_value = field.value


        # Replace only inside this paragraph runs

        for run in paragraph.runs:

            if old_value in run.text:

                run.text = run.text.replace(
                    old_value,
                    str(new_value)
                )

                return


        # If the paragraph has no runs match,
        # replace the first run only

        if paragraph.runs:

            paragraph.runs[0].text = str(new_value)
