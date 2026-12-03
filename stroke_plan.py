"""Validate plotter jobs as bounded pen strokes without driving hardware."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Bed:
    width: int
    height: int

    def __post_init__(self):
        if type(self.width) is not int or type(self.height) is not int or min(self.width, self.height) <= 0:
            raise ValueError("bed dimensions must be positive integers in micrometers")


@dataclass(frozen=True)
class Move:
    x: int
    y: int
    pen_down: bool


def plan_strokes(strokes, bed: Bed) -> tuple[Move, ...]:
    """Convert logical strokes into validated, pen-state-tagged waypoints."""
    moves = []
    for number, stroke in enumerate(strokes, 1):
        points = tuple(stroke)
        if len(points) < 2:
            raise ValueError(f"stroke {number} needs at least two points")
        for x, y in points:
            if type(x) is not int or type(y) is not int or not 0 <= x <= bed.width or not 0 <= y <= bed.height:
                raise ValueError(f"stroke {number} has an invalid or out-of-bounds point")
        start_x, start_y = points[0]
        moves.append(Move(start_x, start_y, False))
        moves.append(Move(start_x, start_y, True))
        moves.extend(Move(x, y, True) for x, y in points[1:])
        end_x, end_y = points[-1]
        moves.append(Move(end_x, end_y, False))
    return tuple(moves)
