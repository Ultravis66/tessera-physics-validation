"""A run whose mesh changes: each saved time has cells of its own."""
import re
from pathlib import Path

import numpy as np


def _list(f, k, dtype='<f8'):
    """The values of an OpenFOAM list (points, internalField), k per entry."""
    b = Path(f).read_bytes()
    at = b.find(b'internalField')
    at = at if at >= 0 else 0
    head = b[:900]
    m = re.search(rb'internalField\s+uniform\s+([^;]+);', b[at:at + 200])
    if m:
        return np.array([float(x) for x in re.findall(rb'[-+\d.eE]+', m[1])])[None]
    m = re.search(rb'\n\s*(\d+)\s*\(' if not at else rb'List<\w+>\s*(\d+)\s*\(', b[at:])
    n, start = int(m[1]), at + m.end()
    if re.search(rb'format\s+binary', head):
        return np.frombuffer(b, dtype, k * n, start).reshape(n, k)
    return np.array(b[start:].replace(b'(', b' ').replace(b')', b' ').split(None, k * n)[:k * n], float).reshape(n, k)


class Mesh:
    """Boxes round the cells, middles and volumes of the mesh of one saved time (the last one written up to then)."""

    def __init__(self, case, t):
        from layer_report import read_faces_flat, read_labels
        case = Path(case)
        own_mesh = [d for d in case.iterdir() if re.fullmatch(r'\d[\d.e-]*', d.name) and float(d.name) <= float(t) + 1e-12 and (d / 'polyMesh' / 'faces').exists()]
        pm = max(own_mesh, key=lambda d: float(d.name)) / 'polyMesh' if own_mesh else case / 'constant' / 'polyMesh'
        p = _list(pm / 'points', 3)
        off, con = (np.asarray(q) for q in read_faces_flat(pm / 'faces'))
        own, nei = np.asarray(read_labels(pm / 'owner')), np.asarray(read_labels(pm / 'neighbour'))
        nei = nei[nei >= 0]
        n = self.n = int(max(own.max(), nei.max())) + 1
        size = np.diff(off)
        mid = np.add.reduceat(p[con], off[:-1]) / size[:, None]
        area = np.zeros((len(size), 3))
        for k in np.unique(size):
            f = np.where(size == k)[0]
            x = p[con[off[f][:, None] + np.arange(k)]] - mid[f][:, None]
            area[f] = 0.5 * np.cross(x, np.roll(x, -1, 1)).sum(1)
        ni = len(nei)
        flux = (mid * area).sum(1) / 3
        self.volume = np.bincount(own, flux, n) - np.bincount(nei, flux[:ni], n)
        lo, hi = np.minimum.reduceat(p[con], off[:-1]), np.maximum.reduceat(p[con], off[:-1])
        cell, face = np.r_[own, nei], np.r_[np.arange(len(own)), np.arange(ni)]
        order = np.argsort(cell, kind='stable')
        start = np.searchsorted(cell[order], np.arange(n))
        self.low, self.high = np.minimum.reduceat(lo[face[order]], start), np.maximum.reduceat(hi[face[order]], start)
        self.centre = 0.5 * (self.low + self.high)

    def picture(self, values, h, box):
        """The values on squares of size h over box = (x0, x1, y0, y1), of the cells at the side z = lowest."""
        x0, x1, y0, y1 = box
        nx, ny = int(round((x1 - x0) / h)), int(round((y1 - y0) / h))
        out = np.full((ny, nx), np.nan)
        z = self.low[:, 2]
        c = np.where(z < z.min() + 0.25 * h)[0]
        a = np.rint((self.low[c, :2] - (x0, y0)) / h).astype(int)
        b = np.maximum(np.rint((self.high[c, :2] - (x0, y0)) / h).astype(int), a + 1)
        for w in np.unique(b - a, axis=0):
            q = np.where((b - a == w).all(1))[0]
            for i in range(w[0]):
                for j in range(w[1]):
                    x, y = a[q, 0] + i, a[q, 1] + j
                    ok = (x >= 0) & (x < nx) & (y >= 0) & (y < ny)
                    out[y[ok], x[ok]] = values[c[q[ok]]]
        return np.linspace(x0 + h / 2, x1 - h / 2, nx), np.linspace(y0 + h / 2, y1 - h / 2, ny), out


def field(case, t, name, n):
    v = _list(Path(case) / str(t) / name, 3 if name == 'U' else 1)
    v = np.repeat(v, n, 0) if len(v) == 1 else v
    return v if name == 'U' else v[:, 0]
