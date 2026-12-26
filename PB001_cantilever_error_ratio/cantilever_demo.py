"""PB001: Parametric check of cantilever beam deflection and cascade error transfer ratio.

Consistent units: N, mm (E in N/mm^2 = MPa, I in mm^4, theta in rad).
Model assumptions: linear elastic, small deflection/angle, uniform cross-section,
vertical point load F at free end, rigid vertical column of height h, ignoring
eccentric load moment and self-weight. Theoretical calculation only (no test data).
"""

F = 10.0         # Applied vertical force at free end (N)
E = 200_000.0    # Elastic modulus (N/mm^2)
I = 4_500.0      # Second moment of area (mm^4)
h = 100.0        # Rigid column height (mm)

beam_lengths = [300.0, 450.0, 600.0]  # mm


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
        theta = F * L**2 / (2.0 * E * I)
        dv = F * L**3 / (3.0 * E * I)
        dh = h * theta
        r_disp = dh / dv
        r_formula = 3.0 * h / (2.0 * L)
        print(
            f"{L:8.1f} | {theta:12.6f} | {dv:10.4f} | {dh:10.4f} | {r_disp:10.6f} | {r_formula:10.6f}"
        )


if __name__ == "__main__":
    main()
