"""Census tables for specdens-lab.  Run: python3 benchmarks/run_benchmarks.py"""
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from specdens_lab import (atomic_poles, atomic_variance, config_census,
                          cycle_closed_walks, dimer_ground, hubbard1_fermi,
                          hubbard1_poles, lorentzian_tilde, moments,
                          quasiparticle_weight, residue_from_slope,
                          support_gap, three_pole, two_pole_resolved,
                          window_weight)


def show(title, rows):
    print(f"\n== {title} ==")
    for r in rows:
        print("  " + " | ".join(str(x) for x in r))


# 1. Atomic poles vs filling (eps=0, U=4): weight transfer with doping.
rows = []
for n in [F(0), F(1, 2), F(1), F(3, 2), F(2)]:
    poles = atomic_poles(0, 4, n / 2)
    m = moments(poles, 2)
    rows.append((f"n={n}", poles, f"M0={m[0]} M1={m[1]} M2={m[2]}",
                 f"var={atomic_variance(4, n)}"))
show("1. Atomic Hubbard poles, U=4, paramagnetic", rows)

# 2. Three-pole ansatz: Z, Hubbard-band weight, moments, gap vs U (Uc=8).
rows = []
for U in [0, 2, 4, 6, 8, 12]:
    poles = three_pole(U)
    m = moments(poles, 4)
    rows.append((f"U={U}", f"Z={quasiparticle_weight(U)}",
                 f"side={(1 - quasiparticle_weight(U)) / 2}",
                 f"M2={m[2]}", f"M4={m[4]}", f"gap={support_gap(poles)}"))
show("2. Three-pole spectrum (toy Z=1-(U/8)^2)", rows)

# 3. Broadened Fermi-level weight pi*A_eta(0), eta=1/4: metal vs insulator.
rows = []
for U in [0, 2, 4, 6, 8, 12, 16]:
    rows.append((f"U={U}", f"piA(0)={lorentzian_tilde(0, three_pole(U), F(1, 4))}",
                 f"~{float(lorentzian_tilde(0, three_pole(U), F(1, 4))):.4f}"))
show("3. Broadened pi*A(0), eta=1/4 (three-pole)", rows)

# 4. Resolving two Hubbard poles: valley criterion vs U/eta.
rows = []
for ratio in [F(1), F(3, 2), F(2), F(5, 2), F(3), F(4)]:
    eta = F(1, 4)
    U = ratio * eta
    poles = [(-U / 2, F(1, 2)), (U / 2, F(1, 2))]
    rows.append((f"U/eta={ratio}", f"valley/peak="
                 f"{lorentzian_tilde(0, poles, eta) / lorentzian_tilde(U / 2, poles, eta)}",
                 f"resolved={two_pole_resolved(U, eta)}"))
show("4. Two-pole resolution under Lorentzian broadening", rows)

# 5. Hubbard-I Fermi-level spectral weight vs eps_k and U (eta=1/10).
rows = []
for U in [0, 2, 4, 8]:
    rows.append((f"U={U}",) + tuple(
        f"eps={e}: {hubbard1_fermi(e, U, F(1, 10))} "
        f"(~{float(hubbard1_fermi(e, U, F(1, 10))):.4f})"
        for e in [0, 2, 4]))
show("5. Hubbard-I -Im G_k(i eta), eta=1/10", rows)

# 6. Hubbard-I poles at eps=0 and eps=2 (float).
rows = []
for U in [0, 2, 4, 8]:
    rows.append((f"U={U} eps=0", [(round(w, 4), round(v, 4))
                                  for w, v in hubbard1_poles(0, U)]))
    rows.append((f"U={U} eps=2", [(round(w, 4), round(v, 4))
                                  for w, v in hubbard1_poles(2, U)]))
show("6. Hubbard-I pole positions/weights (float)", rows)

# 7. Configuration census, 4 sites: half filling sector by double occupancy.
census = config_census(4)
rows = []
for d in range(3):
    total = sum(c for (n, dd, sz), c in census.items() if n == 4 and dd == d)
    singlet = census.get((4, d, 0), 0)
    rows.append((f"D={d}", f"half-filled states={total}", f"Sz=0: {singlet}"))
rows.append(("all", f"4^4={sum(census.values())}",
             f"half-filled={sum(c for (n, d, sz), c in census.items() if n == 4)}"))
show("7. Product-state census, 4 sites", rows)

# 8. Band moments from closed walks vs atomic Hubbard M2.
rows = []
for m in range(0, 9, 2):
    rows.append((f"M{m}/t^{m}", f"C_64 walks={cycle_closed_walks(64, m)}",
                 f"C_4 walks={cycle_closed_walks(4, m)}"))
rows.append(("atomic M2 at half filling", "U^2/4",
             "equals band M2=2t^2 at U=2.828t"))
show("8. Non-interacting band moments (closed walks)", rows)

# 9. Hubbard dimer ground state vs U (float).
rows = []
for U in [0, 2, 4, 8, 16]:
    e, d = dimer_ground(U)
    rows.append((f"U={U}", f"E0={e:.4f}", f"D_total={d:.4f}",
                 f"singlet-triplet gap={-e:.4f}"))
show("9. Two-site Hubbard dimer, 2 electrons (float)", rows)

# 10. Damping: Lorentzian weight inside window, pole at 0 (float).
rows = []
for gamma in [0.05, 0.1, 0.25, 0.5, 1.0]:
    rows.append((f"Gamma={gamma}", f"W=1: {window_weight(0, 1, gamma):.4f}",
                 f"W=2: {window_weight(0, 2, gamma):.4f}",
                 f"peak pi*A={1 / gamma:.2f}"))
show("10. Damping tails: weight in [-W, W] (float)", rows)

# 11. Residue from self-energy slope; band narrowing factor Z.
rows = []
for a in [F(0), F(-1, 3), F(-1), F(-3), F(-9)]:
    rows.append((f"dSigma/dw={a}", f"Z={residue_from_slope(a)}",
                 f"mass enhancement 1/Z={1 / residue_from_slope(a)}"))
show("11. Quasiparticle residue from slope", rows)
