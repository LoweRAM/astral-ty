from dataclasses import dataclass


@dataclass
class Point:
    x: float
    y: float

    def distance_sq(self) -> float:
        return self.x * self.x + self.y * self.y


p = Point(3.0, 4.0)
dist: float = p.distance_sq()
