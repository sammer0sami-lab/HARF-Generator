from layout.templates import LayoutTemplate


class TemplateMatcher:
    """
    Chooses the best template for a detected layout.
    """

    def __init__(self):

        self.templates = [

            LayoutTemplate(
                name="Billboard_Classic",
                required_regions=[
                    "title",
                    "photo",
                ],
                priority=100,
            ),

            LayoutTemplate(
                name="Photo_Only",
                required_regions=[
                    "photo",
                ],
                priority=10,
            ),

        ]

    def match(self, layout):

        detected = {r.name for r in layout.regions}

        best = None
        best_score = -1

        for template in self.templates:

            score = 0

            valid = True

            for region in template.required_regions:

                if region not in detected:
                    valid = False
                    break

                score += 10

            if not valid:
                continue

            score += template.priority

            if score > best_score:

                best = template
                best_score = score

        return best