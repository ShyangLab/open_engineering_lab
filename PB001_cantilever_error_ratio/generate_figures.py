"""Generate publication-grade 300 dpi figures for PB001 (Zhihu / Open Lab).

Outputs:
- fig1_cantilever_schematic.png: Cantilever beam + rigid column schematic (Chinese + symbols)
- fig2_cantilever_trends_zh.png: Dual-subplot parameter trend chart (Chinese, 300 dpi)

Source model: Project 001 (0_SyncRoot/03_projects/工程研究与编程/001_悬臂梁变形与级联误差的参数化分析)
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, FancyArrowPatch, Rectangle

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT_DIR = Path(__file__).resolve().parent / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def make_schematic() -> Path:
    fig, ax = plt.subplots(figsize=(8.8, 5.2), dpi=300)
    ax.set_aspect("equal")
    ax.axis("off")

    # Visual geometry (exaggerated deformation for clarity)
    L = 6.0
    h = 2.6
    dv = 1.05
    theta = 0.24  # visual tip rotation in radians (~13.7 deg)

    # 1. Fixed wall on the left
    wall_w = 0.55
    wall = Rectangle(
        (-wall_w, -1.6),
        wall_w,
        3.2,
        facecolor="#e8edf2",
        edgecolor="#4a5568",
        linewidth=1.5,
        hatch="///",
        zorder=1,
    )
    ax.add_patch(wall)
    ax.plot([0, 0], [-1.6, 1.6], color="#2d3748", linewidth=2.4, zorder=3)
    ax.text(-0.85, 0.0, "固定端", ha="right", va="center", fontsize=11, color="#2d3748", fontweight="bold")

    # 2. Undeformed beam and column (dashed gray)
    ax.plot([0, L], [0, 0], linestyle="--", color="#9aa5b1", linewidth=2.0, zorder=2, label="变形前（参考位置）")
    ax.plot([L, L], [0, h], linestyle="--", color="#9aa5b1", linewidth=2.0, zorder=2)
    ax.scatter([L, L], [0, h], color="#9aa5b1", s=26, zorder=3)

    # 3. Deformed beam (cubic cantilever deflection shape)
    x = np.linspace(0, L, 200)
    xi = x / L
    # y(x) = -dv * (3*xi^2 - xi^3) / 2, tip slope = -1.5 * dv / L
    # Scale slope slightly to match visual theta nicely
    y = -dv * (3 * xi**2 - xi**3) / 2.0
    tip_slope = -1.5 * dv / L
    theta_geom = np.arctan(-tip_slope)  # exact tangent angle at tip

    ax.plot(x, y, color="#1f5a99", linewidth=3.2, zorder=4, label="变形后（放大示意）")

    # 4. Deformed rigid column (perpendicular to deformed beam tip)
    tip_x, tip_y = L, -dv
    top_x = tip_x + h * np.sin(theta_geom)
    top_y = tip_y + h * np.cos(theta_geom)
    ax.plot([tip_x, top_x], [tip_y, top_y], color="#1f5a99", linewidth=3.2, zorder=4)
    ax.scatter([tip_x, top_x], [tip_y, top_y], color="#1f5a99", s=42, zorder=5)

    # Right-angle symbol at deformed rigid joint
    r_sz = 0.28
    u_beam = np.array([-np.cos(theta_geom), np.sin(theta_geom)])
    u_col = np.array([np.sin(theta_geom), np.cos(theta_geom)])
    p1 = np.array([tip_x, tip_y]) + r_sz * u_beam
    p2 = p1 + r_sz * u_col
    p3 = np.array([tip_x, tip_y]) + r_sz * u_col
    ax.plot([p1[0], p2[0], p3[0]], [p1[1], p2[1], p3[1]], color="#1f5a99", linewidth=1.2, zorder=4)

    # 5. External vertical load F at free end
    ax.annotate(
        "",
        xy=(tip_x, tip_y - 0.08),
        xytext=(tip_x, tip_y - 1.15),
        arrowprops=dict(arrowstyle="<-", color="#c53030", lw=2.3, mutation_scale=16),
        zorder=6,
    )
    ax.text(tip_x + 0.16, tip_y - 0.72, "集中载荷 $F$", color="#c53030", fontsize=11.5, fontweight="bold", va="center")

    # 6. Dimension: beam length L
    dim_y = -1.55
    ax.plot([0, 0], [-1.6, dim_y - 0.12], color="#718096", lw=0.9, ls=":")
    ax.plot([L, L], [-dv, dim_y - 0.12], color="#718096", lw=0.9, ls=":")
    ax.annotate(
        "",
        xy=(L, dim_y),
        xytext=(0, dim_y),
        arrowprops=dict(arrowstyle="<->", color="#4a5568", lw=1.3),
    )
    ax.text(L / 2, dim_y - 0.25, "悬臂梁长度 $L$", ha="center", va="top", fontsize=11, color="#2d3748")

    # 7. Dimension: column height h
    dim_x_h = L - 0.55
    ax.plot([dim_x_h - 0.08, L], [0, 0], color="#718096", lw=0.9, ls=":")
    ax.plot([dim_x_h - 0.08, L], [h, h], color="#718096", lw=0.9, ls=":")
    ax.annotate(
        "",
        xy=(dim_x_h, h),
        xytext=(dim_x_h, 0),
        arrowprops=dict(arrowstyle="<->", color="#4a5568", lw=1.3),
    )
    ax.text(dim_x_h - 0.15, h / 2, "刚性立柱\n高度 $h$", ha="right", va="center", fontsize=10.5, color="#2d3748")

    # 8. Vertical deflection dv
    dv_x = L + 0.45
    ax.plot([L, dv_x + 0.1], [0, 0], color="#d97706", lw=0.9, ls=":")
    ax.plot([L, dv_x + 0.1], [-dv, -dv], color="#d97706", lw=0.9, ls=":")
    ax.annotate(
        "",
        xy=(dv_x, -dv),
        xytext=(dv_x, 0),
        arrowprops=dict(arrowstyle="<->", color="#d97706", lw=1.8),
        zorder=6,
    )
    ax.text(dv_x + 0.15, -dv / 2, "竖向挠度 $\\delta_v$", color="#b45309", fontsize=11, fontweight="bold", va="center")

    # 9. Tip rotation angle theta (between horizontal line and tangent at tip)
    ax.plot([tip_x, tip_x + 1.55], [tip_y, tip_y], color="#718096", lw=1.0, ls="--", zorder=3)
    tan_len = 1.55
    ax.plot(
        [tip_x, tip_x + tan_len * np.cos(theta_geom)],
        [tip_y, tip_y - tan_len * np.sin(theta_geom)],
        color="#2b6cb0",
        lw=1.2,
        ls="-.",
        zorder=3,
    )
    arc = Arc(
        (tip_x, tip_y),
        width=2.1,
        height=2.1,
        angle=0,
        theta1=-np.degrees(theta_geom),
        theta2=0,
        color="#2b6cb0",
        lw=1.5,
        zorder=5,
    )
    ax.add_patch(arc)
    ax.text(tip_x + 1.22, tip_y - 0.24, "转角 $\\theta$", color="#1f5a99", fontsize=10.5, fontweight="bold", va="center")

    # 10. Horizontal displacement dh at column top
    dh_y = h + 0.35
    ax.plot([L, L], [h, dh_y + 0.12], color="#c53030", lw=1.0, ls=":")
    ax.plot([top_x, top_x], [top_y, dh_y + 0.12], color="#c53030", lw=1.0, ls=":")
    ax.annotate(
        "",
        xy=(top_x, dh_y),
        xytext=(L, dh_y),
        arrowprops=dict(arrowstyle="<->", color="#c53030", lw=2.0),
        zorder=6,
    )
    ax.text(
        (L + top_x) / 2,
        dh_y + 0.18,
        "立柱顶端水平偏移 $\\delta_h \\approx h\\theta$",
        color="#c53030",
        fontsize=11.5,
        fontweight="bold",
        ha="center",
        va="bottom",
    )

    # 11. Model & formula box
    info_text = (
        "简化模型与核心关系\n"
        "• 等截面悬臂梁，自由端刚接刚性立柱\n"
        "• 线弹性、小变形、小转角，忽略偏心弯矩与自重\n"
        "• $\\delta_v = \\dfrac{FL^3}{3EI}$， $\\theta = \\dfrac{FL^2}{2EI}$， $\\delta_h \\approx h\\theta$\n"
        "• 误差传递比 $r = \\dfrac{\\delta_h}{\\delta_v} = \\dfrac{3h}{2L}$"
    )
    ax.text(
        0.15,
        2.95,
        info_text,
        ha="left",
        va="top",
        fontsize=9.5,
        color="#1a202c",
        linespacing=1.45,
        bbox=dict(boxstyle="round,pad=0.55", facecolor="#f7fafc", edgecolor="#cbd5e0", lw=1.1),
        zorder=6,
    )

    ax.legend(loc="lower left", bbox_to_anchor=(0.01, -0.02), frameon=False, fontsize=9.8, ncol=2)
    ax.set_xlim(-1.6, 8.6)
    ax.set_ylim(-2.35, 3.65)
    fig.suptitle("悬臂梁自由端刚接立柱的受力与变形简图", fontsize=13.5, fontweight="bold", color="#1a202c", y=0.97)
    fig.tight_layout(rect=[0, 0.02, 1, 0.94])

    out_path = OUT_DIR / "fig1_cantilever_schematic.png"
    fig.savefig(out_path, dpi=300, facecolor="white")
    plt.close(fig)
    return out_path


def make_trends_zh() -> Path:
    F = 10.0          # N
    E = 200_000.0     # N/mm^2 (MPa)
    I = 4_500.0       # mm^4
    h = 100.0         # mm

    L_vals = np.arange(150, 601, 10, dtype=float)
    theta_vals = F * L_vals**2 / (2.0 * E * I)
    dv_vals = F * L_vals**3 / (3.0 * E * I)
    dh_vals = h * theta_vals
    r_vals = dh_vals / dv_vals

    marks = np.array([300.0, 450.0, 600.0])
    m_theta = F * marks**2 / (2.0 * E * I)
    m_dv = F * marks**3 / (3.0 * E * I)
    m_dh = h * m_theta
    m_r = m_dh / m_dv

    fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(8.6, 6.8), dpi=300)

    # Top subplot: absolute displacements
    ax1.plot(L_vals, dv_vals, color="#1f5a99", lw=2.4, label="梁端竖向挠度 $\\delta_v$ ($\\propto L^3$)")
    ax1.plot(L_vals, dh_vals, color="#e06c20", lw=2.4, label="立柱顶端水平偏移 $\\delta_h$ ($\\propto L^2$)")
    ax1.scatter(marks, m_dv, color="#1f5a99", s=48, zorder=5, edgecolor="white", linewidth=0.8)
    ax1.scatter(marks, m_dh, color="#e06c20", s=48, zorder=5, edgecolor="white", linewidth=0.8)

    # Value labels on key points (dv)
    dv_offsets = [(0, 10), (-14, 11), (-28, 7)]
    for x0, y0, (dx, dy) in zip(marks, m_dv, dv_offsets):
        ax1.annotate(
            f"{y0:.4g} mm",
            xy=(x0, y0),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=9.2,
            color="#1f5a99",
            fontweight="bold",
            ha="center",
        )

    # Value labels on key points (dh)
    dh_offsets = [(6, -16), (6, -16), (-18, -17)]
    for x0, y0, (dx, dy) in zip(marks, m_dh, dh_offsets):
        ax1.annotate(
            f"{y0:.4g} mm",
            xy=(x0, y0),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=9.2,
            color="#c05621",
            fontweight="bold",
            ha="center",
        )

    # Callout box for top subplot
    ax1.text(
        0.025,
        0.64,
        "梁长翻倍（300 → 600 mm）：\n• 竖向挠度 $\\delta_v$ 增至 8 倍（0.10 → 0.80 mm）\n• 水平偏移 $\\delta_h$ 增至 4 倍（0.05 → 0.20 mm）",
        transform=ax1.transAxes,
        fontsize=9.5,
        color="#1a202c",
        linespacing=1.4,
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#fffaf0", edgecolor="#ed8936", lw=1.0),
    )

    ax1.set_ylabel("位移量 (mm)", fontsize=11, color="#1a202c")
    ax1.set_ylim(-0.04, 0.92)
    ax1.grid(True, linestyle="--", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.9, fontsize=10)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Bottom subplot: error transfer ratio
    ax2.plot(L_vals, r_vals, color="#1b7f79", lw=2.4, label="误差传递比 $r = \\delta_h / \\delta_v = 3h / (2L)$ ($\\propto 1/L$)")
    ax2.scatter(marks, m_r, color="#1b7f79", s=48, zorder=5, edgecolor="white", linewidth=0.8)

    r_labels = ["0.50 (1/2)", "0.33 (1/3)", "0.25 (1/4)"]
    r_offsets = [(12, 10), (10, 10), (-14, 11)]
    for x0, y0, lbl, (dx, dy) in zip(marks, m_r, r_labels, r_offsets):
        ax2.annotate(
            lbl,
            xy=(x0, y0),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=9.2,
            color="#155e5a",
            fontweight="bold",
            ha="center",
        )

    ax2.text(
        0.52,
        0.58,
        "梁长翻倍（300 → 600 mm）：\n• 传递比 $r$ 反而降至 1/2（0.50 → 0.25）\n• 仅看比值下降，容易误判长梁更利于控偏",
        transform=ax2.transAxes,
        fontsize=9.5,
        color="#1a202c",
        linespacing=1.4,
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#f0fff4", edgecolor="#38a169", lw=1.0),
    )

    ax2.set_xlabel("悬臂梁长度 $L$ (mm)", fontsize=11, color="#1a202c")
    ax2.set_ylabel("误差传递比 $r$（无量纲）", fontsize=11, color="#1a202c")
    ax2.set_xlim(140, 620)
    ax2.set_ylim(0.18, 1.08)
    ax2.grid(True, linestyle="--", alpha=0.45)
    ax2.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.9, fontsize=10)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    # Vertical guide lines at 300 and 600 mm
    for xv in [300, 600]:
        ax1.axvline(xv, color="#a0aec0", linestyle=":", linewidth=1.0, zorder=1)
        ax2.axvline(xv, color="#a0aec0", linestyle=":", linewidth=1.0, zorder=1)

    fig.suptitle(
        "悬臂梁长度对绝对位移与误差传递比的影响",
        fontsize=13.5,
        fontweight="bold",
        color="#1a202c",
        y=0.975,
    )
    fig.text(
        0.5,
        0.928,
        "固定参数：F = 10 N，h = 100 mm，E = 200 000 N/mm²，I = 4 500 mm⁴（线弹性小变形理论模型，非实测数据）",
        ha="center",
        fontsize=9.5,
        color="#4a5568",
    )

    fig.tight_layout(rect=[0, 0, 1, 0.91])
    out_path = OUT_DIR / "fig2_cantilever_trends_zh.png"
    fig.savefig(out_path, dpi=300, facecolor="white")
    plt.close(fig)
    return out_path


if __name__ == "__main__":
    p1 = make_schematic()
    p2 = make_trends_zh()
    print(f"Generated: {p1}")
    print(f"Generated: {p2}")
