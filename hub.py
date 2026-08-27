from metadata import Metadatahub


class Hub:
    """Container for hub information parsed from an input file.

    Instances hold the hub name, coordinates and an associated
    `Metadatahub` object describing zone type, color and capacity.
    """

    def __init__(self) -> None:
        """Initialize an empty hub container."""
        self.name: str
        self.coordone: tuple[int, int]
        self.metadata: Metadatahub

    def set_name_hub(self, name: str) -> None:
        """Store the hub name."""
        self.name = name

    def set_coordone(self, coordone: tuple[int, int]) -> None:
        """Store the hub coordinates."""
        self.coordone = coordone

    def set_metadata(self, metadata_hub: Metadatahub) -> None:
        """Store parsed metadata for the hub."""
        self.metadata = metadata_hub


class StartHub(Hub):
    """Marker subclass representing the starting hub."""


class EndHub(Hub):
    """Marker subclass representing the destination hub."""
