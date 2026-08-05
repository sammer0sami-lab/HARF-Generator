from pathlib import Path
from pptx import Presentation


class PowerPointReader:
    """
    Responsible only for opening a PowerPoint presentation.
    """

    def __init__(self, path: str):
        self.path = Path(path)

    def load(self) -> Presentation:
        """
        Opens the presentation and returns a Presentation object.
        """

        if not self.path.exists():
            raise FileNotFoundError(
                f"Presentation not found:\n{self.path}"
            )

        if self.path.suffix.lower() != ".pptx":
            raise ValueError(
                "Only .pptx files are currently supported."
            )

        return Presentation(str(self.path))