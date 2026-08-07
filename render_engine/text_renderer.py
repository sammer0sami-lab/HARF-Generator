from pptx.enum.text import PP_ALIGN


class TextRenderer:
    """
    Renders text boxes while preserving formatting.

    Initial implementation:
    - copies text
    - copies alignment
    """

    def render(
        self,
        source_shape,
        target_slide,
        text=None,
    ):
        if not source_shape.has_text_frame:
            return None

        textbox = target_slide.shapes.add_textbox(
            source_shape.left,
            source_shape.top,
            source_shape.width,
            source_shape.height,
        )

        src_tf = source_shape.text_frame
        dst_tf = textbox.text_frame

        dst_tf.clear()

        for src_paragraph in src_tf.paragraphs:

            p = dst_tf.add_paragraph()

            if src_paragraph == src_tf.paragraphs[0]:
                p = dst_tf.paragraphs[0]

            p.alignment = src_paragraph.alignment

            run_text = text if text is not None else "".join(
                run.text for run in src_paragraph.runs
            )

            run = p.add_run()
            run.text = run_text

            if src_paragraph.runs:

                src_run = src_paragraph.runs[0]

                run.font.name = src_run.font.name
                run.font.size = src_run.font.size
                run.font.bold = src_run.font.bold
                run.font.italic = src_run.font.italic

                if src_run.font.color.type is not None:
                    try:
                        run.font.color.rgb = src_run.font.color.rgb
                    except Exception:
                        pass

        return textbox