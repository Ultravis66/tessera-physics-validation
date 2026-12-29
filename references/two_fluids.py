"""The common part of the cases with two fluids and a free surface."""


def base(rho1, mu1, rho2, mu2, sigma, gravity):
    return [('physics.flow', 'vof'), ('physics.turbulence', 'laminar'), ('physics.rho1', rho1), ('physics.mu1', mu1), ('physics.rho2', rho2), ('physics.mu2', mu2), ('physics.sigma', sigma),
            ('physics.gravity', gravity)]


def region(i, shape, fluid, **k):
    r = 'initial.region%d.' % i
    return [('initial.regions', i), (r + 'shape', shape), (r + 'fluid', fluid)] + [(r + a, b) for a, b in k.items()]
