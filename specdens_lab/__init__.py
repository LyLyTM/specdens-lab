"""Exact-arithmetic toy census of spectral densities vs band spectra.

Inspired only by the abstract of arXiv:2612.40171 (Sadovskii, submitted
24 Dec 2026): interacting electrons are described by the spectral density
A(k, omega) with damping, quasiparticle residue and incoherent weight;
in a Hubbard/DMFT model of metallic hydrogen, growing U turns the band
into a narrowing quasiparticle band plus two Hubbard bands, then a Mott
insulator.

This package does NOT reproduce the paper.  It formalises small toy
models whose spectral weights, moments, sum rules and broadening effects
are exact Fractions: the atomic Hubbard limit, a three-pole
(quasiparticle + Hubbard bands) ansatz, Hubbard-I style k-resolved
Green functions at the Fermi level, finite-lattice configuration census,
closed-walk band moments, and the two-site Hubbard dimer (float where
square roots appear, labelled as such).
"""

from fractions import Fraction
from itertools import product
import math

F = Fraction


# ---------------------------------------------------------------- atomic

def atomic_poles(eps, U, n_down):
    """Atomic-limit spectral poles for one spin: (position, weight) pairs.

    Adding/removing an up electron costs eps if the down state is empty
    (weight 1 - n_down) and eps + U if it is occupied (weight n_down).
    """
    eps, U, n_down = F(eps), F(U), F(n_down)
    return [(eps, 1 - n_down), (eps + U, n_down)]


def moments(poles, order=4):
    """Spectral moments M_m = sum_i w_i * x_i^m for m = 0..order."""
    return [sum(w * x ** m for x, w in poles) for m in range(order + 1)]


def atomic_variance(U, filling):
    """Variance of the atomic spectrum, paramagnetic n_down = filling/2."""
    p = F(filling) / 2
    return F(U) ** 2 * p * (1 - p)


# ------------------------------------------------------- three-pole ansatz

def quasiparticle_weight(U, Uc=F(8)):
    """Toy Brinkman-Rice-like residue Z = 1 - (U/Uc)^2, clipped at 0.

    A lab ansatz, not a result of the paper: Z(0)=1 (pure band),
    Z(Uc)=0 (all weight incoherent).
    """
    U, Uc = F(U), F(Uc)
    if U >= Uc:
        return F(0)
    return 1 - (U / Uc) ** 2


def three_pole(U, Uc=F(8)):
    """Half-filled three-pole spectrum: Z at 0, (1-Z)/2 at +/- U/2."""
    U = F(U)
    z = quasiparticle_weight(U, Uc)
    side = (1 - z) / 2
    return [(-U / 2, side), (F(0), z), (U / 2, side)]


def support_gap(poles):
    """Distance from omega=0 to the nearest pole carrying weight."""
    return min(abs(x) for x, w in poles if w > 0)


# ------------------------------------------------------------- broadening

def lorentzian_tilde(omega, poles, eta):
    """Broadened spectrum without the 1/pi factor: sum w*eta/((w-x)^2+eta^2).

    Exact Fraction for rational inputs.  This is pi * A_eta(omega).
    """
    omega, eta = F(omega), F(eta)
    return sum(w * eta / ((omega - x) ** 2 + eta ** 2) for x, w in poles)


def two_pole_resolved(U, eta):
    """True if two poles at +/-U/2 show a valley at 0 after broadening."""
    poles = [(-F(U) / 2, F(1, 2)), (F(U) / 2, F(1, 2))]
    return lorentzian_tilde(0, poles, eta) < lorentzian_tilde(F(U) / 2, poles, eta)


def window_weight(pole_x, half_width, gamma):
    """Lorentzian weight of one pole inside [-W, W] (float, arctan)."""
    return (math.atan((half_width - pole_x) / gamma)
            + math.atan((half_width + pole_x) / gamma)) / math.pi


# ------------------------------------------------- Hubbard-I Fermi level

def hubbard1_fermi(eps_k, U, eta):
    """-Im G_k(i eta) for G = 1/(w - eps_k - (U^2/4)/w), exact Fraction.

    At w = i*eta the denominator is -eps_k + i*(eta + U^2/(4 eta)), so
    -Im G = b / (eps_k^2 + b^2) with b = eta + U^2/(4 eta).
    """
    eps_k, U, eta = F(eps_k), F(U), F(eta)
    b = eta + U ** 2 / (4 * eta)
    return b / (eps_k ** 2 + b ** 2)


def hubbard1_poles(eps_k, U):
    """Poles/weights of the Hubbard-I Green function (float positions).

    Poles solve w^2 - eps_k w - U^2/4 = 0; weights are residues
    w_i / (2 w_i - eps_k).  Returned as floats (square root).
    """
    e, u = float(eps_k), float(U)
    disc = math.sqrt(e * e + u * u)
    out = []
    for w in ((e - disc) / 2, (e + disc) / 2):
        out.append((w, w / (2 * w - e) if 2 * w != e else 0.5))
    return out


# ------------------------------------------------------- configuration census

def config_census(n_sites):
    """Census of product states: each site 0/up/down/both (4^N states).

    Returns dict (n_electrons, double_occupancy, sz2) -> count, where
    sz2 = n_up - n_down (twice Sz).
    """
    census = {}
    for state in product(range(4), repeat=n_sites):
        n = sum((s & 1) + (s >> 1) for s in state)
        d = sum(1 for s in state if s == 3)
        sz2 = sum((s & 1) - (s >> 1) for s in state)
        census[(n, d, sz2)] = census.get((n, d, sz2), 0) + 1
    return census


# ------------------------------------------------------------- band moments

def cycle_closed_walks(n_sites, steps):
    """Closed walks of given length on cycle C_N from one site (exact int).

    (1/N) Tr H^m / t^m for the nearest-neighbour ring: the m-th spectral
    moment of the non-interacting band in units of t^m.
    """
    pos = {0: 1}
    for _ in range(steps):
        nxt = {}
        for x, c in pos.items():
            for y in ((x - 1) % n_sites, (x + 1) % n_sites):
                nxt[y] = nxt.get(y, 0) + c
        pos = nxt
    return pos.get(0, 0)


# ------------------------------------------------------------------- dimer

def dimer_ground(U, t=F(1)):
    """Two-site Hubbard dimer, 2 electrons: (E0, total double occupancy).

    E0 = (U - sqrt(U^2 + 16 t^2)) / 2, D = dE0/dU.  Float (square root).
    """
    u, tt = float(U), float(t)
    root = math.sqrt(u * u + 16 * tt * tt)
    return (u - root) / 2, 0.5 * (1 - u / root)


def residue_from_slope(a):
    """Quasiparticle residue Z = 1/(1 - dSigma/dw) for slope a <= 0."""
    return 1 / (1 - F(a))
