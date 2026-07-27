from typing import override, TypeVar, Generic
T = TypeVar("T")


class Singleton(type, Generic[T]):

    _instance: T | None = None

    @override
    def __call__(cls, line: str, line_number: int) -> T | None:
        if cls._instance is None:
            cls._instance = super().__call__(line, line_number)
        else:
            raise ValueError(f"this hub is duplicated in line {line_number}")
        return cls._instance

