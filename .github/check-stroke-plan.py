"""Run the same bounded-stroke examples in both checkouts."""

import json
from dataclasses import astuple

from stroke_plan import Bed, plan_strokes


bed = Bed(100, 200)
moves = plan_strokes([[(0, 0), (100, 200)]], bed)
points = [astuple(move) for move in moves]
assert points == [(0, 0, False), (0, 0, True), (100, 200, True), (100, 200, False)]
try:
    plan_strokes([[(0, 0), (101, 200)]], bed)
except ValueError as error:
    rejection = str(error)
else:
    raise SystemExit("Accepted an out-of-bounds endpoint")
print(json.dumps({"waypoints": points, "out_of_bounds": rejection}, sort_keys=True))
