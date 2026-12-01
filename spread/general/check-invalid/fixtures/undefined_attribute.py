class Box:
    def __init__(self, value: int) -> None:
        self.value = value


box = Box(42)
missing = box.nonexistent_attribute
