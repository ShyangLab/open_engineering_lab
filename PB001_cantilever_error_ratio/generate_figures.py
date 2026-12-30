"""Generate 300 dpi figures for PB001 in Chinese and/or English.

Both languages share one calculation (imported from cantilever_demo.py) and one
plotting routine per figure; only the text labels differ (see TEXT below).

Outputs (written to ./figures):

    language  schematic                          parameter trends
    zh        fig1_cantilever_schematic.png      fig2_cantilever_trends_zh.png
    en        fig1_cantilever_schematic_en.png   fig2_cantilever_trends_en.png

Usage (run from this directory):

    python generate_figures.py              # both languages (default)
    python generate_figures.py --lang en    # English only
    python generate_figures.py --lang zh    # Chinese only

Dependencies: see requirements.txt (matplotlib, numpy).
Fonts: English uses Matplotlib's bundled DejaVu Sans. Chinese requires a CJK
system font. Font selection and rendering can affect spacing across systems.
Symbols are written as Unicode (δ, θ, ³ ...) instead of mathtext to keep layout stable.
"""

import argparse
from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, FancyBboxPatch, Rectangle

# Single source of truth for parameters and formulas.
import cantilever_demo as model

OUT_DIR = Path(__file__).resolve().parent / "figures"

FONT_CANDIDATES = {
    "zh": [
        "Microsoft YaHei",      # Windows
        "PingFang SC",          # macOS
        "Hiragino Sans GB",     # macOS (older)
        "Noto Sans CJK SC",     # Linux
        "Source Han Sans SC",   # Linux / manual install
        "WenQuanYi Micro Hei",  # Linux
        "SimHei",               # Windows (fallback)
        "DejaVu Sans",          # Latin fallback (no CJK glyphs)
    ],
    "en": ["DejaVu Sans"],      # bundled with matplotlib
}

OUTPUT_NAMES = {
    "zh": ("fig1_cantilever_schematic.png", "fig2_cantilever_trends_zh.png"),
    "en": ("fig1_cantilever_schematic_en.png", "fig2_cantilever_trends_en.png"),
}

# ---------------------------------------------------------------------------
# Figure text. Keys are identical for both languages; values are display strings.
# ---------------------------------------------------------------------------
TEXT = {
    "zh": {
        # Figure 1: schematic
        "fig1_title": "悬臂梁自由端刚接立柱的受力与变形简图",
        "fixed_end": "固定端",
        "undeformed": "变形前（参考位置）",
        "deformed": "变形后（放大示意）",
        "load": "集中载荷 F",
        "beam_length": "悬臂梁长度 L",
        "column_height": "刚性立柱\n高度 h",
        "vertical_deflection": "竖向挠度 δv",
        "tip_rotation": "转角 θ",
        "horizontal_disp": "立柱顶端水平偏移 δh ≈ hθ",
        "model_box": [
            ("简化模型与核心公式", "title"),
            ("• 等截面悬臂梁，自由端刚接刚性立柱", "body"),
            ("• 线弹性、小变形、小转角，忽略偏心弯矩与自重", "body"),
            ("• δv = FL³/(3EI)，θ = FL²/(2EI)，δh ≈ hθ", "body"),
            ("• 误差传递比  r = δh/δv = 3h/(2L)", "body"),
        ],
        # Figure 2: parameter trends
        "fig2_title": "悬臂梁长度对绝对位移与误差传递比的影响",
        "fig2_subtitle": (
            "固定参数：F = {F} N，h = {h} mm，E = {E} N/mm²，I = {I} mm⁴"
            "（线弹性小变形理论模型，非实测数据）"
        ),
        "legend_dv": "梁端竖向挠度 δv（∝ L³）",
        "legend_dh": "立柱顶端水平偏移 δh（∝ L²）",
        "ylabel_disp": "位移量 (mm)",
        "legend_r": "误差传递比 r = δh / δv = 3h/(2L)（∝ 1/L）",
        "xlabel": "悬臂梁长度 L (mm)",
        "ylabel_r": "误差传递比 r (无量纲)",
        # Bold lines use half-width brackets: some CJK bold fonts pad full-width ones.
        "callout_disp": [
            ("梁长 ×{L} ({lengths} mm)", "title"),
            ("• 竖向挠度 δv ×{vertical_factor} ({dv} mm)", "body"),
            ("• 水平偏移 δh ×{horizontal_factor} ({dh} mm)", "emph"),
        ],
        "callout_r": [
            ("梁长 ×{L} ({lengths} mm)", "title"),
            ("• 传递比 r ×{ratio} ({r})", "emph"),
            ("• 仅看比值下降，易误判长梁更利于控偏", "body"),
        ],
    },
    "en": {
        # Figure 1: schematic
        "fig1_title": "Cantilever Beam with a Rigid Column at the Free End",
        "fixed_end": "Fixed\nend",
        "undeformed": "Undeformed (reference)",
        "deformed": "Deformed (exaggerated)",
        "load": "Tip load F",
        "beam_length": "Beam length L",
        "column_height": "Rigid column\nheight h",
        "vertical_deflection": "Vertical\ndeflection δv",
        "tip_rotation": "Tip rotation θ",
        "horizontal_disp": "Column-top horizontal\ndisplacement δh ≈ hθ",
        "model_box": [
            ("Simplified model and key relations", "title"),
            ("• Uniform cantilever, rigid column fixed at the free end", "body"),
            ("• Linear elastic, small deflection, small-angle approximation", "body"),
            ("• Load eccentricity and self-weight neglected", "body"),
            ("• δv = FL³/(3EI),  θ = FL²/(2EI),  δh ≈ hθ", "body"),
            ("• Error transfer ratio  r = δh/δv = 3h/(2L)", "body"),
        ],
        # Figure 2: parameter trends
        "fig2_title": "Effect of Beam Length on Absolute Displacement and Error Transfer Ratio",
        "fig2_subtitle": (
            "Fixed: F = {F} N, h = {h} mm, E = {E} N/mm², I = {I} mm⁴ "
            "(linear elastic, small deflection, no measured data)"
        ),
        "legend_dv": "Beam-tip vertical deflection δv (∝ L³)",
        "legend_dh": "Column-top horizontal displacement δh (∝ L²)",
        "ylabel_disp": "Displacement (mm)",
        "legend_r": "Error transfer ratio r = δh/δv = 3h/(2L) (∝ 1/L)",
        "xlabel": "Beam length L (mm)",
        "ylabel_r": "Error transfer ratio r (–)",
        "callout_disp": [
            ("Beam length ×{L} ({lengths} mm)", "title"),
            ("• Vertical deflection δv: ×{vertical_factor} ({dv} mm)", "body"),
            ("• Horizontal displacement δh: ×{horizontal_factor} ({dh} mm)", "emph"),
        ],
        "callout_r": [
            ("Beam length ×{L} ({lengths} mm)", "title"),
            ("• Transfer ratio r: ×{ratio} ({r})", "emph"),
            ("• A lower ratio does not mean a smaller δh;", "body"),
            ("  always check the absolute displacement", "body"),
        ],
    },
}

# Per-language layout fine-tuning (positions in data / axes-fraction coordinates).
LAYOUT = {
    "zh": {"model_box_xy": (0.35, 2.9), "model_box_fs": 9.5, "model_box_lp": 15, "callout_r_xy": (0.58, 0.74),
           "dh_label_fs": 11.5, "legend_fs": 10, "ylim_top": 3.65},
    "en": {"model_box_xy": (-1.45, 3.75), "model_box_fs": 8.6, "model_box_lp": 13.6, "callout_r_xy": (0.50, 0.74),
           "dh_label_fs": 11, "legend_fs": 9.2, "ylim_top": 4.0},
}


def styled_box(ax, x, y, lines, *, transform, fontsize, line_pts, facecolor, edgecolor,
               pad_pt=7.0, zorder=6):
    """Draw a multi-line text block with per-line style and a rounded background box.

    (x, y) is the top-left anchor of the first line in `transform` coordinates.
    `lines` is a list of (text, style_dict). Call after the final layout is fixed,
    because the box size is measured from the rendered text extents.
    """
    fig = ax.figure
    texts = []
    for i, (txt, style) in enumerate(lines):
        t = ax.annotate(
            txt,
            xy=(x, y),
            xycoords=transform,
            xytext=(0, -i * line_pts),
            textcoords="offset points",
            ha="left",
            va="top",
            fontsize=fontsize,
            zorder=zorder + 1,
            annotation_clip=False,
            **style,
        )
        texts.append(t)

    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    pad_px = pad_pt * fig.dpi / 72.0
    boxes = [t.get_window_extent(renderer) for t in texts]
    x0 = min(b.x0 for b in boxes) - pad_px
    y0 = min(b.y0 for b in boxes) - pad_px * 0.8
    x1 = max(b.x1 for b in boxes) + pad_px
    y1 = max(b.y1 for b in boxes) + pad_px * 0.8
    inv = ax.transAxes.inverted()
    (ax0, ay0), (ax1, ay1) = inv.transform([(x0, y0), (x1, y1)])
    patch = FancyBboxPatch(
        (ax0, ay0),
        ax1 - ax0,
        ay1 - ay0,
        boxstyle="round,pad=0,rounding_size=0.012",
        transform=ax.transAxes,
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=1.0,
        zorder=zorder,
        clip_on=False,
    )
    ax.add_patch(patch)
    return patch


def _styled(lines, styles):
    """Map (text, role) pairs to (text, matplotlib style dict) pairs."""
    return [(txt, styles[role]) for txt, role in lines]


def make_schematic(lang: str) -> Path:
    """Figure 1: loading and deformation schematic (not to scale)."""
    T, LY = TEXT[lang], LAYOUT[lang]
    fig, ax = plt.subplots(figsize=(8.8, 5.2), dpi=300)
    ax.set_aspect("equal")
    ax.axis("off")

    # Visual geometry (exaggerated deformation for clarity, not to scale)
    L = 6.0
    h = 2.6
    dv = 1.05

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
    ax.text(-0.85, 0.0, T["fixed_end"], ha="right", va="center", fontsize=11, color="#2d3748",
            fontweight="bold", multialignment="center")

    # 2. Undeformed beam and column (dashed gray)
    ax.plot([0, L], [0, 0], linestyle="--", color="#9aa5b1", linewidth=2.0, zorder=2, label=T["undeformed"])
    ax.plot([L, L], [0, h], linestyle="--", color="#9aa5b1", linewidth=2.0, zorder=2)
    ax.scatter([L, L], [0, h], color="#9aa5b1", s=26, zorder=3)

    # 3. Deformed beam (cubic cantilever deflection shape)
    x = np.linspace(0, L, 200)
    xi = x / L
    # y(x) = -dv * (3*xi^2 - xi^3) / 2, tip slope = -1.5 * dv / L
    y = -dv * (3 * xi**2 - xi**3) / 2.0
    tip_slope = -1.5 * dv / L
    theta_geom = np.arctan(-tip_slope)  # exact tangent angle at tip

    ax.plot(x, y, color="#1f5a99", linewidth=3.2, zorder=4, label=T["deformed"])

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
        xy=(tip_x, tip_y - 1.25),
        xytext=(tip_x, tip_y - 0.08),
        arrowprops=dict(arrowstyle="-|>", color="#c53030", lw=2.3, mutation_scale=16),
        zorder=6,
    )
    ax.text(tip_x + 0.18, tip_y - 0.8, T["load"], color="#c53030", fontsize=11.5, fontweight="bold", va="center")

    # 6. Dimension: beam length L
    dim_y = -1.55
    ax.plot([0, 0], [-1.6, dim_y - 0.12], color="#718096", lw=0.9, ls=":")
    ax.annotate(
        "",
        xy=(L, dim_y),
        xytext=(0, dim_y),
        arrowprops=dict(arrowstyle="<->", color="#4a5568", lw=1.3),
    )
    ax.text(L / 2, dim_y - 0.22, T["beam_length"], ha="center", va="top", fontsize=11, color="#2d3748")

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
    ax.text(dim_x_h - 0.15, 0.8, T["column_height"], ha="right", va="center", fontsize=10.5, color="#2d3748")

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
    ax.text(dv_x + 0.15, -dv / 2, T["vertical_deflection"], color="#b45309", fontsize=11, fontweight="bold",
            va="center")

    # 9. Tip rotation angle theta (between horizontal line and tangent at tip)
    ax.plot([tip_x, tip_x + 1.55], [tip_y, tip_y], color="#718096", lw=1.0, ls="--", zorder=3)
    tan_len = 1.55
    ax.plot(
        [tip_x, tip_x + tan_len * np.cos(theta_geom)],
        [tip_y, tip_y - tan_len * np.sin(theta_geom)],
        color="#2b6cb0",
        lw=1.2,
        ls="--",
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
    ax.text(tip_x + 1.65, tip_y - 0.2, T["tip_rotation"], color="#1f5a99", fontsize=10.5, fontweight="bold",
            va="center")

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
        T["horizontal_disp"],
        color="#c53030",
        fontsize=LY["dh_label_fs"],
        fontweight="bold",
        ha="center",
        va="bottom",
        multialignment="center",
    )

    ax.legend(loc="lower left", bbox_to_anchor=(-0.02, -0.04), frameon=False, fontsize=LY["legend_fs"], ncol=2)
    ax.set_xlim(-1.6, 8.6)
    ax.set_ylim(-2.75, LY["ylim_top"])
    fig.suptitle(T["fig1_title"], fontsize=13.5, fontweight="bold", color="#1a202c", y=0.97)
    fig.tight_layout(rect=[0, 0.0, 1, 0.94])

    # 11. Model & formula box (drawn after layout is fixed)
    styles = {"title": {"color": "#1a202c", "fontweight": "bold"}, "body": {"color": "#1a202c"}}
    bx, by = LY["model_box_xy"]
    styled_box(
        ax,
        bx,
        by,
        _styled(T["model_box"], styles),
        transform="data",
        fontsize=LY["model_box_fs"],
        line_pts=LY["model_box_lp"],
        facecolor="#f7fafc",
        edgecolor="#cbd5e0",
    )

    out_path = OUT_DIR / OUTPUT_NAMES[lang][0]
    fig.savefig(out_path, dpi=300, facecolor="white")
    plt.close(fig)
    return out_path


def trend_data():
    """Use the demo lengths as markers and include them in the plotted range."""
    marks = np.sort(np.asarray(model.beam_lengths, dtype=float))
    lengths = np.union1d(np.linspace(marks[0] / 2, marks[-1], 46), marks)
    _, dv, dh, ratio = model.cantilever_response(
        lengths, F=model.F, E=model.E, I=model.I, h=model.h
    )
    return lengths, marks, dv, dh, ratio


def make_trends(lang: str, data) -> Path:
    """Figure 2: absolute displacements and error transfer ratio versus beam length."""
    T, LY = TEXT[lang], LAYOUT[lang]
    L_vals, marks, dv_vals, dh_vals, r_vals = data
    indices = np.searchsorted(L_vals, marks)
    m_dv, m_dh, m_r = dv_vals[indices], dh_vals[indices], r_vals[indices]

    def endpoints(values):
        return f"{values[0]:.5g} → {values[-1]:.5g}"

    def factor(values):
        return f"{values[-1] / values[0]:.5g}"

    values = dict(
        F=f"{model.F:g}", h=f"{model.h:g}",
        E=f"{model.E:,g}".replace(",", " "), I=f"{model.I:,g}".replace(",", " "),
        lengths=endpoints(marks), L=factor(marks),
        dv=endpoints(m_dv), vertical_factor=factor(m_dv), dh=endpoints(m_dh), horizontal_factor=factor(m_dh),
        r=endpoints(m_r), ratio=factor(m_r),
    )

    def callout(key):
        return [(text.format(**values), style) for text, style in T[key]]

    fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(8.6, 6.8), dpi=300)
    fig.subplots_adjust(left=0.09, right=0.97, bottom=0.085, top=0.895, hspace=0.12)

    # Top subplot: absolute displacements
    ax1.plot(L_vals, dv_vals, color="#1f5a99", lw=2.4, label=T["legend_dv"])
    ax1.plot(L_vals, dh_vals, color="#e06c20", lw=2.4, label=T["legend_dh"])
    ax1.scatter(marks, m_dv, color="#1f5a99", s=48, zorder=5, edgecolor="white", linewidth=0.8)
    ax1.scatter(marks, m_dh, color="#e06c20", s=48, zorder=5, edgecolor="white", linewidth=0.8)

    # Value labels on key points (dv above, dh below)
    for x0, y0 in zip(marks, m_dv):
        dx, dy = (-28, 5) if x0 == marks[-1] else (0, 7)
        ax1.annotate(
            f"{y0:.5g} mm",
            xy=(x0, y0),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=9.2,
            color="#1f5a99",
            fontweight="bold",
            ha="center",
            va="bottom",
        )
    for x0, y0 in zip(marks, m_dh):
        dx, dy = (-18, -7) if x0 == marks[-1] else (8, -7)
        ax1.annotate(
            f"{y0:.5g} mm",
            xy=(x0, y0),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=9.2,
            color="#c05621",
            fontweight="bold",
            ha="center",
            va="top",
        )

    ax1.set_ylabel(T["ylabel_disp"], fontsize=11, color="#1a202c", fontweight="bold")
    peak = max(dv_vals.max(), dh_vals.max())
    ax1.set_ylim(-0.125 * peak, 1.19 * peak)
    ax1.grid(True, linestyle="--", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.95, fontsize=LY["legend_fs"])
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Bottom subplot: error transfer ratio
    ax2.plot(L_vals, r_vals, color="#1b7f79", lw=2.4, label=T["legend_r"])
    ax2.scatter(marks, m_r, color="#1b7f79", s=48, zorder=5, edgecolor="white", linewidth=0.8)

    for x0, y0 in zip(marks, m_r):
        dx, dy = (-14, 7) if x0 == marks[-1] else (10, 7)
        fraction = Fraction(float(y0)).limit_denominator(16)
        lbl = f"{y0:.4g}"
        if np.isclose(float(fraction), y0, atol=0, rtol=1e-12):
            lbl += f" ({fraction})"
        ax2.annotate(
            lbl,
            xy=(x0, y0),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=9.2,
            color="#155e5a",
            fontweight="bold",
            ha="center",
            va="bottom",
        )

    ax2.set_xlabel(T["xlabel"], fontsize=11, color="#1a202c", fontweight="bold")
    ax2.set_ylabel(T["ylabel_r"], fontsize=11, color="#1a202c", fontweight="bold")
    span = np.ptp(L_vals)
    ax2.set_xlim(L_vals[0] - 0.025 * span, L_vals[-1] + 0.045 * span)
    ax2.set_ylim(0.72 * r_vals.min(), 1.08 * r_vals.max())
    ax2.grid(True, linestyle="--", alpha=0.45)
    ax2.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.95, fontsize=LY["legend_fs"])
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    for xv in (marks[0], marks[-1]):
        ax1.axvline(xv, color="#a0aec0", linestyle=":", linewidth=1.0, zorder=1)
        ax2.axvline(xv, color="#a0aec0", linestyle=":", linewidth=1.0, zorder=1)

    fig.suptitle(T["fig2_title"], fontsize=13.5, fontweight="bold", color="#1a202c", y=0.975)
    fig.text(0.5, 0.93, T["fig2_subtitle"].format(**values), ha="center", fontsize=9.5 if lang == "zh" else 8.8, color="#4a5568")

    # Callout boxes (drawn after layout is fixed)
    styled_box(
        ax1,
        0.03,
        0.64,
        _styled(callout("callout_disp"), {
            "title": {"color": "#9c4221", "fontweight": "bold"},
            "body": {"color": "#1a202c"},
            "emph": {"color": "#c05621", "fontweight": "bold"},
        }),
        transform="axes fraction",
        fontsize=9.5 if lang == "zh" else 9.0,
        line_pts=14,
        facecolor="#fffaf0",
        edgecolor="#ed8936",
    )
    cx, cy = LY["callout_r_xy"]
    styled_box(
        ax2,
        cx,
        cy,
        _styled(callout("callout_r"), {
            "title": {"color": "#22543d", "fontweight": "bold"},
            "body": {"color": "#1a202c"},
            "emph": {"color": "#276749", "fontweight": "bold"},
        }),
        transform="axes fraction",
        fontsize=9.5 if lang == "zh" else 9.0,
        line_pts=14,
        facecolor="#f0fff4",
        edgecolor="#38a169",
    )

    out_path = OUT_DIR / OUTPUT_NAMES[lang][1]
    fig.savefig(out_path, dpi=300, facecolor="white")
    plt.close(fig)
    return out_path


def generate(lang: str, data=None) -> list:
    """Generate both figures for one language and return their paths."""
    rc = {"font.family": "sans-serif", "font.sans-serif": FONT_CANDIDATES[lang], "axes.unicode_minus": False}
    with plt.rc_context(rc):
        return [make_schematic(lang), make_trends(lang, trend_data() if data is None else data)]


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate PB001 figures.")
    parser.add_argument("--lang", choices=["zh", "en", "all"], default="all",
                        help="figure language (default: all)")
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    langs = ["zh", "en"] if args.lang == "all" else [args.lang]
    data = trend_data()
    for lang in langs:
        for p in generate(lang, data):
            print(f"Generated: {p.relative_to(OUT_DIR.parent)}")


if __name__ == "__main__":
    main()
