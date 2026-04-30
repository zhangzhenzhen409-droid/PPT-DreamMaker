from abc import ABC, abstractmethod

from pptx import Presentation

from ..core.models import PresentationData, SlideData


class ThemeBase(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        ...

    @property
    @abstractmethod
    def display_name(self) -> str:
        ...

    @property
    @abstractmethod
    def description(self) -> str:
        ...

    @abstractmethod
    def configure_slide(self, prs: Presentation) -> None:
        ...

    @abstractmethod
    def render_slide(self, prs: Presentation, slide_data: SlideData, total_slides: int) -> None:
        ...

    def generate(self, data: PresentationData, output_path: str) -> None:
        prs = Presentation()
        self.configure_slide(prs)
        for slide_data in data.slides:
            self.render_slide(prs, slide_data, len(data.slides))
        prs.save(output_path)
