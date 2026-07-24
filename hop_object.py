from metadata import Metadata

class Singliton(type):

    _instances = {}

    def __new__(cls, args*, **kwargs):
        if cls not in cls._instances:
            instance = super().__new__(args*, **kwargs)
            cls._instances[cls] = instance
        else:
            pass
        return instance

class StartHub:
    def __init__(self, name: str,
                 coordone: tuple[int, int],
                 metadata: Metadata
                 ):
        self.name: str = name
        self.coordone: tuple[int, int] = coordone
        self.metadata: Metadata = metadata


class EndHub:
    def __init__(self, name: str,
                 coordone: tuple[int, int],
                 metadata: Metadata
                 ):
        self.name: str = name
        self.coordone: tuple[int, int] = coordone
        self.metadata: Metadata = metadata


class Hub:
    def __init__(self, name: str,
                 coordone: tuple[int, int],
                 metadata: Metadata
                 ):
        self.name: str = name
        self.coordone: tuple[int, int] = coordone
        self.metadata: Metadata = metadata
