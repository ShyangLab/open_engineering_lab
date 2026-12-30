# Open Engineering Lab

**English** | [简体中文](./README.zh-CN.md)

> **Putting knowledge to work.**
> Worked examples in mechanical design, error analysis of precision machines, and engineering computation in Python. Each case comes with an explicit physical model, reproducible code, figures, and clearly stated limits of validity. Independent re-calculation, critique, and counterexamples are welcome.

---

## Case index

| ID | Topic | Key question | Companion article | Status |
|---|---|---|---|---|
| [PB001](./PB001_cantilever_error_ratio/README.md) | Cantilever deflection and cascade error: a parametric study | If the error transfer ratio decreases, does the horizontal displacement at the column top decrease too? | [Zhihu column (in Chinese)](https://zhuanlan.zhihu.com/p/2120251209512642190) | Published (v0.4), reproduction welcome |

---

## How to use and contribute

1. **Reproduce a case**: open the corresponding `PBxxx` folder and follow the requirements and commands in its `README.md`. All numbers and figures can be regenerated from the scripts provided.
2. **Counterexamples and issues are welcome**, for example if:
   - a conclusion reverses under different boundary conditions (load eccentricity, large deflection, thermal error, etc.);
   - you have reproduced a case locally with your own engineering parameters.

   Please open an **Issue** here or comment on the companion article. Substantive counterexamples and corrections are recorded in the corresponding case.

---

## Scope, disclosure, and license

- Unless stated otherwise, every case is based on an explicitly stated theoretical model and numerical calculation and **contains no physical measurement data**. Results should not be read as experimental results.
- Physical models, numerical verification, conclusions, and validity limits were developed and checked by the author. Some plotting scripts and document formatting (including the English translation) were edited with AI assistance.
- Code and original figures are released under the [MIT License](./LICENSE). When citing or reusing them, please keep the attribution and the statement of applicable limits.
