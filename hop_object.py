from metadata import Metadata


class Hub:
    def __init__(self, name: str,
                 coordone: tuple[int, int],
                 metadata: Metadata
                 ):
        self.name: str = name
        self.coordone: tuple[int, int] = coordone
        self.metadata: Metadata = metadata


class StartHub(Hub):
    def __init__(self, name: str,
                 coordone: tuple[int, int],
                 metadata: Metadata
                 ):
        super().__init__(name, coordone, metadata)
        self.name: str = name
        self.coordone: tuple[int, int] = coordone
        self.metadata: Metadata = metadata


class EndHub(Hub):
    def __init__(self, name: str,
                 coordone: tuple[int, int],
                 metadata: Metadata
                 ):
        super().__init__(name, coordone, metadata)
        self.name: str = name
        self.coordone: tuple[int, int] = coordone
        self.metadata: Metadata = metadata


