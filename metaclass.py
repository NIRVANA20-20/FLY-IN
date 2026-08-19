from typing import TypeVar, Generic, cast, override
from errors import DuplicateError

T = TypeVar("T")


class Singleton(type, Generic[T]):

    """Metaclass that ensures a single instance of a class.

    Classes using this metaclass will only allow one instance to be created.
    Attempting to construct a second instance raises `DuplicateError`.
    """

    _instance: T | None = None

    @override
    def __call__(cls, *args: object) -> T:
        """Create or return the singleton instance.

        If an instance does not yet exist, one is created and returned.
        If an instance already exists a `DuplicateError` is raised. The
        second argument in `args` is used for reporting the line number
        in the error message.
        """

        if cls._instance is None:
            cls._instance = super().__call__(*args)
        else:
            raise DuplicateError(f"Duplicate hub found on line {args[1]}")
        return cast(T, cls._instance)
