import parcer
from abc import ABC, abstractmethod


class Zone(ABC):

    def __init__(self):
        self.parcer = parcer()

    @abstractmethod
    def set_dimensional(self):
        pass

    @abstractmethod
    def set_name(self):
        pass

    @abstractmethod
    def set_metadata(self):
        pass


class StartHub(Zone):

    pass


class EndHub(Zone):
    pass


class Hub(Zone):
    pass
