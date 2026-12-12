# Exact Borel reconstruction in the O(4) sigma model

**O(4) 非线性 σ 模型有限密度基态能量的精确 Borel 重构**

Anonymous manuscript for independent review · 匿名审阅稿

| Document | English | 中文 |
| --- | --- | --- |
| Full paper · 论文全文 | [PDF](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) | [PDF](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) |
| Significance · 重要性说明 | [PDF](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) | [PDF](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) |

[Proof map · 证明映射](MAP.md) · [Source comparison · 来源核对](SOURCE.md) · [Lean proof and verification · 形式化与核验](lean/README.md) · [Attribution and terms · 使用与归属](NOTICE.md)

## Result · 结论

Theorem 1.3 gives an analytic proof of the [specified O(4) reconstruction](tex/opening.tex). The finite-interval energy is defined before the sector sum. Every upper ray with angle strictly between $0$ and $\pi/2$ gives the same small-positive-coupling germ for each fixed sector. Each germ continues along $0<v<(2\log 2)^{-1}$. Put $v(B)=(2B+2\log 2)^{-1}$.

$$
\widehat{E}(B)=-2i e^{-2B}+\sum_{n\geq0} e^{-4Bn}\mathcal{S}_+ F_n(v(B)),\qquad B>0.
$$

Here absolute convergence means that all ordered paths at degree $n$ are combined before taking the modulus. The [Lean theorem](lean/Solution.lean#L112) proves the complete statement of Atlas Problem 62. It chooses the basis and upper sums once for all $B>0$. The [archived Comparator report](lean/audit/Comparator.json) accepts the theorem. The paper treats every acute upper ray and gives the explicit tail bound (1.9), with the uniform constant in (5.7). Neither refinement is required by the compared statement. The paper remains open to independent mathematical review.

定理 1.3 以独立定义的 Bethe 能量和 BBV 的逐阶形式基为起点。先合并总阶 $n$ 的全部有序路径，再对各扇区取绝对值求和。随附的 [Lean 定理](lean/Solution.lean#L112) 以同一个基和同一族上侧和证明 Atlas 第 62 题的完整结论，覆盖每个 $B>0$，保留复等式和单独的体项。原题要求所有充分小的正角给出同一芽。论文还证明全部上侧锐角均可用，并在式 (1.9)、(5.7) 给出显式尾界及其统一常数。这些加强超出原题声明。结论不包含 $B=0$。

## Verification · 核验范围

The proof and comparison are fixed at `fad92343aa6ffa4cd594018678f6dc617a95de1a`. The supplementary archive `9d9912d455ac3e41e9c95fd58bda5be760cb68e1` adds source and licence records. The [original run](lean/README.md) compared separate precomputed exports on macOS with sandboxing disabled. Statement comparison, axiom validation and the default Lean kernel succeeded. Dependency resolution, both builds and both exports were skipped within Comparator. The [final axiom list](lean/audit/Final.txt#L287) contains only `propext`, `Classical.choice` and `Quot.sound`.

原验证在 macOS 上关闭沙箱，使用已分别导出的题面与解答。声明比较、公理检查和 Lean 默认内核均成功，总判定为 `accepted`。该次比较跳过依赖解析、两端构建及两端导出。整理审阅版时只核对源码、记录与导出文件的摘要，未重新运行 Lean 或 Comparator。详见[正式声明及重现步骤](lean/README.md)和[数学对应](MAP.md)。

## Reading guide · 阅读入口

* [The two inputs](tex/opening.tex) define the Bethe energy, the formal coefficients and the lateral convention. [Factorization](tex/kernel.tex) fixes the gamma quotient, branches and residues.
* [Upper summation](tex/local.tex) identifies the germ by analytic scaling. [The Hankel estimate](tex/operator.tex) proves invertibility and the discrete norm bound. [Sector summation](tex/sector.tex) controls the prescribed grouping.
* [The independent energy calculation](tex/physical.tex) starts again from the finite-interval solution. Equations (6.6)–(6.9) show how the two projections distinguish an ordinary residue from the bulk term. [Section 7](tex/scope.tex) gives the complementary Hilbert space calculation (7.1) and the limits of the verification. The [bibliography](tex/reference.tex) identifies the problem and published sources.

两种语言共用公式、证明结构和编号。若先审查同一性，可从第 6 节的外源与两次投影读起。若先审查求和定义，可从第 1 节的逐阶方程读至第 3 节的切圆盘。第 4、5 节负责将局部求和推广到全区间并控制扇区尾项。第 7 节的式 (7.1) 与形式证明中的半轴投影直接对应。

## Reproduction · 独立重现

The four entry files in the table each produce a single-language PDF. [style.tex](tex/style.tex) defines `\bi{中文}{English}` using `\ifChinese`. Each entry sets `\Chinesetrue` or `\Chinesefalse` and `\Brieftrue` for the significance statement or `\Brieffalse` for the paper. Equations, numbering and original-language bibliographic titles are shared.

表中四个入口均单独生成单语 PDF。中文入口设置 `\Chinesetrue`，英文入口设置 `\Chinesefalse`。`\ifBrief` 区分论文与说明。编译时 `\bi` 只选择相应语言，文献标题保留原文。

Use a full TeX Live installation with XeLaTeX and latexmk. The fonts are STIX Two Text and Math, Libertinus Sans, and Fandol for Chinese. All references are in the source. Each command builds one document in `output/pdf/`. The files use the local theorem style when available and fall back to `amsthm`. No network, repository history or private style file is required for the papers.

独立副本从本目录运行。完整 TeX Live 环境即可编译，定理样式有标准后备方案，参考文献已内嵌。前两行分别核对交付文件和既有形式化记录。第二行也可用标准 Python 3 直接运行。不同发行版或字体版本重建的 PDF 字节可能不同。

```sh
shasum -a 256 -c manifest.sha256
uv run --offline --no-project python -B lean/verify.py
sh build.sh paper-en
sh build.sh paper-zh
sh build.sh significance-en
sh build.sh significance-zh
```

To repackage the unmodified review files, run `uv run --offline --no-project python -B archive.py` in a pristine copy before rebuilding any PDFs. The script verifies the manifest and writes `output/borel-reconstruction.zip` without Git history or build caches.

The [Lean project](lean/README.md) includes the solution, isolated statement, pinned dependencies and captured reports. The [offline check](lean/verify.py) needs only Python 3. It reads records and never runs a proof checker. The large raw exports, binary caches and external packages are omitted. The analytic proof needs no numerical fit or private data.

[形式化项目](lean/README.md)含完整解答、隔离的原题声明、依赖锁和原始核验记录。原始大体积导出、二进制缓存和外部依赖包不随附。离线核对只读取材料，不能替代内核验算。重打包时请在未改动的副本中运行 `uv run --offline --no-project python -B archive.py`，以保持原 PDF 的字节不变。
