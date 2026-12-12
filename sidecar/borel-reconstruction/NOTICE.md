# Use and attribution · 使用与归属

This is an anonymous copy for private scholarly review. No public distribution licence is granted here for the articles, original project sources or the problem definition. Third-party licences and copyright notices remain in force. The bibliography identifies the literature. No journal PDF, arXiv source bundle or font file is redistributed as a source dependency.

本套文件仅供匿名学术审阅。论文、项目自有源码和题面定义未在此授予公开分发许可。第三方许可与版权声明保留。文献出处见中英文论文的参考文献，未随附期刊 PDF、arXiv 源码包或独立字体文件。

## Included source · 随附源码

| Material | Fixed source | Included terms |
| --- | --- | --- |
| `lean/PaperLib/` | [Google DeepMind, formal-papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib) | [Apache-2.0](lean/license/PaperLib.txt) |
| `lean/TauCeti/` | [TauCeti](https://github.com/TauCetiProject/TauCeti/tree/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti) | [Apache-2.0](lean/license/TauCeti.txt) |
| `lean/O4/Bethe/Plancherel.lean` | Adapted extracts from both projects, identified in the file header | [PaperLib](lean/license/PaperLib.txt) and [TauCeti](lean/license/TauCeti.txt) |
| [Problem definition](lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Definition.lean) | Statement snapshot `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` | Review copy only. No independent open licence identified. |
| Mathlib dependency | [Mathlib](https://github.com/leanprover-community/mathlib4/tree/31ce06eaadf4a200c0e1407c5f10953cf606b8f8) | [Apache-2.0](lean/license/Mathlib.txt) |

The three included licence files match the corresponding Git blobs at the specified revisions. The extraction retains the original file headers. In particular, the author credit in the unmodified [SectorBounds](lean/TauCeti/Analysis/Complex/SectorBounds.lean) belongs to that upstream file. The following four adaptations are relevant to the mathematical dependencies.

* [DirectionalBorel](lean/PaperLib/Analysis/Asymptotics/GevreyBorel/DirectionalBorel.lean) retains the directional integral portion with its required context.
* [BorelDisc](lean/PaperLib/Analysis/Asymptotics/GevreyBorel/BorelDisc.lean) makes scalar arguments of `smulRightL` explicit. The [Nevanlinna–Sokal proof](lean/PaperLib/Analysis/Asymptotics/GevreyBorel/AnalyticBorelTransform.lean) itself is unchanged.
* [PaleyWiener](lean/PaperLib/Analysis/Complex/HardySpace/PaleyWiener.lean) retains the right-half-plane Laplace transform, derivative and norm estimate. This extraction omits the inverse theorem.
* [Plancherel](lean/O4/Bethe/Plancherel.lean) specializes Fourier lemmas to Lebesgue measure, adapts names and imports and derives the inverse-transform formulas. It draws on TauCeti [Continuous](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Analysis/Fourier/Continuous.lean), [TemperedDistribution/Lp](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Analysis/Distribution/TemperedDistribution/Lp.lean), [LpSpace](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Analysis/Fourier/LpSpace.lean) and PaperLib [BochnerPlancherel](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/Fourier/BochnerPlancherel.lean).

三份许可文本均与相应提交的 Git 对象相符。上面四处分别为定向积分摘取、标量参数适配、半平面正向结果摘取和 Fourier 积分公式适配。复用的通用求和定理与本题的具体估计在[证明映射](MAP.md)中分别列出。

## Toolchain · 工具链

Lean, Mathlib and the packages resolved by [Lake](lean/lake-manifest.json) are external dependencies. Their binaries, caches and repositories are absent from this package. For Lean see the [pinned release](https://github.com/leanprover/lean4/tree/v4.37.0-rc1) and its [licence](https://github.com/leanprover/lean4/blob/v4.37.0-rc1/LICENSE). XeLaTeX, its packages and the STIX Two, Libertinus and Fandol fonts come from the reader's TeX installation. The local theorem customization is optional. The TeX source includes a standard `amsthm` fallback.

Lean、Mathlib、Lake 所列依赖及 TeX 发行版均为外部工具。未随附其可执行文件、缓存或项目仓库。正文可用标准 `amsthm` 环境在独立 TeX 环境排版。
