from collections.abc import Generator
from line import Line


class ReadFile:
    """Simple file reader that yields non-empty, non-comment lines.

    The reader strips whitespace and skips empty lines and lines that start
    with `#`. Each yielded item is a `Line` object including the raw text
    and its 1-based line number in the file."""

    def __init__(self, file_name: str) -> None:
        """Initialize the file reader.

        Args:
            file_name: Path to the input file.
        """
        self.file_name: str = file_name
        self.line_number: int = 0

    def read_file(self) -> Generator[Line | None]:
        """Yield successive meaningful `Line` objects from the file.

        Yields `Line` instances for every non-empty, non-comment line in the
        file. At the end of the file a single `None` value is yielded.
        Raises `ValueError` for common file access errors.
        """
        try:
            with open(self.file_name, "r") as file:
                for line in file:
                    line = line.strip()
                    self.line_number += 1
                    if not line or line.startswith("#"):
                        continue
                    yield (Line(line, self.line_number))
                yield None
        except FileNotFoundError:
            raise ValueError(
                f"Input file '{self.file_name}' was not found."
            ) from None  # Input file
        except PermissionError:
            raise ValueError(
                "Permission denied when trying to read input file"
                + f"'{self.file_name}'."
            ) from None
