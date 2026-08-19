from typing import override
from metadata import Metadatahub


class Hub:
    """Container for hub information parsed from an input file.

    Instances hold the hub name, coordinates and an associated
    `Metadatahub` object describing zone type, color and capacity.
    """

    def __init__(self):
        self.name: str
        self.coordone: tuple[int, int]
        self.metadata: Metadatahub

    @override
    def __str__(self) -> str:
        return f"{self.name}, {self.metadata}"

    def set_name_hub(self, name: str) -> None:
        self.name = name

    def set_coordone(self, coordone: tuple[int, int]) -> None:
        self.coordone = coordone

    def set_metadata(self, metadata_hub: Metadatahub) -> None:
        self.metadata = metadata_hub


class StartHub(Hub):
    """Marker subclass representing the starting hub."""


class EndHub(Hub):
    """Marker subclass representing the destination hub."""
