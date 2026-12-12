# Proof map · 证明映射

**Theorem 1.3, equation (1.8)** is the full reconstruction requested in *Theoretical Physics Research Atlas*, Problem 62. The [statement](input/atlas/lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Challenge.lean#L11), [definition](lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Definition.lean), [solution](lean/Solution.lean#L112) and [printed type](lean/audit/Final.txt#L287) are included. The [recorded comparison](lean/audit/Comparator.json) accepted this single theorem. The [verification note](lean/README.md) distinguishes the original checks from later inspection of the files.

**定理 1.3 的式 (1.8) 对应第 62 题的完整重构。** [原题](input/atlas/lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Challenge.lean#L11)与[解答](lean/Solution.lean#L112)的声明相同。原 Comparator 接受的目标只有 `ResearchAtlas.Atlas0062O4ExactBorelReconstruction.exact_borel_reconstruction`。下列对应区分目标本身、另有编译及公理记录的引理、正文的解析加强。两种语言共用公式编号。

## Quantifiers · 量词

One real weighted basis $p$ and one family $S_n=\mathcal S_+F_n$ work simultaneously. We write $S_n$ for the witness `s n` to distinguish it from the positive residue $s_\ell$ of (2.3). Each $S_n$ is an upper sum of the corresponding formal sector and is real analytic throughout $0<v<(2\log 2)^{-1}$. For every $B>0$ a density $\chi$ solves (1.1). With $v=(2B+2\log 2)^{-1}$ and $\nu=e^{-2B}$, the target includes both

$$
\sum_{n\ge0}\nu^{2n}|S_n(v)|<\infty,\qquad
\widehat E(B)=-2i\nu+\sum_{n\ge0}\nu^{2n}S_n(v).
$$

The equality is in $\mathbb C$. The finite composition sum is inside the norm. [`physicalSector_upper`](lean/Solution.lean#L60) gives explicit witnesses. [`physicalSector_energy`](lean/Solution.lean#L64) gives the two conclusions for **any** solution of (1.1). Existence and uniqueness of that solution and of the weighted basis are proved separately.

先选定同一个实加权基与同一族上侧和 $S_n$，再量化所有 $B>0$。原题中的密度存在量词在 $B$ 之后。入口定理无额外假设，另一个定理对给定的任意题定密度都给出同一结论。取模在总阶固定、所有有限路径合并之后，体项在求和号之外。结论不涉及 $B=0$，也不要求先对全部单条路径的模求和。

## From the manuscript to the proof · 正文与形式证明

| Paper | Mathematical identification · 数学对应 | Formal source and saved evidence |
| --- | --- | --- |
| [§1](tex/opening.tex), (1.1)–(1.2) | The even multiplier gives the cosine kernel. The equation holds almost everywhere in real $L^2[-B,B]$. 题定能量为 $2W_{1,1}$，归一化因子为 $16e^{-2B}/(2\pi)$。 | [Definition, lines 30–49](lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Definition.lean#L30), [`existsUnique_rapidityDensity`](lean/O4/Bethe/Density.lean#L114), [Object](lean/audit/Object.txt). |
| (1.3)–(1.6), [Lemma 3.1](tex/local.tex) | BBV (57), (59) are solved at every degree with the $e^{-x/2}$ weight. 外标号 $1$ 编为 $0$，内标号 $-2\ell$ 编为 $\ell$。离散坐标 $j$ 对应 $\ell=j+1$。 | [`existsUnique_perturbativeBasis`](lean/O4/Carleman/Basis.lean#L85), [Entry](lean/O4/Carleman/Entry.lean), [sector and pathProduct](lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Definition.lean#L94). Each node contributes $+i s_\ell$ once, with the return edge and empty composition retained. |
| [§2](tex/kernel.tex), (2.1)–(2.5) | The germ is $4^zR(z)$. The imaginary-axis phase, the positive even residues and the local expansion at $1$ determine the signs. 正偶极点与重合源点分开处理。 | [Factor](lean/O4/Gamma/Factor.lean), [Pole](lean/O4/Gamma/Pole.lean), [Phase](lean/O4/Gamma/Phase.lean), [Initial](lean/audit/Initial.txt), [Growth](lean/audit/Growth.txt). |
| [§3](tex/local.tex), (3.1)–(3.6) | Dilation identifies every rotated scalar coefficient. Uniform factorial remainders hold on the relevant cones. 两个复尺度拼合切圆盘，交叠处用短正实段唯一确定。 | [Identification](lean/O4/Carleman/Identification.lean#L362), [Gevrey](lean/O4/Carleman/Gevrey.lean#L95), [Cone](lean/audit/Cone.txt), [Angle](lean/O4/Borel/Angle.lean#L196), [Upper](lean/O4/Borel/Upper.lean#L311), [Lateral](lean/audit/Lateral.txt). |
| [§4](tex/operator.tex), (4.1)–(4.10) | Tilted Laplace maps connect the Cauchy equation with a Hankel operator. The real compression satisfies $I+X_B\ge(1-1/\sqrt2)I$. 核、源与读出对应于同一组实频数据。 | [Tilted](lean/O4/Sector/Tilted.lean), [Ray](lean/audit/Ray.txt), [`X_gap`](lean/O4/Hankel/Gap.lean#L171), [Gap](lean/audit/Gap.txt), [`Hankel.represents`](lean/O4/Hankel/Representation.lean#L105). |
| (4.11)–(4.12), [§5](tex/sector.tex) | A dissipative identity gives strict contraction at each $B$. Weighted response estimates justify summation by total degree. 每个 $B$ 有大于一的可用加权半径，足以证明逐扇区绝对收敛。 | [Dissipative](lean/O4/Sector/Dissipative.lean#L88), [`TransferBound.exists_margin`](lean/O4/Sector/Bound.lean#L105), [Energy](lean/O4/Sector/Energy.lean#L110), [Reconstruction](lean/O4/Sector/Reconstruction.lean#L150), [`fixed_reconstruction`](lean/O4/Sector/Physical.lean#L308). |
| [§6](tex/physical.tex), (6.1)–(6.6) | Integration cancels the exterior constant at zero before any division at nonzero frequency. The two Hardy projections recover the regular part and the energy. 先确定独立密度，再作两次投影。 | [Exterior](lean/O4/Bethe/Exterior.lean#L289), [Physical](lean/O4/Bethe/Physical.lean), [Boundary](lean/O4/Bethe/Boundary.lean#L80), [Physical report](lean/audit/Physical.txt). |
| (6.7)–(6.12), [§7](tex/scope.tex), (7.1) | The paper rotates the integral containing $Q$ and samples at $2\ell$. The formal proof compresses the Hardy traces first and evaluates three moment jumps. 两条证明在相同的能量和扇区和上会合。 | [Trace](lean/O4/Hardy/Trace.lean), [Match](lean/O4/Hankel/Match.lean#L25), [Frequency](lean/audit/Frequency.txt), [energy_identity](lean/O4/Hankel/Energy.lean#L33), [Gamma moments](lean/O4/Gamma/Hankel.lean#L206), [Jump](lean/audit/Jump.txt), [Final](lean/audit/Final.txt). |

## Upper ray · 上侧射线

[`IsUpperSum`](lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Definition.lean#L119) requires some $0<\delta\le\pi/2$ for each sector. Every $0<d<\delta$ uses an analytic branch along its whole ray and a possibly direction-dependent initial interval. The germ has coefficients $[v^{k+1}]F/k!$. The constant coefficient, the tangent $e^{id}$ and the limit of truncated integrals occur explicitly. The continuation in the coupling is a separate condition. [`HasConeExpansion.upper`](lean/O4/Borel/Angle.lean#L196) chooses $\pi/2$ for the edge criterion. [Finite products and sums](lean/O4/Borel/Upper.lean#L226) restrict to common domains. The target does not prescribe $\delta=\pi/2$.

[`physicalEdge`](lean/Solution.lean#L33) 用物理轮廓 $\rho=1+i$ 计算整个物理开区间上的值。它与 Borel 积分的方向 $d$ 承担不同作用。对每个第一象限尺度，[初段匹配](lean/O4/Sector/Matching.lean#L122)把这些值与旋转加权方程接合。[实际条目的一致性](lean/O4/Sector/Physical.lean#L265)先于路径求和成立。边的切圆盘构造取 $\delta=\pi/2$，有限乘积与求和取公共区间。原题逐扇区只要求存在正角宽，未单列全部锐角的量词。

## Physical projection and residue · 物理投影与留数

In (6.2)–(6.6), `scaledExterior` is $F_{\rm ext}$, `normalizedDensity` is $Y$, `physicalQ` is $Q$ off $1$, and `regularQ` is $-U$ including the removable value. The [physical Cauchy and energy projections](lean/O4/Bethe/Boundary.lean#L92) are absolutely integrable and give

$$
\int_{\mathbb R}\frac{D(-i\omega)}{\kappa-i\omega}\,\frac{d\omega}{2\pi}=U(\kappa),\qquad
\int_{\mathbb R}\frac{D(-i\omega)}{1+i\omega}\,\frac{d\omega}{2\pi}
=\frac{\widehat E(B)-1}{2}.
$$

The first holds for $\operatorname{Re}\kappa>0$, including $\kappa=1$ after regularization. The [half-line representation](lean/O4/Hankel/Fourier.lean#L106) uses $\omega=2\pi\xi$ and the negative-sign transform of a zero extension. With the notation in (7.1), $X_B=\mathcal N^*J_B\mathcal N$. The projected energy is $1+2j_B-2\langle W_B,(I+X_B)^{-1}W_B\rangle$. This formula precedes any sector sum.

式 (6.6) 两个投影分别取出 $U$ 和半能量减去 $1/2$。形式证明将 Hardy 边值转为半轴向量，通过式 (7.1) 的实频压缩独立确定能量。为与轮廓条目比较，取 $A>0$、$0<\phi<\pi/2$ 并对 $k=0,1,2$ 定义上侧矩

$$
M_k(A)=\frac1\pi\int_{C_\phi}\frac{e^{-Az}R(z)}{(1-z)^k}\,dz .
$$

[`gammaMomentIntegral_jump`](lean/O4/Gamma/Hankel.lean#L206) takes the lower integral minus the upper. Its sign convention yields

$$
\overline{M_k(A)}-M_k(A)=2i\left(
\sum_{\ell\ge1}\frac{s_\ell e^{-2A\ell}}{(1-2\ell)^k}
-\mathbf 1_{\{k=2\}}e^{-A}\right).
$$

For $k=0,1,2$ the real parts at $A=2B+t+u,2B+t,2B$ give the kernel of $X_B$, the vector $W_B$ and $j_B$, respectively. Put $d_\ell^{\rm pole}=r_\ell/(1-2\ell)$ with $r_\ell$ from (4.4), and let $d^{\rm pole}$ denote this vector. The [three upper entries](lean/O4/Sector/Physical.lean#L220) are

$$
X_B-iV_BV_B^*,\qquad
W_B-iV_Bd^{\rm pole},\qquad
j_B-i\lVert d^{\rm pole}\rVert^2+i\nu .
$$

The complex-linear output row sends $x$ to $\langle W_B,x\rangle-i\langle d^{\rm pole},V_B^*x\rangle$. Since the first slot is conjugate linear, inserting the complex source vector directly would reverse the sign of the imaginary coefficient. The $+i\nu$ in the upper scalar becomes the separate $-2i\nu$ upon recovering twice the physical diagonal.

上式采用下侧减上侧的定向。源点只在 $k=2$ 时留下留数 $-e^{-A}$。因此上侧标量含 $+i\nu$，解回两倍物理对角量时体项为 $-2i\nu$。输出行对向量复线性，内积第一槽取共轭，不能直接把复源向量放进第一槽。这里的 $d^{\rm pole}$ 是实向量，与第 6 节含相位的节点权重 $d_\ell$ 分开记号。

## Closing the reduction · 消去归约中的前提

[`reconstruction_of_model`](lean/O4/Hankel/Projection.lean#L180) remains a conditional lemma. The [final proof](lean/Solution.lean#L112) supplies all four inputs, as can be checked in the [earlier reduction](lean/audit/Reduction.txt) and the [final report](lean/audit/Final.txt).

| Premise | Concrete proof | Meaning · 含义 |
| --- | --- | --- |
| `hg` | [`physicalEdge_upper`](lean/Solution.lean#L53) | Every edge has the required analytic trace and Gevrey bounds. 逐边全阶余项和实轴延拓。 |
| `hv` | [`physicalModel_valid`](lean/Solution.lean#L84) | The reflection, isometry, pole, gap and weighted columns have the required properties. 实频模型及离散列满足全部条件。 |
| `hm` | [`physicalModel_matches`](lean/Solution.lean#L94) | The actual density supplies the trace and normalized energy. 由独立解得到投影及能量。 |
| `he` | [`physicalModel_edge`](lean/Solution.lean#L99) | The physical ray array equals the corrected resolvent array. 所有内外标号均包含源和对角修正。 |

## Further estimates · 正文中的加强

The proof of [strict contraction](lean/O4/Sector/Dissipative.lean#L127) uses a bound depending on the gap and the column operator. The uniform lower bound for $I+X_B$ is formalized. The sharper comparison $V_BV_B^*\le I+X_B$, $\lVert V_B\rVert\le1$ and $\lVert T_B\rVert\le1/\sqrt2$ in (4.6), (4.11) are paper estimates. The choice of radius $e^{2B/5}$, the constant (5.7), Parseval bound (5.8), rate $4/5$, tail (1.9) and normal convergence on $B\ge B_0>0$ are further analytic conclusions. None is asserted as part of the accepted target.

形式证明给出每个 $B>0$ 的严格收缩，并有统一正下界 $I+X_B\ge(1-1/\sqrt2)I$。论文另证更强的算子比较和显式截断误差。式 (6.4) 的对数型估计、直接旋转含 $Q$ 积分的式 (6.7) 及随后的取样推导也保留为正文证明。形式证明可用分数矩和 Hölder 界控制边值，再走式 (7.1) 的路线。原核验记录只对指定形式陈述作出判定。
