# PB001｜悬臂梁变形与级联误差的参数化分析

[English](./README.md) | **简体中文**

- **配套知乎专栏文章**：[传递比变小了，立柱顶端的水平偏移也会变小吗？](https://zhuanlan.zhihu.com/p/2120251209512642190)
- **理论出处**：Alexander H. Slocum, *FUNdaMENTALs of Design*, Topic 3（pp. 3-11 to 3-13）Abbe 原理与级联误差案例。

---

## 一、核心结论

在等截面悬臂梁（自由端受竖直集中载荷 $F = 10\text{ N}$，端部刚接刚性立柱 $h = 100\text{ mm}$，$E = 200\,000\text{ N/mm}^2$，$I = 4\,500\text{ mm}^4$）的线弹性小变形模型下，梁长 $L$ 从 `300 mm` 翻倍至 `600 mm` 时：

- 竖向挠度 $\delta_v \propto L^3$ 增至 **8 倍**（`0.10 -> 0.80 mm`）；
- 立柱顶端水平偏移 $\delta_h \approx h\theta \propto L^2$ 增至 **4 倍**（`0.05 -> 0.20 mm`）；
- 误差传递比 $r = \delta_h / \delta_v = 3h / (2L) \propto 1/L$ 反而降至 **1/2**（`0.50 -> 0.25`）。

**设计警示**：若关心立柱顶端的绝对位置精度，只看误差传递比下降会误以为加长梁能减小水平偏移，必须同时核查绝对位移。

![悬臂梁自由端刚接立柱的受力与变形简图](./figures/fig1_cantilever_schematic.png)

![悬臂梁长度对绝对位移与误差传递比的影响](./figures/fig2_cantilever_trends_zh.png)

---

## 二、模型说明

### 1. 结构与变量（N-mm 一致单位制）

等截面梁一端固定，自由端受竖直集中载荷 $F$，并刚接一根垂直于梁轴线、高度为 $h$ 的刚性立柱。关注点为立柱顶端（如测头、刀具或基准面）。简图中的变形经过放大，不按比例。

| 符号 | 含义 | 单位 | 基准取值 |
|---|---|---|---|
| $F$ | 梁端竖直集中载荷 | N | 10 |
| $E$ | 弹性模量 | N/mm²（MPa） | 200 000 |
| $I$ | 截面惯性矩 | mm⁴ | 4 500 |
| $h$ | 刚性立柱高度 | mm | 100 |
| $L$ | 悬臂梁长度 | mm | 300、450、600 |
| $\theta$ | 梁端转角 | rad | 计算值 |
| $\delta_v$ | 梁端竖向挠度 | mm | 计算值 |
| $\delta_h$ | 立柱顶端水平偏移 | mm | 计算值 |
| $r$ | 误差传递比 $\delta_h/\delta_v$ | 无量纲 | 计算值 |

### 2. 基本关系

$$\theta = \frac{F L^2}{2 E I}, \qquad \delta_v = \frac{F L^3}{3 E I}$$

$$\delta_h = h \sin\theta \approx h\theta = \frac{F h L^2}{2 E I}, \qquad r = \frac{\delta_h}{\delta_v} = \frac{3h}{2L}$$

$r$ 只取决于几何比例 $h/L$，与 $F$、$E$、$I$ 无关。它反映的是"转角经立柱高度（Abbe 偏置）放大后"与竖向挠度的相对大小，不反映任何一项位移的绝对大小。模型假设见第六节。

---

## 三、基准数值表（N-mm 一致单位制）

| 梁长 $L$ (mm) | 梁端转角 $\theta$ (rad) | 竖向挠度 $\delta_v$ (mm) | 顶端水平偏移 $\delta_h$ (mm) | 误差传递比 $r$（无量纲） |
|---:|---:|---:|---:|---:|
| 300 | 0.000500 | 0.1000 | 0.0500 | 0.50 (1/2) |
| 450 | 0.001125 | 0.3375 | 0.1125 | ≈ 0.33 (1/3) |
| 600 | 0.002000 | 0.8000 | 0.2000 | 0.25 (1/4) |

---

## 四、计算方法与验证

- **计算方法**：`cantilever_demo.py` 按上述解析式逐一计算各梁长；`generate_figures.py` 直接导入同一组参数和同一个计算函数（`cantilever_response`），图表与数值表来自同一套实现。
- **内部一致性校核**：脚本对 $r$ 计算两次——由位移结果 $\delta_h/\delta_v$ 求得，以及由闭式解 $3h/(2L)$ 求得——三组梁长下两列结果在六位小数内一致。
- **手算校核（$L = 300$ mm）**：$\theta = 10 \times 300^2 / (2 \times 200\,000 \times 4\,500) = 5.0\times10^{-4}$ rad，$\delta_v = 0.100$ mm，$\delta_h = 100 \times 5.0\times10^{-4} = 0.050$ mm。
- **比例关系校核**：300 → 600 mm 时 8 : 4 : 1/2 的变化分别对应 $L^3$、$L^2$、$L^{-1}$。
- **被忽略的二阶项（最大工况 $L = 600$ mm，$\theta = 0.002$ rad）**：
  - 小角近似误差 $1 - \sin\theta/\theta \approx \theta^2/6 \approx 6.7\times10^{-7}$（相对值），远低于表中显示精度；
  - 立柱顶端附加竖向下沉 $h(1-\cos\theta) \approx 2\times10^{-4}$ mm；
  - 梁弯曲引起的轴向缩短 $(F/EI)^2 L^5/15 \approx 6.4\times10^{-4}$ mm，约为 $\delta_h$ 的 0.3%（方向指向固定端）。

  以上各项在基准参数下均可忽略，说明小变形模型在本算例中适用。

---

## 五、工程意义

- 精密设备中，偏离柔性结构的功能点（如悬臂横梁上立柱顶端的测头或刀具）会承受"**梁端转角 × 偏置距离**"的误差，这是 Abbe 效应最简单的形式。
- 误差传递比这类无量纲指标可用来判断哪一项误差占主导，但**不能单独作为设计目标**：本例中加长梁会降低 $r$，同时使 $\delta_h$ 按 $L^2$ 增大。
- 由 $\delta_h = F h L^2 / (2EI)$ 可直接得到改进方向：缩短梁长、降低立柱高度（Abbe 偏置）或提高抗弯刚度 $EI$。精度指标应以绝对位移来设定。

---

## 六、适用边界与免责声明

- **线弹性、小变形与小转角假设**：若变形过大导致 $\sin\theta \approx \theta$ 不再成立，则 $\delta_h \approx h\theta$ 失效；
- **等截面定参且忽略偏心**：要求 $F, E, I, h > 0$ 固定不变，忽略载荷偏心附加弯矩与立柱自重；
- **其他简化**：采用 Euler–Bernoulli 梁理论（忽略剪切变形），立柱视为绝对刚性，忽略梁自重，仅考虑静载，不含热误差、动态及装配误差；
- **非实物实测**：全部数值来自理论解析模型计算，尚无实物测量验证。

---

## 七、快速复现

### 1. 环境要求

| 脚本 | 用途 | Python 版本 | 第三方依赖 |
|---|---|---|---|
| `cantilever_demo.py` | 复现基准数值表 | 3.6 及以上 | 无（仅用标准库） |
| `generate_figures.py` | 生成中英文 300 dpi 图表 | 3.12 及以上* | `matplotlib`、`numpy`（版本锁定在 `requirements.txt`） |

\* 绘图环境最低要求为 Python 3.12。`requirements.txt` 中的 NumPy 2.6.0 要求 Python ≥ 3.12，Matplotlib 3.11.2 要求 Python ≥ 3.11。

数值脚本已在 Windows 的 Python 3.6.8 和 3.12.10 下实际运行，三组基准结果一致。本目录的图表使用 Windows 和 Python 3.12.10 生成。

**字体**：英文图使用 matplotlib 自带的 DejaVu Sans；中文图需要系统装有中文字体（Windows：微软雅黑；macOS：苹方；Linux：Noto Sans CJK SC 或文泉驿），脚本会按顺序自动选用。系统字体和渲染环境的差异可能影响字形、间距和标注位置，不影响计算结果。

### 2. 运行命令

在仓库根目录下执行：

```bash
cd PB001_cantilever_error_ratio

# 1. 复现基准数值（无需安装任何包）
python cantilever_demo.py

# 2. 重新生成图表
python -m pip install -r requirements.txt
python generate_figures.py              # 同时生成中英文（默认）
python generate_figures.py --lang zh    # 仅中文
python generate_figures.py --lang en    # 仅英文
```

第 1 步的预期输出：

```text
Fixed parameters: F=10.0 N, h=100.0 mm, E=200000 N/mm^2, I=4500 mm^4

  L (mm) |  theta (rad) |    dv (mm) |    dh (mm) |  r = dh/dv |    3h/(2L)
--------------------------------------------------------------------------
   300.0 |     0.000500 |     0.1000 |     0.0500 |   0.500000 |   0.500000
   450.0 |     0.001125 |     0.3375 |     0.1125 |   0.333333 |   0.333333
   600.0 |     0.002000 |     0.8000 |     0.2000 |   0.250000 |   0.250000
```

### 3. 输出文件

| 文件 | 内容 |
|---|---|
| `figures/fig1_cantilever_schematic.png` | 受力与变形简图（中文） |
| `figures/fig2_cantilever_trends_zh.png` | 参数趋势图（中文） |
| `figures/fig1_cantilever_schematic_en.png` | 受力与变形简图（英文） |
| `figures/fig2_cantilever_trends_en.png` | 参数趋势图（英文） |

---

## 八、欢迎提交反例（Issues）

如果实际结构中载荷存在偏心距产生附加弯矩，或你遇到过其他“**无量纲指标变好、但绝对精度反恶化**”的工程案例，欢迎在仓库提 Issue 分享你的参数或反例！
