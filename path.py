from typing_extensions import override
from graph import Node, Edge


class Path:
    """Sequence of `(Node, Edge)` pairs representing a route.

    The `Path` stores nodes with their incoming edge (or `None` for the
    terminal node) and provides helpers to build and compare paths.
    """

    def __init__(self) -> None:
        """Initialize an empty path."""
        self.path: list[tuple[Node, Edge | None]] = []

    def add_to_path(self, content: tuple[Node, Edge | None]) -> None:
        """Append a node/edge pair to the path."""
        self.path.append(content)

    def reverse_path(self) -> None:
        """Reverse the internal order of the path pairs in-place."""
        self.path.reverse()

    @override
    def __eq__(self, ot: object) -> bool:
        """Equality compares the sequence of node/edge pairs."""
        if isinstance(ot, Path):
            return self.path == ot.path
        return False

    def __len__(self) -> int:
        """Return the number of (node, edge) entries in the path."""
        return len(self.path)

    def print_path(self) -> None:
        """Print the node sequence of the path to stdout."""
        for pat in self.path:
            print(f"{pat[0]}", end=" ")
        print()
