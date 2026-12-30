"""PB001: Parametric check of cantilever tip deflection and cascade error transfer ratio.

Model
-----
A prismatic (uniform) cantilever beam of length L is clamped at one end. A vertical
point load F acts at the free end, where a rigid vertical column of height h is
rigidly attached. Euler-Bernoulli beam theory gives, at the beam tip:

    tip rotation           theta   = F L^2 / (2 E I)          [rad]
    vertical deflection    delta_v = F L^3 / (3 E I)          [mm]

With the small-angle approximation (sin(theta) ~ theta), the horizontal
displacement of the column top is

    delta_h = h * theta                                         [mm]

and the error transfer ratio is

    r = delta_h / delta_v = 3 h / (2 L)                         [-]

Units
-----
Consistent N-mm system: F in N, L and h in mm, E in N/mm^2 (= MPa), I in mm^4.

Assumptions
-----------
Linear elastic material, small deflection and small rotation, uniform cross-section,
load applied exactly at the beam tip (no eccentric moment), self-weight neglected,
column perfectly rigid. Theoretical calculation only; no measured data.

Verification
------------
For every beam length the script evaluates r twice: from the computed
displacements (delta_h / delta_v) and from the closed-form expression 3h/(2L).
The two columns must agree.

Requirements
------------
Python 3.6 or newer, standard library only (no third-party packages).
generate_figures.py imports `F, E, I, h` and `cantilever_response` from this file,
so both scripts share one set of parameters and formulas.
"""

F = 10.0         # Applied vertical force at free end (N)
E = 200_000.0    # Elastic modulus (N/mm^2)
I = 4_500.0      # Second moment of area (mm^4)
h = 100.0        # Rigid column height (mm)

beam_lengths = [300.0, 450.0, 600.0]  # mm


def cantilever_response(L, F=F, E=E, I=I, h=h):
    """Return (theta, dv, dh, r) for beam length L.

    theta : tip rotation (rad)
    dv    : vertical tip deflection (mm)
    dh    : horizontal displacement of the column top, small-angle form h*theta (mm)
    r     : error transfer ratio dh/dv (dimensionless)

    Uses only arithmetic operators, so L may be a float or a NumPy array.
    """
    theta = F * L**2 / (2.0 * E * I)
    dv = F * L**3 / (3.0 * E * I)
    dh = h * theta
    r = dh / dv
    return theta, dv, dh, r


def main() -> None:
    if not beam_lengths:
        raise ValueError("beam_lengths must not be empty.")
    if F <= 0:
        raise ValueError("Applied force F must be positive (ratio undefined at F = 0).")

    print(
        f"Fixed parameters: F={F} N, h={h} mm, E={E:.0f} N/mm^2, I={I:.0f} mm^4\n"
    )
    print(f"{'L (mm)':>8} | {'theta (rad)':>12} | {'dv (mm)':>10} | {'dh (mm)':>10} | {'r = dh/dv':>10} | {'3h/(2L)':>10}")
    print("-" * 74)

    for L in beam_lengths:
        if L <= 0:
            raise ValueError(f"Beam length must be positive, got {L}.")
        theta, dv, dh, r_disp = cantilever_response(L)
        r_formula = 3.0 * h / (2.0 * L)  # independent closed-form check
        print(
            f"{L:8.1f} | {theta:12.6f} | {dv:10.4f} | {dh:10.4f} | {r_disp:10.6f} | {r_formula:10.6f}"
        )


if __name__ == "__main__":
    main()
