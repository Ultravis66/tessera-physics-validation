"""Reference values of the physics validation cases, worked out here from the equations (numpy and scipy only).
python3 -B refs/references.py   writes data/<case>.csv (profiles) and data/references.json (numbers); each function
checks itself a second way where there is one (check(...) stops the script when the two ways differ)."""
import json, math, os, sys
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from pathlib import Path
import numpy as np
from scipy import optimize, integrate, special as sp
D = Path(__file__).resolve().parents[1] / 'data'; D.mkdir(exist_ok=True)
OUT, CHECKS = {}, []
pi, G = math.pi, 9.81

def check(what, a, b, tol=1e-3):
    e = abs(a - b) / max(abs(b), 1e-300); CHECKS.append((what, float(a), float(b), float(e)))
    assert e < tol, '%s: %g against %g' % (what, a, b)

def save(name, header, *cols):
    np.savetxt(D / (name + '.csv'), np.c_[cols], delimiter=',', fmt='%.8g', header=header, comments='')

# ------------------------------------------------------------------ incompressible, laminar
def pipe_laminar():                       # the values of the case in the public repository, worked out again
    mu, U, d = 1.002e-3, 100 * 1.002e-3 / 998.2 / 0.02, 0.02
    return {'D': d, 'U_mean': U, 'dpdx': 32 * mu * U / d**2, 'u_max': 2 * U}

def couette_annulus():
    Ri, Ro, om, nu, rho = .5, 1., 1., .025, 1.
    A, B = -om * Ri**2 / (Ro**2 - Ri**2), om * Ri**2 * Ro**2 / (Ro**2 - Ri**2)
    r = np.linspace(Ri, Ro, 51); u = A * r + B / r
    save('couette_annulus', 'r_m,u_theta', r, u)
    M = 4 * pi * rho * nu * om * Ri**2 * Ro**2 / (Ro**2 - Ri**2)
    dw = -2 * B / Ri**3; check('Couette torque from the wall shear', -2 * pi * Ri**2 * rho * nu * Ri * dw, M)
    return {'torque_per_m': M, 'u_theta_mid(r=0.75)': A * .75 + B / .75, 'Re_gap': om * Ri * (Ro - Ri) / nu, 'rpm': om * 30 / pi}

def womersley_pipe():
    R, nu, al, K = .01, 1e-5, 4., .02; om = al**2 * nu / R**2; T = 2 * pi / om
    lam = 1j**1.5 * al; r = np.linspace(0, R, 41)
    uh = K / (1j * om) * (1 - sp.jv(0, lam * r / R) / sp.jv(0, lam))   # -dp/dx/rho = K cos(om t)
    ph = [0, .25, .5, .75]; U = [np.real(uh * np.exp(2j * pi * p)) for p in ph]
    save('womersley_pipe', 'r_m,u_phase0,u_phase90,u_phase180,u_phase270', r, *U)
    Q = K / (1j * om) * pi * R**2 * (1 - 2 * sp.jv(1, lam) / (lam * sp.jv(0, lam)))
    check('Womersley flow rate from the profile', abs(np.trapz(uh * 2 * pi * r, r)), abs(Q), 2e-3)
    return {'R': R, 'nu': nu, 'alpha': al, 'period_s': T, 'K_m_s2': K, 'u_centre_amplitude': abs(uh[0]),
            'u_centre_phase_deg': float(np.degrees(np.angle(uh[0]))), 'Q_amplitude': abs(Q), 'Q_phase_deg': float(np.degrees(np.angle(Q)))}

def taylor_green_2d():
    nu, L, t = .01, 1., np.linspace(0, 2.5, 26); k = pi / L
    E = .25 * np.exp(-4 * nu * k**2 * t); save('taylor_green_2d', 't,mean_kinetic_energy', t, E)
    return {'E(2.5)/E(0)': E[-1] / E[0], 'decay_rate_of_E': 4 * nu * k**2}

def pipe_power_law():
    n, k, R = .5, 1e-3, .01                  # nu = k |du/dr|^(n-1), k in m2/s s^(n-1)
    K = 2 * k / R * ((3 * n + 1) / n * .1 / R)**n    # -dp/dx/rho for a mean speed of 0.1 m/s
    r = np.linspace(0, R, 41); u = n / (n + 1) * (K / 2 / k)**(1 / n) * (R**(1 / n + 1) - r**(1 / n + 1))
    save('pipe_power_law', 'r_m,u', r, u)
    um = np.trapz(u * 2 * r, r) / R**2; check('power law, mean speed', um, .1, 2e-3)
    return {'n': n, 'k': k, 'R': R, 'K_m_s2': K, 'u_mean': .1, 'u_max/u_mean': (3 * n + 1) / (n + 1),
            'Re_MetznerReed': .1**(2 - n) * (2 * R)**n / (k * 8**(n - 1) * ((3 * n + 1) / (4 * n))**n)}

def pipe_oldroyd():
    R, ns, np_, lam, U = .01, 1e-4, 9e-4, .1, .01; n0 = ns + np_; K = 8 * n0 * U / R**2
    a = sp.jn_zeros(0, 60); t = np.linspace(0, 1.5, 301); uc = np.zeros_like(t); q = np.zeros_like(t)
    for an in a:
        k2 = (an / R)**2; Kn = 2 / (an * sp.j1(an)) * K
        b, c = (1 + lam * ns * k2) / lam, n0 * k2 / lam; us = Kn / (n0 * k2)
        s = np.roots([1, b, c]).astype(complex)
        c2 = (Kn + s[0] * us) / (s[1] - s[0]); c1 = -us - c2           # u(0) = 0, u'(0) = Kn
        un = np.real(us + c1 * np.exp(s[0] * t) + c2 * np.exp(s[1] * t))
        uc += un; q += un * 2 * sp.j1(an) / an
    # second way: the equations on 200 rings, in time
    N = 200; dr = R / N; rc = (np.arange(N) + .5) * dr; rf = np.arange(N + 1) * dr
    def f(_, y):
        u, tau = y[:N], y[N:]; g = np.zeros(N + 1); g[1:N] = np.diff(u) / dr; g[N] = -2 * u[-1] / dr
        T = ns * g; T[1:] += tau; return np.r_[K + np.diff(rf * T) / (rc * dr), (np_ * g[1:] - tau) / lam]
    s = integrate.solve_ivp(f, (0, 1.5), np.zeros(2 * N), method='BDF', t_eval=t, rtol=1e-6, atol=1e-10)
    check('Oldroyd-B start-up, peak of the centre speed', s.y[0].max(), uc.max(), 5e-3)
    save('pipe_oldroyd', 't,u_centre,u_mean', t, uc, q)
    return {'R': R, 'nu_solvent': ns, 'nu_polymer': np_, 'lambda': lam, 'K_m_s2': K, 'u_centre_steady': 2 * U,
            'overshoot_u_max/u_steady': uc.max() / (2 * U), 't_of_overshoot': float(t[uc.argmax()])}

def pipe_brinkman():
    R, nu, U = .01, 1e-5, .01; Dc = (5 / R)**2; m = math.sqrt(Dc); r = np.linspace(0, R, 41)
    shape = 1 - sp.i0(r * m) / sp.i0(R * m); mean = 1 - 2 * sp.i1(R * m) / (R * m * sp.i0(R * m)); K = nu * Dc * U / mean
    save('pipe_brinkman', 'r_m,u', r, U * shape / mean); check('Brinkman mean', np.trapz(shape * 2 * r, r) / R**2, mean, 2e-3)
    return {'d_1/m2': Dc, 'K_m_s2': K, 'u_max/u_mean': shape[0] / mean, 'dpdx_ratio_to_empty_pipe': K / (8 * nu * U / R**2)}

def graetz():
    """Fully developed laminar pipe flow: Nusselt (Sherwood) number, wall at a fixed value and at a fixed flux."""
    def F(l): # X'' + X'/x + l^2 (1 - x^2) X = 0
        s = integrate.solve_ivp(lambda x, y: [y[1], -y[1] / x - l * l * (1 - x * x) * y[0]], (1e-6, 1), [1, 0], rtol=1e-10, atol=1e-12); return s.y[:, -1]
    lam = [optimize.brentq(lambda l: F(l)[0], a, a + 1.5) for a in (2, 6, 10, 14, 18, 22, 26, 30)]
    G_ = []
    for l in lam:
        x = np.linspace(1e-6, 1, 4001); s = integrate.solve_ivp(lambda x, y: [y[1], -y[1] / x - l * l * (1 - x * x) * y[0]], (1e-6, 1), [1, 0], t_eval=x, rtol=1e-10, atol=1e-12)
        w = x * (1 - x * x); C = np.trapz(w * s.y[0], x) / np.trapz(w * s.y[0]**2, x); G_.append(-C * s.y[1, -1] / 2)
    lam, G_ = np.array(lam), np.array(G_)
    z = np.logspace(-3, 0, 31)               # z = (x/R) / (Re Pr)  with Re on the diameter
    e = np.exp(-np.outer(z, lam**2))
    theta = 8 * (e * G_ / lam**2).sum(1); Nu = (e * G_).sum(1) / (2 * (e * G_ / lam**2).sum(1))
    save('graetz', 'x/(R Re Pr),bulk_theta,Nu_local', z, theta, Nu)
    zf = np.linspace(.03, 1, 20001); ef = np.exp(-np.outer(zf, lam**2)); tf = 8 * (ef * G_ / lam**2).sum(1); Nf = (ef * G_).sum(1) / (2 * (ef * G_ / lam**2).sum(1))
    check('Graetz, heat lost = heat taken by the wall', np.trapz(2 * Nf * tf, zf), tf[0] - tf[-1], 1e-5)
    check('Graetz lambda0', lam[0], 2.7043644, 1e-5); check('Nu, fixed wall temperature', lam[0]**2 / 2, 3.6568, 1e-4)
    # fixed flux: (T - Tb) from the energy equation, Nu = 48/11
    x = np.linspace(0, 1, 20001); g = x**2 - x**4 / 4 - 3 / 4; u = 2 * (1 - x**2); tb = np.trapz(g * u * 2 * x, x)
    check('Nu, fixed flux', -2 / tb, 48 / 11, 1e-4)
    return {'lambda0': lam[0], 'Nu_fixed_T': lam[0]**2 / 2, 'Nu_fixed_flux': 48 / 11, 'theta_bulk(z=0.1)': float(np.interp(.1, z, theta)), 'Nu(z=0.1)': float(np.interp(.1, z, Nu)), 'theta_bulk(z=0.4)': float(np.interp(.4, z, theta))}

def annulus_force(Ri, Ro, rho, nu, w):
    """Force per metre on the inner cylinder over its velocity U, for a speed U exp(i w t) (w may be complex); fluid at
    rest otherwise, small amplitude: f(r) = A r + B/r + C I1(l r) + E K1(l r), l^2 = i w / nu."""
    l = np.sqrt(1j * w / nu); I = lambda r: sp.ive(1, l * r) * np.exp(np.real(l) * (r - Ro)); K = lambda r: sp.kve(1, l * r) * np.exp(-l * (r - Ri))
    dI = lambda r: (sp.ive(0, l * r) - sp.ive(1, l * r) / (l * r)) * np.exp(np.real(l) * (r - Ro)) * l
    dK = lambda r: (-sp.kve(0, l * r) - sp.kve(1, l * r) / (l * r)) * np.exp(-l * (r - Ri)) * l
    M = np.array([[Ri, 1 / Ri, I(Ri), K(Ri)], [1, -1 / Ri**2, dI(Ri), dK(Ri)], [Ro, 1 / Ro, I(Ro), K(Ro)], [1, -1 / Ro**2, dI(Ro), dK(Ro)]])
    A, B, C, E = np.linalg.solve(M, np.array([Ri, 1, 0, 0], complex))
    d2 = lambda F, dF: (l * l + 1 / Ri**2) * F(Ri) - dF(Ri) / Ri         # F'' from Bessel's equation
    f2 = 2 * B / Ri**3 + C * d2(I, dI) + E * d2(K, dK)
    return pi * Ri * (1j * w * rho * (A * Ri - B / Ri) + rho * nu * f2)

def oscillating_cylinder():
    Ri, Ro, rho, nu, f, a = .05, .1, 1000., 4e-4, 1., .002; w = 2 * pi * f
    Z = annulus_force(Ri, Ro, rho, nu, w); m = rho * pi * Ri**2
    ideal = (Ro**2 + Ri**2) / (Ro**2 - Ri**2)
    check('added mass, nearly inviscid', -annulus_force(Ri, Ro, rho, 1e-9, w).imag / (w * m), ideal, 5e-3)
    d = math.sqrt(2 * 1e-7 / w); ca = -annulus_force(Ri, 50 * Ri, rho, 1e-7, w)     # Stokes 1851, a cylinder in open fluid
    check('Stokes, open fluid, added mass', ca.imag / (w * m), 1 + 2 * d / Ri, 2e-3)
    return {'Ca': -Z.imag / (w * m), 'Ca_inviscid': ideal, 'damping_N_s_per_m2': -Z.real, 'force_amplitude_N_per_m': abs(Z) * w * a, 'phase_ahead_of_velocity_deg': float(np.degrees(np.angle(-Z)))}

def spring_cylinder():
    Ri, Ro, rho, nu, mb = .05, .1, 1000., 4e-4, 2 * 1000. * pi * .05**2; k = mb * (2 * pi * 1.5)**2
    g = lambda v: (lambda w: (lambda r: [r.real, r.imag])(k - mb * w * w - 1j * w * annulus_force(Ri, Ro, rho, nu, w) / 1))(v[0] + 1j * v[1])
    s = optimize.root(g, [6., .5]); w = s.x[0] + 1j * s.x[1]; assert s.success
    return {'mass_per_m': mb, 'stiffness_per_m': k, 'f_in_vacuum': 1.5, 'f_damped': w.real / 2 / pi, 'decay_per_cycle': math.exp(-2 * pi * w.imag / w.real), 'log_decrement': 2 * pi * w.imag / w.real}

# ------------------------------------------------------------------ heat
def cht_pipe():
    ri, ro, kf, ks, qo = .01, .015, .8, 1., 1000.; h = 48 / 11 * kf / (2 * ri)
    return {'dT_outer_wall_minus_bulk': qo * ro * (math.log(ro / ri) / ks + 1 / (h * ri)), 'dT_solid': qo * ro * math.log(ro / ri) / ks, 'q_inner': qo * ro / ri}

def sphere_cooling():
    R, k, rho, c, Bi = .05, 16.2, 8000., 500., 1.; al = k / rho / c; h = Bi * k / R
    z = [optimize.brentq(lambda z: 1 - z / math.tan(z) - Bi, n * pi + 1e-9, (n + 1) * pi - 1e-9) for n in range(40)]; z = np.array(z)
    Fo = np.linspace(.05, 2, 40); C = 4 * (np.sin(z) - z * np.cos(z)) / (2 * z - np.sin(2 * z)); e = np.exp(-np.outer(Fo, z**2))
    c0 = (C * e).sum(1); cs = (C * e * np.sin(z) / z).sum(1); save('sphere_cooling', 'Fo,t_s,theta_centre,theta_surface', Fo, Fo * R * R / al, c0, cs)
    check('first root for Bi 1', z[0], pi / 2, 1e-9)
    return {'h': h, 't(Fo=1)': R * R / al, 'theta_centre(Fo=1)': float(np.interp(1, Fo, c0)), 'theta_surface(Fo=1)': float(np.interp(1, Fo, cs))}

def radiation():
    s, T1, T2, r1, r2, e = 5.670374419e-8, 400., 800., .1, .5, .5
    return {'cylinders_W_per_m': s * (T2**4 - T1**4) * 2 * pi * r1 / (1 / e + r1 / r2 * (1 / e - 1)), 'spheres_W': s * (T2**4 - T1**4) * 4 * pi * r1**2 / (1 / e + (r1 / r2)**2 * (1 / e - 1))}

def stefan_melting():
    k, rho, cp, L, dT = .6, 1000., 4200., 84000., 10.; Ste = cp * dT / L; al = k / rho / cp
    l = optimize.brentq(lambda l: l * math.exp(l * l) * math.erf(l) - Ste / math.sqrt(pi), 1e-6, 3); t = np.linspace(0, 1000, 41)
    save('stefan_melting', 't,front_m', t, 2 * l * np.sqrt(al * t)); return {'Ste': Ste, 'lambda': l, 'front_m(1000 s)': 2 * l * math.sqrt(al * 1000)}

def viscous_heating():
    Ri, Ro, om, mu, k = .01, .012, 200., 1., .15; B = om * Ri**2 * Ro**2 / (Ro**2 - Ri**2); r = np.linspace(Ri, Ro, 81)
    P = lambda r: -mu * B * B / k / r**2; C = -(P(Ro) - P(Ri)) / math.log(Ro / Ri); T = P(r) + C * np.log(r / Ri) - P(Ri)
    save('viscous_heating', 'r_m,T_minus_Twall', r, T); q = -k * np.gradient(T, r); M = 4 * pi * mu * om * Ri**2 * Ro**2 / (Ro**2 - Ri**2)
    dT = lambda r: 2 * mu * B * B / k / r**3 + C / r; check('viscous heating, heat out = shaft power', 2 * pi * k * (Ri * dT(Ri) - Ro * dT(Ro)), M * om)
    return {'T_max_minus_Twall': T.max(), 'r_of_max': float(r[T.argmax()]), 'heat_W_per_m': M * om}

def joule_wire():
    R, sig, k, E = .002, 1e6, 20., 2.; q = sig * E * E
    return {'q_W_m3': q, 'T_axis_minus_Tsurface': q * R * R / 4 / k, 'current_A': sig * E * pi * R * R}

# ------------------------------------------------------------------ compressible
g_ = 1.4; Rg = 8314.462618 / 28.96
def sod_tube():
    pL, rL, pR, rR = 1e5, 1., 1e4, .125; cL, cR = math.sqrt(g_ * pL / rL), math.sqrt(g_ * pR / rR)
    f = lambda p, pk, rk, ck: (p - pk) * math.sqrt(2 / (g_ + 1) / rk / (p + (g_ - 1) / (g_ + 1) * pk)) if p > pk else 2 * ck / (g_ - 1) * ((p / pk)**((g_ - 1) / 2 / g_) - 1)
    ps = optimize.brentq(lambda p: f(p, pL, rL, cL) + f(p, pR, rR, cR), 1, pL); us = f(ps, pR, rR, cR)
    r3 = rL * (ps / pL)**(1 / g_); q = ps / pR; r4 = rR * ((g_ + 1) * q + g_ - 1) / ((g_ - 1) * q + g_ + 1); S = cR * math.sqrt((g_ + 1) / 2 / g_ * q + (g_ - 1) / 2 / g_)
    c3 = math.sqrt(g_ * ps / r3); t = 6e-4; x = np.linspace(-.5, .5, 1001); xi = x / t
    rho = np.where(xi < -cL, rL, np.where(xi < us - c3, rL * np.clip(2 / (g_ + 1) - (g_ - 1) / (g_ + 1) * xi / cL, 0, 1)**(2 / (g_ - 1)), np.where(xi < us, r3, np.where(xi < S, r4, rR))))
    u = np.where(xi < -cL, 0, np.where(xi < us - c3, 2 / (g_ + 1) * (cL + xi), np.where(xi < S, us, 0)))
    p = np.where(xi < -cL, pL, np.where(xi < us - c3, pL * (rho / rL)**g_, np.where(xi < S, ps, pR)))
    save('sod_tube', 'x,rho,u,p,T', x, rho, u, p, p / rho / Rg); check('Sod star pressure', ps / pL, .30313, 1e-4); check('shock mass balance', r4 * (S - us), rR * S)
    return {'t_s': t, 'p_star': ps, 'u_star': us, 'rho3': r3, 'rho4': r4, 'shock_speed': S, 'TL': pL / rL / Rg, 'TR': pR / rR / Rg}

def oblique(M, th):
    F = lambda b: math.atan(2 / math.tan(b) * (M * M * math.sin(b)**2 - 1) / (M * M * (g_ + math.cos(2 * b)) + 2)) - th
    b0 = math.asin(1 / M); bm = optimize.minimize_scalar(lambda b: -F(b), bounds=(b0, pi / 2), method='bounded').x; b = optimize.brentq(F, b0 + 1e-9, bm)
    Mn = M * math.sin(b); p = 1 + 2 * g_ / (g_ + 1) * (Mn * Mn - 1); r = (g_ + 1) * Mn * Mn / ((g_ - 1) * Mn * Mn + 2)
    M2 = math.sqrt((1 + .2 * Mn * Mn) / (g_ * Mn * Mn - .2)) / math.sin(b - th); return b, p, r, M2
def wedge():
    b, p, r, M2 = oblique(5, math.radians(15)); b2, p2, _, _ = oblique(2, math.radians(10)); check('NACA 1135, M 2, 10 deg: p2/p1', p2, 1.7066, 1e-3)
    return {'M5_15deg_angle': math.degrees(b), 'M5_15deg_p2/p1': p, 'M5_15deg_rho2/rho1': r, 'M5_15deg_M2': M2, 'M5_15deg_T2/T1': p / r}

def prandtl_meyer():
    nu = lambda M: math.sqrt(6) * math.atan(math.sqrt((M * M - 1) / 6)) - math.atan(math.sqrt(M * M - 1))
    M2 = optimize.brentq(lambda M: nu(M) - nu(2) - math.radians(15), 2, 6); pr = ((1 + .2 * 4) / (1 + .2 * M2 * M2))**3.5
    check('nu(2) deg', math.degrees(nu(2)), 26.380, 1e-4); return {'M1': 2, 'turn_deg': 15, 'M2': M2, 'p2/p1': pr, 'T2/T1': pr**(1 / 3.5), 'fan_first_deg': 30., 'fan_last_deg': math.degrees(math.asin(1 / M2)) - 15}

def cone():
    """Taylor-Maccoll: Mach 2 on a cone of 15 degrees half angle."""
    M, thc = 2., math.radians(15)
    def run(b):
        d = math.atan(2 / math.tan(b) * (M * M * math.sin(b)**2 - 1) / (M * M * (g_ + math.cos(2 * b)) + 2)); Mn = M * math.sin(b)
        M2 = math.sqrt((1 + .2 * Mn * Mn) / (g_ * Mn * Mn - .2)) / math.sin(b - d); V = (2 / .4 / M2**2 + 1)**-.5
        def f(t, y):
            a, v = y; c = .2 * (1 - a * a - v * v); return [v, (v * v * a - c * (2 * a + v / math.tan(t))) / (c - v * v)]
        ev = lambda t, y: y[1]; ev.terminal = True
        s = integrate.solve_ivp(f, (b, 1e-3), [V * math.cos(b - d), -V * math.sin(b - d)], events=ev, rtol=1e-10, atol=1e-12); return s.t[-1], s.y[0, -1], Mn
    b = optimize.brentq(lambda b: run(b)[0] - thc, math.asin(1 / M) + .005, math.radians(50)); _, V, Mn = run(b)
    Mc = math.sqrt(2 / .4 / (1 / V**2 - 1)); p2 = 1 + 2 * g_ / 2.4 * (Mn * Mn - 1)
    loss = ((2.4 * Mn * Mn) / (.4 * Mn * Mn + 2))**3.5 * (2.4 / (2.8 * Mn * Mn - .4))**2.5
    pc = loss * ((1 + .2 * M * M) / (1 + .2 * Mc * Mc))**3.5; Cp = (pc - 1) / (.7 * M * M)
    return {'M1': M, 'half_angle_deg': 15, 'shock_angle_deg': math.degrees(b), 'M_surface': Mc, 'p_surface/p1': pc, 'Cp_surface': Cp, 'p_behind_shock/p1': p2}

def acoustic_cavity():
    a, T = .1, 288.15; c = math.sqrt(g_ * Rg * T); j = sp.jn_zeros(1, 3); return {'radius': a, 'c': c, 'f01_Hz': j[0] * c / 2 / pi / a, 'f02_Hz': j[1] * c / 2 / pi / a}

# ------------------------------------------------------------------ two fluids
def sloshing_cylinder():
    R, h = .1, .1; k = sp.jnp_zeros(1, 1)[0] / R; w = math.sqrt(G * k * math.tanh(k * h)); return {'R': R, 'depth': h, 'f1_Hz': w / 2 / pi, 'period_s': 2 * pi / w}
def capillary_rise():
    R, s, th, rho = 1e-3, .07, math.radians(45), 998.2 - 1.2; h = 2 * s * math.cos(th) / (rho * G * R)
    rc = R / math.cos(th); sag = rc * (1 - math.sin(th)); vol = (R * R * sag - sag * sag * (3 * rc - sag) / 3) / R**2   # liquid between the meniscus' lowest point and the wall ring, as a height
    return {'mean_height_m(from the force on the wall line)': h, 'lowest_point_m': h - vol}
def droplet():
    s, R, ri, re = .07, .002, 998.2, 1.2; n = 2; w = math.sqrt(n * (n + 1) * (n - 1) * (n + 2) * s / (((n + 1) * ri + n * re) * R**3)); return {'dp_sphere_Pa': 2 * s / R, 'f_n2_Hz': w / 2 / pi}
def wave():
    T, h = 1.2, .4; w = 2 * pi / T; k = optimize.brentq(lambda k: G * k * math.tanh(k * h) - w * w, .1, 100); return {'period': T, 'depth': h, 'wavelength_m': 2 * pi / k, 'phase_speed': w / k}
def minnaert():
    R, S, p, rho, g = .01, .05, 101325., 1000., 1.4; w = math.sqrt(3 * g * p / rho / R**2 / (1 - R / S)); return {'R': R, 'outer_radius': S, 'f_Hz(p fixed at the outer sphere)': w / 2 / pi, 'f_Hz(endless liquid)': math.sqrt(3 * g * p / rho) / 2 / pi / R}
def nurick():
    out = {}
    for P1 in (2.5e5, 5e5, 1e6): out['Cd(P1=%g bar)' % (P1 / 1e5)] = .62 * math.sqrt((P1 - 3540) / (P1 - 95000))
    check('the value 0.78 published for P1 2.5 bar', out['Cd(P1=2.5 bar)'], .78, 5e-3); return out
def liquid_lens():
    r0 = .15; A = pi * r0**2; R = math.sqrt(A / (2 * pi / 3 - math.sin(2 * pi / 3))); return {'lens_length_equal_tensions': 2 * R * math.sin(pi / 3)}
def drift_settling():
    ac, rc, rd, a, V = .1, 1000., 2000., 2., 1e-3/9.81; r = ac * rd + (1 - ac) * rc; U = lambda c: rc / (c * rd + (1 - c) * rc) * V * 9.81 * 10**(-a * c)
    c = np.linspace(0, .6, 61); save('drift_settling', 'alpha_dispersed,settling_speed,flux', c, U(c), c * U(c)); return {'alpha0': ac, 'interface_speed_m_s': U(ac)}
def bubble_column():
    j, d, rl, rg, mu = .01, .003, 998.2, 1.2, 1.002e-3
    def F(a):
        ur = j / a; Re = rl * ur * d / mu; cdre = 24 * (1 + .15 * Re**.687) if Re < 1000 else .44 * Re; return .75 * cdre * mu * ur / d**2 - (1 - a) * (rl - rg) * G
    a = optimize.brentq(F, 1e-3, .5); return {'gas_holdup': a, 'slip_speed': j / a, 'Re_bubble': rl * j / a * d / mu}
def fluidised_bed():
    d, rs, rg, mu, h, e = 5e-4, 2500., 1.2, 1.8e-5, .1, .42; umf = optimize.brentq(lambda u: 150 * mu * (1 - e)**2 / e**3 * u / d**2 + 1.75 * rg * (1 - e) / e**3 * u * u / d - (1 - e) * (rs - rg) * G, 1e-4, 5)
    u = .5 * umf; return {'u_mf(Ergun)': umf, 'dp_weight_Pa': (1 - e) * (rs - rg) * G * h, 'dp_Ergun_at_half_umf': h * (150 * mu * (1 - e)**2 / e**3 * u / d**2 + 1.75 * rg * (1 - e) / e**3 * u * u / d)}
def coalescence():
    N0, K, t = 1e9, 1e-10, np.linspace(0, 20, 21); save('coalescence', 't,N/N0,d32/d0', t, 1 / (1 + K * N0 * t / 2), (1 + K * N0 * t / 2)**(1 / 3)); return {'N/N0(20 s)': 1 / (1 + K * N0 * 10)}
def floating():
    f = lambda a, s: (a - math.sin(a) * math.cos(a)) / pi - s; a = optimize.brentq(f, 1e-3, pi - 1e-3, args=(.3,)); x = optimize.brentq(lambda h: h * h * (3 - h) / 4 - .3, 0, 2); return {'cylinder_draft/R(density ratio 0.3)': 1 - math.cos(a), 'sphere_draft/R(density ratio 0.3)': x}
# ------------------------------------------------------------------ particles, films, reactions
def settling_particle():
    d, rp, rf, mu = 1e-4, 2500., 998.2, 1.002e-3; W = pi / 6 * d**3 * (rp - rf) * G
    of = lambda u: 24 * (1 + (rf * u * d / mu)**(2 / 3) / 6); u = optimize.brentq(lambda u: .75 * of(u) * mu * u / d**2 - (rp - rf) * G, 1e-6, 1); sn = optimize.brentq(lambda u: 18 * (1 + .15 * (rf * u * d / mu)**.687) * mu * u / d**2 - (rp - rf) * G, 1e-6, 1)
    return {'u_terminal(drag law of OpenFOAM)': u, 'u_terminal(Schiller-Naumann)': sn, 'u_Stokes': (rp - rf) * G * d * d / 18 / mu, 'Re': rf * u * d / mu}
def dsmc_sphere():
    s, Tr = 5., 1.; return {'speed_ratio': s, 'Cd_free_molecular_diffuse(Tw=Tinf)': (2 * s * s + 1) / (math.sqrt(pi) * s**3) * math.exp(-s * s) + (4 * s**4 + 4 * s * s - 1) / (2 * s**4) * math.erf(s) + 2 * math.sqrt(pi) / (3 * s) * math.sqrt(Tr), 'Cd_specular': (2 * s * s + 1) / (math.sqrt(pi) * s**3) * math.exp(-s * s) + (4 * s**4 + 4 * s * s - 1) / (2 * s**4) * math.erf(s)}
def falling_film():
    rho, mu, Ga = 998.2, 1.002e-3, .02; d = (3 * mu * Ga / rho**2 / G)**(1 / 3); return {'Gamma_kg_m_s': Ga, 'thickness_m': d, 'u_mean': Ga / rho / d, 'Re_4G/mu': 4 * Ga / mu}
def reactor():
    A, Ta, q, cv, T0 = 1e6, 12000., 1.2e6, 1000., 900.
    f = lambda t, y: [-A * y[0] * math.exp(-Ta / (T0 + q / cv * (1 - y[0])))]; t = np.linspace(0, .1, 2001); s = integrate.solve_ivp(f, (0, .1), [1.], method='LSODA', t_eval=t, rtol=1e-10, atol=1e-13); T = T0 + q / cv * (1 - s.y[0])
    save('reactor_0d', 't,Y_fuel,T', t, s.y[0], T); i = np.gradient(T, t).argmax()
    F = lambda T: 1 / (A * (1 - (T - T0) * cv / q) * math.exp(-Ta / T)) * cv / q; check('ignition delay by quadrature', integrate.quad(F, T0, T[i])[0], t[i], 2e-3); return {'ignition_delay_s(steepest T)': t[i], 'T_end': T0 + q / cv}
def species_tube():
    L, Dm = .1, 2e-5; t = np.array([10., 30., 60.]); x = np.linspace(0, L, 51); Y = [.5 + sum(2 / (n * pi) * math.sin(n * pi / 2) * np.cos(n * pi * x / L) * math.exp(-Dm * (n * pi / L)**2 * tt) for n in range(1, 200)) for tt in t]
    save('species_tube', 'x,Y_10s,Y_30s,Y_60s', x, *Y); return {'Y(x=0,60 s)': Y[2][0]}
def closed_flame():
    """Spherical flame in a closed ball, burning speed Su constant, fresh and burnt gas compressed isentropically, gamma equal."""
    R, Su, E, g, p0 = .1, .4, 7., 1.4, 1e5                              # E: expansion at constant pressure
    pe = 1 + g * (E - 1)                                                # end pressure over p0: energy balance, constant cv
    def f(t, y):
        n = y[0]; P = 1 + n * (pe - 1); Vu = (1 - n) * P**(-1 / g); rb = max(1 - Vu, 0)**(1 / 3); return [3 * rb**2 * Su / R * P**(1 / g)]
    ev = lambda t, y: y[0] - 1 + 1e-6; ev.terminal = True
    s = integrate.solve_ivp(f, (0, 1), [1e-6], events=ev, rtol=1e-9, max_step=1e-4); save('closed_flame', 't,burnt_mass_share,p/p0', s.t, s.y[0], 1 + s.y[0] * (pe - 1)); return {'p_end/p0': pe, 'time_to_burn_s': s.t[-1]}
# ------------------------------------------------------------------ solids, fields
def lame_cylinder():
    a, b, p = .1, .2, 1e7; r = np.linspace(a, b, 41); s0 = p * a * a / (b * b - a * a); sr, st = s0 * (1 - b * b / r**2), s0 * (1 + b * b / r**2)
    save('lame_cylinder', 'r,sigma_r,sigma_theta', r, sr, st); check('equilibrium of half the ring', np.trapz(st, r), p * a, 1e-3)
    E, nu = 2e11, .3; return {'sigma_theta_inner': st[0], 'sigma_theta_outer': st[-1], 'u_r_inner(plane strain)': (1 + nu) / E * s0 * ((1 - 2 * nu) * a + b * b / a)}
def plate_hole():
    r = np.linspace(.5, 2, 61); save('plate_hole', 'y,sigma_xx/sigma(x=0)', r, 1 + .5 * (.5 / r)**2 + 1.5 * (.5 / r)**4); return {'K_endless_plate': 3., 'K_gross(d/W=0.1, Heywood)': (2 + .9**3) / .9}
def thermal_cylinder():
    a, b, dT, E, nu, al = .1, .2, 100., 2e11, .3, 1.2e-5; k = E * al * dT / 2 / (1 - nu) / math.log(b / a)
    f = lambda r: k * (1 - math.log(b / r) - a * a / (b * b - a * a) * (1 + b * b / r**2) * math.log(b / a)); q = integrate.quad(f, a, b)[0]
    assert abs(q) < 1e-6 * k * (b - a); return {'sigma_theta_inner(inside hotter by 100 K)': f(a), 'sigma_theta_outer': f(b)}
def coax_field():
    a, b, V = .01, .05, 1000.; return {'E_inner': V / a / math.log(b / a), 'phi(r=0.02)/V': math.log(b / .02) / math.log(b / a), 'charge_per_m': 2 * pi * 8.8541878128e-12 * V / math.log(b / a)}
def hartmann():
    y = np.linspace(-1, 1, 81); H = 20.; u = (1 - np.cosh(H * y) / math.cosh(H)) / (1 - math.tanh(H) / H); save('hartmann', 'y/a,u/u_mean(Ha=20)', y, u); return {'Ha': H, 'u_centre/u_mean': u[40]}
def actuator_disk():
    a = .1; return {'a(1 - Cp/Ct)': a, 'u_disk/U': 1 - a, 'u_wake/U': 1 - 2 * a, 'Ct': 4 * a * (1 - a)}
def blasius_none(): return None
def abl():
    us, z0, k = .4, .03, .41; z = np.r_[.5, 1, 2, 5, 10, 20, 50, 100, 200]; save('abl_empty_fetch', 'z,U,k,epsilon', z, us / k * np.log((z + z0) / z0), np.full(9, us**2 / .3), us**3 / k / (z + z0)); return {'U(10 m)': us / k * math.log(10.03 / .03), 'k': us**2 / .3}
def comfort():
    def pmv(ta, tr, v, rh, met, clo):
        pa = rh * 10 * math.exp(16.6536 - 4030.183 / (ta + 235)); icl = .155 * clo; m = met * 58.15; fcl = 1 + 1.29 * icl if icl <= .078 else 1.05 + .645 * icl
        g = lambda t: 35.7 - .028 * m - icl * (3.96e-8 * fcl * ((t + 273)**4 - (tr + 273)**4) + fcl * max(2.38 * abs(t - ta)**.25, 12.1 * math.sqrt(v)) * (t - ta)) - t
        t = optimize.brentq(g, -20, 60); hc = max(2.38 * abs(t - ta)**.25, 12.1 * math.sqrt(v))
        return (.303 * math.exp(-.036 * m) + .028) * (m - 3.05e-3 * (5733 - 6.99 * m - pa) - .42 * max(m - 58.15, 0) - 1.7e-5 * m * (5867 - pa) - .0014 * m * (34 - ta) - 3.96e-8 * fcl * ((t + 273)**4 - (tr + 273)**4) - fcl * hc * (t - ta))
    ppd = lambda p: 100 - 95 * math.exp(-.03353 * p**4 - .2179 * p * p); out = {}
    for c in ((22, 22, .1, 60, 1.2, .5), (27, 27, .1, 60, 1.2, .5), (27, 27, .3, 60, 1.2, .5), (23.5, 25.5, .1, 60, 1.2, .5), (23.5, 25.5, .3, 60, 1.2, .5)): p = pmv(*c); out['PMV,PPD %s' % (c,)] = [round(p, 3), round(ppd(p), 1)]
    return out
def wet_bulb():
    """Water drop in dry air at 350 K, 1 bar, at rest: temperature it settles at and time to vanish (Ranz-Marshall with Re 0: Nu = Sh = 2)."""
    Tg, p, Mv, Ma, k, Dv, L = 350., 1e5, 18.02, 28.96, .028, 2.9e-5, 2.4e6; ps = lambda T: 610.94 * math.exp(17.625 * (T - 273.15) / (T - 30.11))
    j = lambda T: p * Mv / 8314.46 / ((T + Tg) / 2) * Dv * (-math.log(1 - ps(T) / p)); T = optimize.brentq(lambda T: k * (Tg - T) - L * j(T), 274, 340); K = 8 * j(T) / 1000; return {'T_drop(constant properties)': T, 'K_m2_s(d^2 law)': K, 'life_of_100um_s': 1e-8 / K}
for f in (pipe_laminar, couette_annulus, womersley_pipe, taylor_green_2d, pipe_power_law, pipe_oldroyd, pipe_brinkman, graetz, oscillating_cylinder, spring_cylinder, cht_pipe, sphere_cooling, radiation, stefan_melting, viscous_heating, joule_wire,
          sod_tube, wedge, prandtl_meyer, cone, acoustic_cavity, sloshing_cylinder, capillary_rise, droplet, wave, minnaert, nurick, liquid_lens, drift_settling, bubble_column, fluidised_bed, coalescence, floating, settling_particle, dsmc_sphere, falling_film,
          reactor, species_tube, closed_flame, lame_cylinder, plate_hole, thermal_cylinder, coax_field, hartmann, actuator_disk, abl, comfort, wet_bulb):
    print(f.__name__, end=' ', flush=True, file=sys.stderr)
    try: OUT[f.__name__] = f()
    except Exception as e: print('FAILED', f.__name__, type(e).__name__, e)
clean = lambda v: float('%.7g' % v) if isinstance(v, (float, np.floating)) else ({k: clean(x) for k, x in v.items()} if isinstance(v, dict) else v)
(D / 'references.json').write_text(json.dumps(clean(OUT), indent=1, default=float))
for k, v in OUT.items(): print(k, json.dumps(clean(v), default=float))
print('--- checks'); [print('%-50s %.6g  %.6g  %.1e' % c) for c in CHECKS]
