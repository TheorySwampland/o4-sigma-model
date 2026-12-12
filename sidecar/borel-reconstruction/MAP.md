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
| [§6](tex/physical.tex), (6.1)–(6.5) | Full-line equation and the vanishing bracket at zero frequency. | [Exterior](lean/O4/Bethe/Exterior.lean), `full_equation`, `integral_exterior`, `zero_frequency`, `bracket_zero` and `angular_equation`. The cancellation is proved for every positive $B$ and every density solving (1.1). The abstract `regularPart_decay` and `projector_observable` retain decay and boundary assumptions. |
| [§6](tex/physical.tex), (6.6)–(6.12) | Two Cauchy projections, removal of the source pole in one projection and its residue in the other. Identification with the original Bethe energy. | [Reconstruction](lean/O4/Sector/Reconstruction.lean), `Sector.reconstruction`, is a compiled conditional reduction to a compressed scalar. It assumes the gap, mode bounds, column identities and source and diagonal corrections. Identification of the scalar and the lateral sums with the two independently specified objects remains outside the recorded formal proof. |

## Key distinction · 结论分层

* **无附加前提的局部结论。** [题面定义](lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Definition.lean)中的实密度与加权基均有唯一性和存在性记录。每个固定扇区的导数型 Borel 芽在某个正半径内解析，且级数具有指定的和。半径可以依赖于扇区。虚轴相角圆盘界、上半平面闭子角内的核余项界及半平面倒数界有对应核验记录。从原始密度方程到外源总积分 $-e^B/2$ 及零频抵消亦已通过。
* **有条件的已编译结论。** 切圆盘上的 Gevrey 界及共同实迹可推出原题的上侧和。自伴正下界可推出严格离散收缩。给定模式、修正项和传递估计，可得到按总阶的绝对收敛和压缩标量等式。必须分别检查这些引理的前提。
* **本文的解析证明。** 由实际核得到上述前提的完整论证、全物理区间上的延拓、具体范数常数、绝对尾和界及独立能量的两次物理投影与轮廓重构，均不以整题的形式化完成为依据。
* **整题验收。** 题面原型带有待填的证明，未作为解答引用或打包。整题未获 Comparator 接受。

## Record · 证据

The [module index](lean/audit/Build.tsv) separates module history from the saved declaration reports. A compiled implication keeps every hypothesis in its type. Only declarations in the five reports below carry the attached transitive-axiom evidence. The statements, including all hypotheses, can be read without a Lean installation.

| Saved report | Number of declarations | Representative result |
| --- | ---: | --- |
| [Initial](lean/audit/Initial.txt) | 11 | Residues, bulk algebra and uniqueness of lateral sums |
| [Object](lean/audit/Object.txt) | 17 | Independent objects, factorial estimates and conditional sector sums |
| [Lateral](lean/audit/Lateral.txt) | 25 | Germ of each sector, Nevanlinna–Sokal, directional and operator criteria |
| [Reduction](lean/audit/Reduction.txt) | 17 | Angle gluing, conditional reconstruction, projection and Fourier compatibility |
| [Growth](lean/audit/Growth.txt) | 26 | Gamma estimates, rotated inverse criterion, exterior source and zero-frequency cancellation |

All 96 recorded declarations list only `propext`, `Classical.choice` and `Quot.sound`. Their full types are preserved. The [reproduction note](lean/README.md) explains the source snapshot and module history. No additional proof checking was performed to prepare the review copy.

这 96 条不同声明的历史记录均只列出 `propext`、`Classical.choice`、`Quot.sound`。源码版本、模块与记录对应关系见[重现说明](lean/README.md)。整理审阅稿时没有另行运行 Lean。

## Conditional reduction · 条件归约

The conclusion of [`reconstruction_of_model`](lean/O4/Hankel/Projection.lean) has the quantifiers and equality of the challenge. Its four extra inputs are substantive. The independent paper uses a direct two-projection argument, so the correspondence below is mathematical, not a claim of a line-by-line formalization.

[条件归约记录](lean/audit/Reduction.txt)中的结论保留了原题量词与复等式，但以下前提仍须在具体模型中实现。论文直接对独立解作两次投影，路线与抽象的压缩标量归约并非逐行对应。

| Premise | Required data | Paper counterpart |
| --- | --- | --- |
| `hg` | Edgewise `HasUpperGevrey`, including the common trace analytic along the entire physical interval | Lemmas 3.2, 3.3 and 4.3. 逐边余项、方向一致的芽及正轴延拓 |
| `hv` | `Model.Valid`, including the isometry, reflection, orthogonality, mass, positive lower bound and weighted modes | §§2, 4. 符号、实部下界与模式的具体实现 |
| `hm` | `Model.Matches` for the independent density with the correctly normalized energy | (6.1)–(6.9). 外源、零频消去、能量矩和投影 |
| `he` | Equality of the analytic edge family and `Model.edge` at the physical coupling | (4.7)–(4.10) and (6.7)–(6.12). 轮廓条目、端点修正及重合留数 |
