# Proof map · 证明映射

The paper's main result is **Theorem 1.3**, equations (1.8)–(1.9). Both languages use the same equation and theorem numbers. The mathematical proof stands on its own. The accompanying Lean development is partial. There is no Comparator acceptance of the complete statement `exact_borel_reconstruction`.

**主结果为定理 1.3，式 (1.8)–(1.9)。** 中英文公式与引理共用编号。论文的解析证明独立于 Lean。随附的形式化只覆盖下列环节，整题 `exact_borel_reconstruction` 没有 Comparator 验收结论。

## Reading order · 审阅顺序

| Paper | Mathematical content | Lean evidence and limit |
| --- | --- | --- |
| [§1](tex/opening.tex), Lemma 1.1 | The interval operator has a strict norm bound for every $B>0$. The solution is unique. | [Bethe.Density](lean/O4/Bethe/Density.lean), `existsUnique_rapidityDensity`, [Object](lean/audit/Object.txt). [Decay](lean/O4/Bethe/Decay.lean) gives kernel mass and bounds. [Exterior](lean/O4/Bethe/Exterior.lean) also treats kernel and convolution regularity. |
| [§1](tex/opening.tex), (1.3)–(1.6) and [§3](tex/local.tex), Lemma 3.1 | BBV (57), (59) in real weighted $L^2$. Leading inverse, order-by-order uniqueness and moments. | [Carleman.Basis](lean/O4/Carleman/Basis.lean), `existsUnique_perturbativeBasis`. [Entry](lean/O4/Carleman/Entry.lean), `basisEntry_succ_complex`. [Damping](lean/O4/Carleman/Damping.lean) gives `rotated_inverse_bound` for a symmetric contraction with real-part and angular bounds on the scale. [AnalyticLp](lean/O4/Carleman/AnalyticLp.lean) requires a local majorant. |
| [§2](tex/kernel.tex), Lemma 2.1 | Factor normalization, the germ of $4^zR(z)$, all positive even residues and $R'(1)=-1$. | [Germ](lean/O4/Gamma/Germ.lean), [Factor](lean/O4/Gamma/Factor.lean), [Pole](lean/O4/Gamma/Pole.lean), [Diagonal](lean/O4/Gamma/Diagonal.lean). `diagonal_bulk` is a scalar identity given the form of the diagonal terms. It does not derive the physical projection. |
| [§2](tex/kernel.tex), (2.5) and [§3](tex/local.tex), kernel estimate | The quadrant bound for $R(it)$, uniform bounds on closed upper subsectors and the all-order scalar Taylor remainder. | [Phase](lean/O4/Gamma/Phase.lean), `norm_gammaRatio_sub_center_le`. [Sector](lean/O4/Gamma/Sector.lean), `gammaRatio_bound_upper` and `complexKernelGerm_remainder_upper`. [HalfPlane](lean/O4/Gamma/HalfPlane.lean) also bounds the reciprocal factors. Selected types and axioms are in [Growth](lean/audit/Growth.txt). |
| [§3](tex/local.tex), Lemmas 3.2–3.3 | Factorial estimates, a common analytic germ on upper rays and the correctly normalized Laplace integral. | [Coefficient](lean/O4/Borel/Coefficient.lean), `factorialBound_sector` and `sector_borel_germ` prove the local analytic derivative germ for each sector without extra hypotheses. [Upper](lean/O4/Borel/Upper.lean), `sector_isUpperSum`, assumes `HasUpperGevrey` on every basis entry. [Angle](lean/O4/Borel/Angle.lean), `HasConeExpansion.upper`, assumes the cone estimates, real matching and analyticity on the physical interval. |
| [§2](tex/kernel.tex), Lemma 2.2 and [§4](tex/operator.tex), (4.5)–(4.12) | The gamma phase bounds the Hankel form, the inverse and the weighted matrix. In particular $V_BV_B^*\leq I+X_B$ and $\lVert T_B\rVert\leq1/\sqrt{2}$. | [Dissipative](lean/O4/Sector/Dissipative.lean), `transfer_pythagoras` and `transfer_norm_lt_one`, prove abstract statements given self-adjointness and a positive lower bound. The passage from the phase bound to the physical operator inequalities and their numerical constants is proved in the paper. [Compression](lean/O4/Hankel/Compression.lean) and [Gap](lean/O4/Sector/Gap.lean) are alternative conditional criteria. |
| [§5](tex/sector.tex), Lemma 5.1 and (5.7)–(5.10) | Absolute convergence by total sector order. The three-circles and Parseval estimates give an explicit uniform constant and a tail bound. | [Object](lean/audit/Object.txt) records `Sector.sum_of_transfer` and `Sector.sum_of_solution` under the displayed transfer, endpoint and solution hypotheses. They use weighted sequences. The quantitative rate $4/5$ and its tail bound have no Lean certificate here. |
| [§6](tex/physical.tex), (6.1)–(6.3) | Full-line equation, cancellation at zero frequency and normalization $2Y(1)=\widehat{E}(B)$. | [Exterior](lean/O4/Bethe/Exterior.lean) gives `integral_exterior`, `zero_frequency` and `bracket_zero`. [Physical](lean/O4/Bethe/Physical.lean) gives `scaledExterior_zero` and `normalizedDensity_one`. |
| [§6](tex/physical.tex), (6.4)–(6.6) | Hardy boundary values, real-frequency splitting and the two projections of the actual Bethe solution. | [Physical](lean/O4/Bethe/Physical.lean) and [Boundary](lean/O4/Bethe/Boundary.lean), with [types and axioms](lean/audit/Physical.txt). The code uses fractional moments and a Hölder estimate for the exterior transform. The sharper logarithmic estimate displayed in (6.4) is a paper argument. |
| [§6](tex/physical.tex), (6.7)–(6.12) | Rotation to the tilted ray, ordinary and coincident residues, and the identification of the energy with the sum. | [Reconstruction](lean/O4/Sector/Reconstruction.lean), `Sector.reconstruction`, is a conditional reduction to a compressed scalar. It assumes the gap, mode bounds, column identities and source and diagonal corrections. The real-frequency calculation alone does not give the contour or the full sector identity. |

## Physical projection · 实频投影

In the notation of (6.2)–(6.6), `scaledExterior` is $F_{\mathrm{ext}}$, `normalizedDensity` is $Y$, `physicalQ` agrees with $Q$ off $1$, and `regularQ` is $-U$, including the removable value at $1$. With $z=-i\omega$, `boundaryTerm` is $D(-i\omega)$. The definition of [`HasBoundaryIntegral`](lean/O4/Bethe/Exterior.lean) includes integrability and the factor $2\pi$. For every $B>0$ and solution of (1.1), the [physical report](lean/audit/Physical.txt) gives the two absolutely convergent projections below.

$$
\int_{\mathbb{R}}\frac{D(-i\omega)}{\kappa-i\omega}\,\frac{d\omega}{2\pi}=U(\kappa),
\qquad
\int_{\mathbb{R}}\frac{D(-i\omega)}{1+i\omega}\,\frac{d\omega}{2\pi}
=\frac{\widehat{E}(B)-1}{2}.
$$

The first identity, `physical_cauchy`, holds throughout $\operatorname{Re}\kappa>0$, including the regularized value at $1$. Only `physical_equation`, which restores the pole, excludes $1$. The second identity is `physical_observable`. At $\omega=0$, `normalizedDensity_split` handles the point separately. The cancellation in `scaledExterior_zero` and the decay of `regularQ` justify the boundary trace. The singular factor itself is never inverted at zero frequency in the paper.

* `physical_boundary_data` 给出 $U,Y$ 的右半平面 Hardy 代表和能量矩。`normalizedDensity_split` 在 $\omega=0$ 时单独处理零频等式。`scaledExterior_zero` 与 `regularQ_decay` 控制边界极限，论文未在零频对奇异因子求逆。
* `physical_cauchy` 的第一式在 $\operatorname{Re}\kappa>0$ 成立，包括 $\kappa=1$ 的正则值。`physical_equation` 恢复源极点后还要求 $\kappa\ne1$。
* `physical_observable` 给出第二式。两条投影均只从 $B>0$ 和原题密度出发。式 (6.7) 起还要独立证明轮廓变形和带留数方程，其中的 $-i\nu$ 属于半能量。

## Key distinction · 结论分层

* **无附加前提的局部结论。** [题面定义](lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Definition.lean)中的实密度与加权基均有唯一性和存在性记录。每个固定扇区的导数型 Borel 芽在某个正半径内解析，且级数具有指定的和。半径可以依赖于扇区。虚轴相角圆盘界、上半平面闭子角内的核余项界及半平面倒数界有对应核验记录。由原始密度方程推出外源总积分 $-e^B/2$、零频抵消、Hardy 边值和独立能量的实频投影也已通过。
* **有条件的已编译结论。** 切圆盘上的 Gevrey 界及共同实迹可推出原题的上侧和。自伴正下界可推出严格离散收缩。给定模式、修正项和传递估计，可得到按总阶的绝对收敛和压缩标量等式。必须分别检查这些引理的前提。
* **本文的解析证明。** 由实际核得到上述前提的完整论证、全物理区间上的延拓、具体范数常数、绝对尾和界及从实频投影到上侧轮廓的完整重构，均不以整题的形式化完成为依据。
* **整题验收。** 题面原型带有待填的证明，未作为解答引用或打包。整题未获 Comparator 接受。

## Record · 证据

The [module index](lean/audit/Build.tsv) separates module history from the saved declaration reports. A compiled implication keeps every hypothesis in its type. Only declarations in the six reports below carry the attached transitive-axiom evidence. The statements, including all hypotheses, can be read without a Lean installation.

| Saved report | Number of declarations | Representative result |
| --- | ---: | --- |
| [Initial](lean/audit/Initial.txt) | 11 | Residues, bulk algebra and uniqueness of lateral sums |
| [Object](lean/audit/Object.txt) | 17 | Independent objects, factorial estimates and conditional sector sums |
| [Lateral](lean/audit/Lateral.txt) | 25 | Germ of each sector, Nevanlinna–Sokal, directional and operator criteria |
| [Reduction](lean/audit/Reduction.txt) | 17 | Angle gluing, conditional reconstruction, projection and Fourier compatibility |
| [Growth](lean/audit/Growth.txt) | 26 | Gamma estimates, rotated inverse criterion, exterior source and zero-frequency cancellation |
| [Physical](lean/audit/Physical.txt) | 13 | Hardy boundary values and the actual Bethe projections, including the energy at label one |

All 109 recorded declarations list only `propext`, `Classical.choice` and `Quot.sound`. Their full types are preserved. The [reproduction note](lean/README.md) explains the source snapshot and module history. No additional proof checking was performed to prepare the review copy.

这 109 条不同声明的历史记录均只列出 `propext`、`Classical.choice`、`Quot.sound`。源码版本、模块与记录对应关系见[重现说明](lean/README.md)。整理审阅稿时没有另行运行 Lean。

## Conditional reduction · 条件归约

The conclusion of [`reconstruction_of_model`](lean/O4/Hankel/Projection.lean) has the quantifiers and equality of the challenge. Its four extra inputs are substantive. The independent paper uses a direct two-projection argument, so the correspondence below is mathematical, not a claim of a line-by-line formalization.

[条件归约记录](lean/audit/Reduction.txt)中的结论保留了原题量词与复等式，但以下前提仍须在具体模型中实现。论文直接对独立解作两次投影，路线与抽象的压缩标量归约并非逐行对应。

| Premise | Required data | Paper counterpart |
| --- | --- | --- |
| `hg` | Edgewise `HasUpperGevrey`, including the common trace analytic along the entire physical interval | Lemmas 3.2, 3.3 and 4.3. 逐边余项、方向一致的芽及正轴延拓 |
| `hv` | `Model.Valid`, including the isometry, reflection, orthogonality, mass, positive lower bound and weighted modes | §§2, 4. 符号、实部下界与模式的具体实现 |
| `hm` | `Model.Matches` for the independent density with the correctly normalized energy | (6.1)–(6.9). 实频投影已证，仍需构造符合该抽象模型的半轴向量 |
| `he` | Equality of the analytic edge family and `Model.edge` at the physical coupling | (4.7)–(4.10) and (6.7)–(6.12). 轮廓条目、端点修正及重合留数 |
