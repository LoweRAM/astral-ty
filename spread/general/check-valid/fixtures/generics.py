from typing import TypeVar

T = TypeVar("T")


def first(items: list[T]) -> T | None:
    if not items:
        return None
    return items[0]


num: int | None = first([1, 2, 3])
word: str | None = first(["a", "b"])
