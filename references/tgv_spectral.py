"""Taylor-Green vortex, reference by a pseudo-spectral method that uses the flow's symmetries (sine/cosine series on
[0, pi]^3, N points a side = a periodic box of (2N)^3), 2/3 de-aliasing, RK4 with the viscous factor integrated exactly.
Usage: tgv_spectral.py N Re tend dt out.csv [threads]"""
import sys, time, numpy as np
from scipy.fft import dct, dst
N, Re, tend, dt = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); out = sys.argv[5]
W = int(sys.argv[6]) if len(sys.argv) > 6 else 4
F = np.float32 if N > 64 else np.float64
k = np.arange(N, dtype=F); kc = 2 * (2 * N) // 6                      # 2/3 of the largest mode N
def sh(ax): s = [1, 1, 1]; s[ax] = N; return s
KX, KY, KZ = k.reshape(sh(0)), k.reshape(sh(1)), k.reshape(sh(2))
K2 = KX**2 + KY**2 + KZ**2; IK2 = np.where(K2 > 0, 1 / np.maximum(K2, 1), 0).astype(F)
mask = ((KX < kc) & (KY < kc) & (KZ < kc)).astype(F)
def sl(ax, s): r = [slice(None)] * 3; r[ax] = s; return tuple(r)
def fwd(f, par):
    for ax, p in enumerate(par):
        if p == 'c':
            f = dct(f, 2, axis=ax, workers=W) / F(N); f[sl(ax, 0)] *= F(.5)
        else:
            g = dst(f, 2, axis=ax, workers=W) / F(N); f = np.zeros_like(g); f[sl(ax, slice(1, None))] = g[sl(ax, slice(0, -1))]
    return f * mask
def inv(a, par):
    for ax, p in enumerate(par):
        if p == 'c':
            b = a * F(.5); b[sl(ax, 0)] *= 2; a = dct(b, 3, axis=ax, workers=W)
        else:
            b = np.zeros_like(a); b[sl(ax, slice(0, -1))] = a[sl(ax, slice(1, None))] * F(.5); a = dst(b, 3, axis=ax, workers=W)
    return a
PU = ('scc', 'csc', 'ccs'); PW = ('css', 'scs', 'ssc')
def rhs(u):
    U = [inv(a, p) for a, p in zip(u, PU)]
    w = (KZ * u[1] - KY * u[2], KX * u[2] - KZ * u[0], KY * u[0] - KX * u[1])
    O = [inv(a, p) for a, p in zip(w, PW)]
    n = [fwd(U[1] * O[2] - U[2] * O[1], PU[0]), fwd(U[2] * O[0] - U[0] * O[2], PU[1]), fwd(U[0] * O[1] - U[1] * O[0], PU[2])]
    d = (KX * n[0] + KY * n[1] + KZ * n[2]) * IK2
    return [n[0] - KX * d, n[1] - KY * d, n[2] - KZ * d]
WT = {'c': np.r_[1., np.full(N - 1, .5)], 's': np.full(N, .5)}
def quad(a, par):                                                     # volume mean of the square, from the coefficients
    return float(np.einsum('ijk,i,j,k->', a.astype(np.float64)**2, *[WT[p] for p in par]))
def stats(u):
    w = (KZ * u[1] - KY * u[2], KX * u[2] - KZ * u[0], KY * u[0] - KX * u[1])
    return .5 * sum(quad(a, p) for a, p in zip(u, PU)), .5 * sum(quad(a, p) for a, p in zip(w, PW)) * 2 / Re
u = [np.zeros((N, N, N), F) for _ in range(3)]; u[0][1, 1, 1] = 1; u[1][1, 1, 1] = -1
E1 = np.exp(-K2 * dt / 2 / Re).astype(F); E2 = E1 * E1
t = 0.; rows = []; h = F(dt); t0 = time.time()
n = int(round(tend / dt))
for i in range(n + 1):
    if i % max(1, int(round(.05 / dt))) == 0:
        e, eps = stats(u); rows.append((t, e, eps))
        if i % int(round(1. / dt)) == 0: print('t %.2f E %.6f eps %.6f  %.0f s' % (t, e, eps, time.time() - t0), flush=True)
    a = rhs(u)
    b = rhs([E1 * (x + h / 2 * y) for x, y in zip(u, a)])
    c = rhs([E1 * x + h / 2 * y for x, y in zip(u, b)])
    d = rhs([E2 * x + h * E1 * y for x, y in zip(u, c)])
    u = [E2 * x + h / 6 * (E2 * p + 2 * E1 * (q + r) + s) for x, p, q, r, s in zip(u, a, b, c, d)]
    t += dt
R = np.array(rows); dE = -np.gradient(R[:, 1], R[:, 0])
np.savetxt(out, np.c_[R, dE], delimiter=',', fmt='%.7g', header='t,E,eps_from_enstrophy,minus_dEdt', comments='')
i = dE.argmax(); print('peak of -dE/dt %.6f at t %.2f; from enstrophy %.6f at %.2f' % (dE[i], R[i, 0], R[:, 2].max(), R[R[:, 2].argmax(), 0]))
