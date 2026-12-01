from typing import Protocol


class Greeter(Protocol):
    def greet(self, name: str) -> str: ...


class FormalGreeter:
    def greet(self, name: str) -> str:
        return f"Good day, {name}."


def run_greeter(greeter: Greeter) -> str:
    return greeter.greet("world")


output: str = run_greeter(FormalGreeter())
