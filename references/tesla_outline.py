"""Outline of Tesla's valve as rows for the pre-processor's "outline" step.

Read off by eye, to about half a pixel, from Fig. 1a of Nguyen, Abouezzi, Ristroph 2021 (Nature Communications 12, 2884),
which is the drawing of Tesla's patent US 1,329,559. Unit there: an eighth of a pixel of the published picture; the picture
leans by 0.2 degrees, which is taken out. The eleven loops repeat every 775 units, so they are drawn from one template per side.
The scale follows from the length of the channel, 300 mm. Easy direction (forward): from left to right."""
import numpy as np

P, X0, X1 = 775.0, 345.0, 4965.0                          # period, first and last x
S = 0.3 / (X1 - X0)                                       # metres per unit
LOW = [(1300 + P * k, 233.5) for k in range(5)]           # sharp tips between the loops, lower and upper wall
UP = [(915 + P * k, 212.0) for k in range(5)]
LOW_ROUND = [(-35, 24), (-60, 62), (-63, 92), (-45, 127), (-15, 147), (20, 150), (65, 141)]      # from a tip round the loop, then straight on
UP_ROUND = [(-35, -17), (-57, -52), (-60, -87), (-45, -122), (-15, -144), (15, -149), (45, -144)]
LOW_ISLAND = [(170, 24), (10, 58), (-10, 67), (-20, 82), (-10, 98), (12, 103), (297, 48)]
UP_ISLAND = [(10, -100), (-8, -94), (-15, -77), (-8, -62), (15, -52), (195, -14), (315, -36)]


def add(tip, pts):
    return [(tip[0] + x, tip[1] + y) for x, y in pts]


def moved(q, d):
    """A closed polygon with every side moved by d to its left (metres); corners at most 2 d away from where they were, ends of the channel stay at their x."""
    q = np.array(q)
    e = np.roll(q, -1, 0) - q
    n = np.stack([-e[:, 1], e[:, 0]], 1) / np.linalg.norm(e, axis=1)[:, None]
    m = np.roll(n, 1, 0) + n
    m = 2 * m / (m * m).sum(1)[:, None]                                       # to the corner of the two moved sides
    m *= np.minimum(1, 2 / np.linalg.norm(m, axis=1))[:, None]
    for i in range(len(q)):
        if min(abs(q[i, 0]), abs(q[i, 0] - 0.3)) < 1e-9:                      # at the inlet or outlet: only up or down, along the end
            side = n[i] if abs(n[i][0]) < 0.9 else n[i - 1]
            m[i] = [0, 1 / side[1]]
    return [tuple(x) for x in q + d * m]


def turning(q):
    q = np.array(q)
    return np.sign(np.dot(q[:, 0], np.roll(q[:, 1], -1)) - np.dot(q[:, 1], np.roll(q[:, 0], -1)))


def polygons(shift=0.0):
    """Lower wall, outlet end, upper wall, islands (metres). shift: every wall moved into the channel by that much."""
    low, end, up, isl = drawn()
    if shift:
        ring = low + end + up[::-1]
        ring = moved(ring, shift * turning(ring))
        a, b = len(low), len(low) + len(end)
        low, end, up = ring[:a], ring[a:b], ring[b:][::-1]
        isl = [moved(i, -shift * turning(i)) for i in isl]
    return low, end, up, isl


def drawn():
    lower = [(345, 272), (390, 277), (435, 294), (460, 317), (480, 349), (505, 371), (535, 381), (565, 376)]
    for t in LOW:
        lower += [t] + add(t, LOW_ROUND)
    upper = [(345, 148)]
    for t in UP:
        upper += [t] + add(t, UP_ROUND)
    upper += [(4610, 176), (4680, 183), (4760, 173)]
    islands = [add(t, LOW_ISLAND) for t in [(1300 - P, 233.5)] + LOW] + [add(t, UP_ISLAND) for t in UP]
    f = lambda q: [((x - X0) * S, (210.0 - y) * S) for x, y in q]          # noqa: E731
    return f(lower), f([(X1, 276), (X1, 150)]), f(upper), [f(q) for q in islands]


def rows(shift=0.0):
    low, end, up, isl = polygons(shift)
    out = [dict(kind='start', x=low[0][0], y=low[0][1], patch='walls')]
    line = lambda q, patch: dict(kind='line', x=q[0], y=q[1], patch=patch)  # noqa: E731
    out += [line(q, 'walls') for q in low[1:]] + [line(end[0], 'walls'), line(end[1], 'right')]
    out += [line(q, 'walls') for q in up[::-1]] + [line(low[0], 'left')]
    for i in isl:
        out += [dict(kind='start', x=i[0][0], y=i[0][1], patch='islands')] + [line(q, 'islands') for q in i[1:] + i[:1]]
    return out


def numbers(depth=0.019, shift=0.0):
    low, end, up, isl = polygons(shift)
    outer = np.array(low + end + up[::-1])
    area = lambda q: 0.5 * abs(np.dot(q[:, 0], np.roll(q[:, 1], -1)) - np.dot(q[:, 1], np.roll(q[:, 0], -1)))         # noqa: E731
    length = lambda q: np.linalg.norm(q - np.roll(q, -1, 0), axis=1).sum()                                       # noqa: E731
    I = [np.array(i) for i in isl]
    A = area(outer) - sum(map(area, I))
    wall = length(outer) - (abs(up[0][1] - low[0][1]) + abs(end[0][1] - end[1][1])) + sum(map(length, I))
    return dict(area=A, width=A / 0.3, D=4 * A * depth / (wall * depth + 2 * A), inlet=abs(up[0][1] - low[0][1]), outlet=abs(end[0][1] - end[1][1]))


if __name__ == '__main__':
    print({k: round(v, 6) for k, v in numbers().items()})
