from typing import override


class Singleton(type):

    _instance: object = None

    @override
    def __call__(cls, line: str, line_number: int) -> object:
        if cls._instance is None:
            cls._instance = super().__call__(line, line_number)
        else:
            raise ValueError(f"thes hub is duplicated in line {line_number}")
        return cls._instance




