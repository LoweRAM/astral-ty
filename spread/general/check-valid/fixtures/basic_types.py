def add(a: int, b: int) -> int:
    return a + b


def greet(name: str | None = None) -> str:
    if name is None:
        return "Hello, world!"
    return f"Hello, {name}!"


total: int = add(1, 2)
message: str = greet("ty")
