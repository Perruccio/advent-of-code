from __future__ import annotations
from aoc.all import *


class Button(ABC):
    # register all subclasses to be able to parse labels
    registry: ClassVar[list[type[Button]]] = []

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Button.registry.append(cls)

    @staticmethod
    def parse(label: str) -> Button:
        for sub in Button.registry:
            if (button := sub.from_label(label)) is not None:
                return button
        raise ValueError(f"unknown button: {label!r}")

    @classmethod
    @abstractmethod
    def from_label(cls, label: str) -> Self | None:
        """Return an instance if `label` belongs to this button type, else None."""

    @abstractmethod
    def press(self, screen: int) -> int: ...


@dataclass(frozen=True)
class Append(Button):
    value: int

    @classmethod
    def from_label(cls, label: str) -> Self | None:
        return cls(int(label)) if label.isdigit() else None

    def press(self, screen):
        return 10 * screen + self.value


@dataclass(frozen=True)
class Mul(Button):
    value: int

    @classmethod
    def from_label(cls, label: str) -> Self | None:
        return cls(int(label[1])) if label[0] == "*" else None

    def press(self, screen):
        return screen * self.value


@dataclass(frozen=True)
class Div(Button):
    value: int

    @classmethod
    def from_label(cls, label: str) -> Self | None:
        return cls(int(label[1])) if label[0] == "/" else None

    def press(self, screen):
        return screen // self.value


@dataclass(frozen=True)
class Replace(Button):
    before: str
    after: str

    @classmethod
    def from_label(cls, label: str) -> Self | None:
        return cls(label[0], label[-1]) if label[1:3] == "->" else None

    def press(self, screen):
        return int(str(screen).replace(self.before, self.after))


@dataclass(frozen=True)
class Oct(Button):
    @classmethod
    def from_label(cls, label):
        return cls() if label == "oct" else None

    def press(self, screen):
        new_screen = 0
        mult = 1
        while screen:
            screen, digit = divmod(screen, 8)
            new_screen += digit * mult
            mult *= 10
        return new_screen


@dataclass(frozen=True)
class Bksp(Button):
    @classmethod
    def from_label(cls, label):
        return cls() if label == "bksp" else None

    def press(self, screen):
        return screen // 10


@dataclass(frozen=True)
class Microwave:
    buttons: tuple[Button]
    max_digits: int | None = None

    @classmethod
    def from_labels(cls, labels, max_digits: int | None = None) -> Microwave:
        return cls([Button.parse(label) for label in labels], max_digits)

    def press(self, button: Button, screen: int) -> int:
        new_screen = button.press(screen)
        if self.max_digits is not None and new_screen >= 10**self.max_digits:
            return screen
        return new_screen

    def successors(self, screen: int) -> set[int]:
        return {self.press(button, screen) for button in self.buttons}

    def reachable(self, max_presses: int | None = None) -> set[int]:
        seen = {0}
        frontier = {0}
        presses = 0
        while frontier and (max_presses is None or presses < max_presses):
            frontier = aoc.math.union(map(self.successors, frontier)) - seen
            seen |= frontier
            presses += 1
        return seen


def get_input(file):
    raw = aoc.read_input(2026, 5, file)
    return raw[1:-1].split("] [")


@aoc.pretty_solution(1)
def part1(data):
    return sum(Microwave.from_labels(data).reachable(3))


@aoc.pretty_solution(2)
def part2(data):
    return sum(Microwave.from_labels(data, max_digits=4).reachable())


def main():
    data = get_input("input.txt")
    part1(data)
    part2(data)


def test():
    data = get_input("input.txt")
    assert part1(data) == 27045
    assert part2(data) == 40365486
    print("Test OK")


if __name__ == "__main__":
    test()
