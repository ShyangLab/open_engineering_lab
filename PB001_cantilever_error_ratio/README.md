# PB001 | Cantilever Deflection and Cascade Error: A Parametric Study

**English** | [简体中文](./README.zh-CN.md)

- **Companion article (Chinese, Zhihu)**: [If the transfer ratio decreases, does the horizontal displacement at the column top decrease too?](https://zhuanlan.zhihu.com/p/2120251209512642190)
- **Theoretical basis**: Alexander H. Slocum, *FUNdaMENTALs of Design*, Topic 3 (pp. 3-11 to 3-13): the Abbe principle and a cascade-error example.

---

## 1. Key finding

Consider a uniform cantilever beam with a vertical point load $F = 10\text{ N}$ at its free end and a rigid column of height $h = 100\text{ mm}$ rigidly attached there ($E = 200\,000\text{ N/mm}^2$, $I = 4\,500\text{ mm}^4$). Within linear-elastic, small-deflection theory, doubling the beam length $L$ from `300 mm` to `600 mm` gives:

- vertical tip deflection $\delta_v \propto L^3$ increases **8×** (`0.10 -> 0.80 mm`);
- horizontal displacement of the column top $\delta_h \approx h\theta \propto L^2$ increases **4×** (`0.05 -> 0.20 mm`);
- error transfer ratio $r = \delta_h / \delta_v = 3h / (2L) \propto 1/L$ **halves** (`0.50 -> 0.25`).

**Design caution**: if the positioning accuracy of the column top is what matters, a falling error transfer ratio can suggest that a longer beam reduces horizontal error. It does not: $\delta_h$ grows with $L^2$. Always check the absolute displacement as well as the ratio.

![Loading and deformation of a cantilever beam with a rigid column at the free end](./figures/fig1_cantilever_schematic_en.png)

![Effect of beam length on absolute displacement and error transfer ratio](./figures/fig2_cantilever_trends_en.png)

---

## 2. Model

### 2.1 Configuration

A prismatic beam of length $L$ is clamped at one end. A vertical point load $F$ acts at the free end, where a rigid column of height $h$ is fixed perpendicular to the beam axis. The point of interest is the top of the column (for example a probe, tool, or reference surface). The schematic exaggerates the deformation and is not to scale.

### 2.2 Variables and units

All quantities use one consistent N-mm system.

| Symbol | Meaning | Unit | Baseline value |
|---|---|---|---|
| $F$ | Vertical point load at the beam tip | N | 10 |
| $E$ | Young's modulus | N/mm² (MPa) | 200 000 |
| $I$ | Second moment of area of the beam section | mm⁴ | 4 500 |
| $h$ | Height of the rigid column | mm | 100 |
| $L$ | Beam length | mm | 300, 450, 600 |
| $\theta$ | Tip rotation (slope at the beam tip) | rad | computed |
| $\delta_v$ | Vertical deflection at the beam tip | mm | computed |
| $\delta_h$ | Horizontal displacement at the column top | mm | computed |
| $r$ | Error transfer ratio $\delta_h/\delta_v$ | dimensionless | computed |

### 2.3 Assumptions

1. Linear-elastic, isotropic material; Euler–Bernoulli beam (shear deformation neglected).
2. Small deflection and small rotation, so the **small-angle approximation** $\sin\theta \approx \theta$ holds.
3. Uniform cross-section; $F$, $E$, $I$, $h > 0$ are constants.
4. The load acts exactly at the beam tip: no eccentricity and no additional moment.
5. The column is perfectly rigid, and the self-weights of beam and column are neglected.
6. Static loading only: no thermal, dynamic, or assembly errors.

### 2.4 Governing relations

For a cantilever with a tip point load, standard beam theory gives the tip rotation and vertical deflection:

$$\theta = \frac{F L^2}{2 E I}, \qquad \delta_v = \frac{F L^3}{3 E I}$$

The rigid column rotates with the beam tip. Under the small-angle approximation, its top moves horizontally by

$$\delta_h = h \sin\theta \approx h\theta = \frac{F h L^2}{2 E I}$$

Dividing the two displacements gives the error transfer ratio:

$$r = \frac{\delta_h}{\delta_v} = \frac{3h}{2L}$$

$r$ depends only on geometry ($h/L$) and not on $F$, $E$, or $I$. It describes how tip rotation, amplified by the column height (an Abbe-type offset), compares with the vertical deflection. It says nothing about how large either displacement is.

---

## 3. Baseline results (N-mm consistent units)

| Beam length $L$ (mm) | Tip rotation $\theta$ (rad) | Vertical deflection $\delta_v$ (mm) | Column-top horizontal displacement $\delta_h$ (mm) | Error transfer ratio $r$ (–) |
|---:|---:|---:|---:|---:|
| 300 | 0.000500 | 0.1000 | 0.0500 | 0.50 (1/2) |
| 450 | 0.001125 | 0.3375 | 0.1125 | ≈ 0.33 (1/3) |
| 600 | 0.002000 | 0.8000 | 0.2000 | 0.25 (1/4) |

---

## 4. Calculation method and verification

- **Method**: `cantilever_demo.py` evaluates the closed-form expressions in Section 2.4 for each beam length. `generate_figures.py` imports the same parameters and the same function (`cantilever_response`), so the figures and the table come from a single implementation.
- **Internal consistency check**: the script computes $r$ twice, once from the computed displacements ($\delta_h/\delta_v$) and once from the closed form $3h/(2L)$. The two columns agree to six decimal places for all three lengths.
- **Hand check at $L = 300$ mm**: $\theta = 10 \times 300^2 / (2 \times 200\,000 \times 4\,500) = 5.0\times10^{-4}$ rad, $\delta_v = 10 \times 300^3 / (3 \times 200\,000 \times 4\,500) = 0.100$ mm, $\delta_h = 100 \times 5.0\times10^{-4} = 0.050$ mm.
- **Scaling check**: from 300 to 600 mm the ratios 8 : 4 : 1/2 match the exponents $L^3$, $L^2$, $L^{-1}$.
- **Size of neglected second-order terms at the largest case ($L = 600$ mm, $\theta = 0.002$ rad)**:
  - small-angle error: $1 - \sin\theta/\theta \approx \theta^2/6 \approx 6.7\times10^{-7}$ (relative), i.e. far below the displayed precision;
  - additional vertical drop of the column top: $h(1-\cos\theta) \approx 2\times10^{-4}$ mm;
  - axial foreshortening of the bent beam: $(F/EI)^2 L^5/15 \approx 6.4\times10^{-4}$ mm, about 0.3 % of $\delta_h$ (it acts toward the clamp).

  All are negligible for the baseline parameters, which confirms that the small-deflection model is adequate here.

---

## 5. Engineering significance

- In precision machines, a functional point offset from a flexible structure (a probe or tool on a column, carried by a cantilevered arm) picks up the **tip rotation multiplied by the offset**. This is the Abbe effect in its simplest form.
- A dimensionless ratio such as $r$ helps show which error component dominates. It is **not** a design objective on its own. In this case, lengthening the beam lowers $r$ but increases $\delta_h$ in proportion to $L^2$.
- Design levers follow directly from $\delta_h = F h L^2 / (2EI)$: shorten the beam, reduce the column height (the Abbe offset), or increase the bending stiffness $EI$. Accuracy targets should be set on absolute displacements.

---

## 6. Limits of validity and disclaimer

- **Linear elasticity, small deflection, small rotation**: if deformation becomes large enough that $\sin\theta \approx \theta$ no longer holds, $\delta_h \approx h\theta$ is invalid and a geometrically nonlinear analysis is needed.
- **Uniform section, constant parameters, no eccentricity**: $F$, $E$, $I$, $h > 0$ are fixed; the additional moment from load eccentricity and the self-weight of the column are neglected.
- **Other simplifications**: Euler–Bernoulli beam (shear deformation neglected), perfectly rigid column, beam self-weight neglected, static loading only; thermal, dynamic, and assembly errors are not included.
- **Not measured**: all values come from an analytical model; they have not been validated by physical measurement.

---

## 7. Reproduction

### 7.1 Requirements

| Script | Purpose | Python | Third-party packages |
|---|---|---|---|
| `cantilever_demo.py` | Baseline numerical table | 3.6 or newer | none (standard library only) |
| `generate_figures.py` | Chinese and English figures (300 dpi) | 3.12 or newer* | `matplotlib`, `numpy` (pinned in `requirements.txt`) |

\* The plotting environment requires Python 3.12 or later. Of the versions pinned in `requirements.txt`, NumPy 2.6.0 requires Python ≥ 3.12 and Matplotlib 3.11.2 requires Python ≥ 3.11.

The numerical script was run on Windows with Python 3.6.8 and 3.12.10. Both produced the same three baseline results. The figures in this folder were generated on Windows with Python 3.12.10.

**Fonts**: English figures use DejaVu Sans, which ships with matplotlib. Chinese figures need a CJK font installed on the system (Windows: Microsoft YaHei; macOS: PingFang SC; Linux: Noto Sans CJK SC or WenQuanYi Micro Hei). The script picks the first one available. System fonts and rendering environments can affect glyphs, spacing, and label placement without changing the numerical results.

### 7.2 Commands

Run from the repository root:

```bash
cd PB001_cantilever_error_ratio

# 1. Baseline numbers (no installation needed)
python cantilever_demo.py

# 2. Figures
python -m pip install -r requirements.txt
python generate_figures.py              # Chinese and English (default)
python generate_figures.py --lang en    # English only
python generate_figures.py --lang zh    # Chinese only
```

Expected output of step 1:

```text
Fixed parameters: F=10.0 N, h=100.0 mm, E=200000 N/mm^2, I=4500 mm^4

  L (mm) |  theta (rad) |    dv (mm) |    dh (mm) |  r = dh/dv |    3h/(2L)
--------------------------------------------------------------------------
   300.0 |     0.000500 |     0.1000 |     0.0500 |   0.500000 |   0.500000
   450.0 |     0.001125 |     0.3375 |     0.1125 |   0.333333 |   0.333333
   600.0 |     0.002000 |     0.8000 |     0.2000 |   0.250000 |   0.250000
```

### 7.3 Output files

| File | Content |
|---|---|
| `figures/fig1_cantilever_schematic_en.png` | Schematic, English |
| `figures/fig2_cantilever_trends_en.png` | Parameter trends, English |
| `figures/fig1_cantilever_schematic.png` | Schematic, Chinese |
| `figures/fig2_cantilever_trends_zh.png` | Parameter trends, Chinese |

---

## 8. Counterexamples welcome (Issues)

If, in a real structure, the load is eccentric and produces an additional moment, or if you know other engineering cases where **a dimensionless indicator improves while absolute accuracy gets worse**, please open an Issue and share your parameters or counterexample.
