# Exact Borel reconstruction in the O(4) sigma model

**O(4) 非线性 σ 模型有限密度基态能量的精确 Borel 重构**

Anonymous manuscript for independent review · 匿名审阅稿

| Document | English | 中文 |
| --- | --- | --- |
| Full paper · 论文全文 | [PDF](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) | [PDF](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) |
| Significance · 重要性说明 | [PDF](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) | [PDF](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) |

[Proof map · 证明映射](MAP.md) · [Source comparison · 来源核对](SOURCE.md) · [Lean snapshot · 形式化片段](lean/README.md) · [Attribution and terms · 使用与归属](NOTICE.md)

## Result · 结论

Theorem 1.3 gives an analytic proof of the [specified O(4) reconstruction](tex/opening.tex). The finite-interval energy is defined before the sector sum. Every upper ray with angle strictly between $0$ and $\pi/2$ gives the same small-positive-coupling germ for each fixed sector. Each germ continues along $0<v<(2\log 2)^{-1}$. Put $v(B)=(2B+2\log 2)^{-1}$.

$$
\widehat{E}(B)=-2i e^{-2B}+\sum_{n\geq0} e^{-4Bn}\mathcal{S}_+ F_n(v(B)),\qquad B>0.
$$

The series converges absolutely in total sector order. Equation (5.7) gives the constant in the tail estimate (1.9). The proof is submitted for independent mathematical review. The [real-frequency energy projection](lean/audit/Physical.txt) is proved in Lean for every positive rapidity. Rotation to the upper contour and full reconstruction rely on the analytic proof. No full-statement Comparator acceptance is claimed.

定理 1.3 以独立定义的 Bethe 能量和 BBV 的逐阶形式基为起点。对每个固定扇区，所有上侧锐角射线在相应的正耦合初段给出同一解析芽。延拓到整个物理开区间后，逐扇区绝对求和得到上式的复数等式。式 (1.9) 给出总阶尾界，常数见式 (5.7)。结论不包含 $B=0$。本稿供独立数学审阅，Lean 已覆盖任意正快度下独立能量的实频投影。转入上侧轮廓及完整重构仍依赖解析证明，整题没有 Comparator 验收结论。

## Reading guide · 阅读入口

* [The two inputs](tex/opening.tex) define the Bethe energy, the formal coefficients and the lateral convention. [Factorization](tex/kernel.tex) fixes the gamma quotient, branches and residues.
* [Upper summation](tex/local.tex) identifies the germ by analytic scaling. [The Hankel estimate](tex/operator.tex) proves invertibility and the discrete norm bound. [Sector summation](tex/sector.tex) controls the prescribed grouping.
* [The independent energy calculation](tex/physical.tex) starts again from the finite-interval solution. Equations (6.6)–(6.9) show how the two projections distinguish an ordinary residue from the bulk term. [Scope](tex/scope.tex) and the [bibliography](tex/reference.tex) separate the input from the analytic claims.

两种语言共用公式、证明结构和编号。若先审查同一性，可从第 6 节的外源与两次投影读起。若先审查求和定义，可从第 1 节的逐阶方程读至第 3 节的切圆盘。第 4、5 节负责将局部求和推广到全区间并控制扇区尾项。

## Reproduction · 独立重现

Use a full TeX Live installation with XeLaTeX and latexmk. The fonts are STIX Two Text and Math, Libertinus Sans, and Fandol for Chinese. All references are in the source. Each command builds one document in `output/pdf/`. The files use the local theorem style when available and fall back to `amsthm`. No network, repository history or private style file is required for the papers.

独立副本从本目录运行。完整 TeX Live 环境即可编译，定理样式有标准后备方案，参考文献已内嵌。首次核对原件可运行第一行。不同发行版或字体版本重建的 PDF 字节可能不同。

```sh
shasum -a 256 -c manifest.sha256
sh build.sh paper-en
sh build.sh paper-zh
sh build.sh significance-en
sh build.sh significance-zh
```

To repackage the unmodified review files, run `uv run --no-project python -B archive.py`. The script verifies the manifest and writes `output/borel-reconstruction.zip` without Git history or build caches.

The optional formal material has a separate [replay procedure](lean/README.md). The saved proof evidence is readable without running Lean. Numerical fits, unpublished datasets and external calculations are unnecessary for the analytic proof.

可选的 Lean 材料有单独的[重现说明](lean/README.md)。已有证据可直接阅读。论文的解析论证不依赖数值拟合、未公开数据或外部计算。
