from graph import Edge, Node


class Path:

    def __init__(self) -> None:
        self.path: list[tuple[Node, Edge | None]] = []

    def add_to_path(self, content: tuple[Node, Edge | None]) -> None:
        self.path.append(content)

    def reverse_path(self) -> None:
        self.path = self.path[::-1]

    def __len__(self) -> int:
        return len(self.path)

    def print_path(self) -> None:
        for pat in self.path:
            print(f"{pat[0]}")
