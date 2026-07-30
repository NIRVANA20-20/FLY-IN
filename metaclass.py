from typing import override, TypeVar, Generic, cast

T = TypeVar("T")


class Singleton(type, Generic[T]):

    _instance: T | None = None

    @override
    def __call__(cls, *args: object) -> T:
        if cls._instance is None:
            cls._instance = super().__call__(*args)
        else:
            raise ValueError(f"this hub is duplicated in line {args[1]}")
        return cast(T, cls._instance)
