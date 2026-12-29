"""Growth rate of Taylor vortices between two cylinders, the inner one turning: exact linear theory for ring-shaped
disturbances, solved with Chebyshev points. Lengths in gaps d, times in d2/nu, Re = U_inner d / nu."""
import numpy as np
from numpy.linalg import eigvals, solve


def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N)
    c = np.r_[2, np.ones(N - 1), 2] * (-1) ** np.arange(N + 1)
    X = np.tile(x, (N + 1, 1)).T
    D = np.outer(c, 1 / c) / (X - X.T + np.eye(N + 1))
    return D - np.diag(D.sum(1)), x


def growth(Re, k=np.pi, eta=0.5, N=40):
    """k: wave number along the axis (pi: a pair of vortices is two gaps high), eta: inner over outer radius."""
    D, x = cheb(N)
    D = 2 * D
    ri, n, I = eta / (1 - eta), N + 1, np.eye(N + 1)
    ro, r, Z = ri + 1, ri + (x + 1) / 2, np.zeros((n, n))
    L = D @ (D + np.diag(1 / r)) - k * k * I
    A, B = -ri / (ro ** 2 - ri ** 2) * Re, ri * ro ** 2 / (ro ** 2 - ri ** 2) * Re              # the flow without vortices: A r + B / r
    M = np.block([[L @ L, -2 * k * k * np.diag(A + B / r ** 2)], [-2 * A * I, L]])
    Q = np.block([[L, Z], [Z, I]])
    for row, vec in ((0, np.r_[I[0], Z[0]]), (1, np.r_[D[0], Z[0]]), (n - 2, np.r_[D[-1], Z[0]]), (n - 1, np.r_[I[-1], Z[0]]), (n, np.r_[Z[0], I[0]]), (2 * n - 1, np.r_[Z[0], I[-1]])):
        M[row], Q[row] = vec, 0
    w = eigvals(solve(M, Q))
    w = 1 / w[np.abs(w) > 1e-8]
    return w[np.abs(w) < 1e4].real.max()


if __name__ == '__main__':
    from scipy.optimize import brentq, minimize_scalar
    for Re in (60, 80):
        print('Re', Re, 'growth rate %.4f nu/d2' % growth(Re), ' (60 points: %.4f)' % growth(Re, N=60))
    print('critical Re, pair of 2 gaps: %.3f' % brentq(growth, 60, 80))
    m = minimize_scalar(lambda k: brentq(lambda R: growth(R, k), 50, 100), bounds=(2.5, 4), method='bounded')
    print('critical Re, best wave number: %.3f at %.3f' % (m.fun, m.x))
