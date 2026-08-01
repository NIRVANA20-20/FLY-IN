from metadata import Metadatahub
import metadata


class Hub:
    def __init__(self):
        self.name: str
        self.coordone: tuple[int, int]
        self.metadata: Metadatahub | None = None

    def set_name_hub(self, name: str) -> None:
        self.name = name

    def set_coordone(self, coordone: tuple[int, int]) -> None:
        self.coordone = coordone

    def set_metadata(self, metadata_hub: Metadatahub) -> None:
        self.metadata = metadata_hub


class StartHub(Hub):
    pass


class EndHub(Hub):
    pass

