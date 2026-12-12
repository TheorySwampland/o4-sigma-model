# Use and attribution · 使用与归属

This is an anonymous copy for private scholarly review. No public distribution licence is granted here for the articles, original project sources, private challenge or problem definition. Third-party licences and copyright notices remain in force. The bibliography identifies the literature. No journal PDF, arXiv source bundle or font file is redistributed as a source dependency.

本套文件仅供匿名学术审阅。论文、项目自有源码、私有题面和定义未在此授予公开分发许可。第三方许可与版权声明保留。文献出处见中英文论文的参考文献，未随附期刊 PDF、arXiv 源码包或独立字体文件。

## Included source · 随附源码

| Material | Fixed source | Included terms |
| --- | --- | --- |
| `lean/PaperLib/` | [Google DeepMind, formal-papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib) | [Apache-2.0](lean/license/PaperLib.txt) |
| `lean/TauCeti/` | [TauCeti](https://github.com/TauCetiProject/TauCeti/tree/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti) | [Apache-2.0](lean/license/TauCeti.txt) |
| `lean/O4/Bethe/Plancherel.lean` | Adapted extracts from both projects, identified in the file header | [PaperLib](lean/license/PaperLib.txt) and [TauCeti](lean/license/TauCeti.txt) |
| [Hardy trace](lean/O4/Hardy/Trace.lean) and [ray estimate](lean/O4/Sector/Ray.lean) | Modified portions of PaperLib, identified in the file headers | [Apache-2.0](lean/license/PaperLib.txt) |
| [Original challenge](input/atlas/lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Challenge.lean) and [problem definition](lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Definition.lean) | Statement snapshot `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` | Review copy only. No independent open licence identified. |
| [Lean 4.37.0-rc1](https://github.com/leanprover/lean4/tree/0b77e12952ad39077d80d8bd6b66d601f225c321) | [Recorded export headers](lean/audit/Toolchain.json) | [Apache-2.0](lean/license/Lean.txt) |
| Mathlib dependency | [Mathlib](https://github.com/leanprover-community/mathlib4/tree/31ce06eaadf4a200c0e1407c5f10953cf606b8f8) | [Apache-2.0](lean/license/Mathlib.txt) |
| Batteries, Qq, aesop, ProofWidgets, importGraph, LeanSearchClient, plausible | [Lake lock](lean/lake-manifest.json), seven packages with identical licence text | [Apache-2.0](lean/license/MathlibDependency.txt) |
| [Cli](https://github.com/leanprover/lean4-cli/tree/c830de39b67d5d447d854a4e390fff9bb0a9c897) | `c830de39b67d5d447d854a4e390fff9bb0a9c897` | [MIT](lean/license/Cli.txt) |

The [dependency table](lean/audit/Dependency.tsv) records twelve fixed revisions and the SHA-256 of each included licence file. The Lean licence copy omits a trailing blank line. The extraction preserves source notices and upstream attribution. In particular, the author credit in the unmodified [SectorBounds](lean/TauCeti/Analysis/Complex/SectorBounds.lean) belongs to that upstream file. The following changes identify the adapted parts of the proof.

* [DirectionalBorel](lean/PaperLib/Analysis/Asymptotics/GevreyBorel/DirectionalBorel.lean) retains the directional integral portion with its required context.
* [BorelDisc](lean/PaperLib/Analysis/Asymptotics/GevreyBorel/BorelDisc.lean) makes scalar arguments of `smulRightL` explicit. The [Nevanlinna–Sokal proof](lean/PaperLib/Analysis/Asymptotics/GevreyBorel/AnalyticBorelTransform.lean) itself is unchanged.
* [PaleyWiener](lean/PaperLib/Analysis/Complex/HardySpace/PaleyWiener.lean) retains the right-half-plane Laplace transform, derivative and norm estimate. The separate [Hardy trace](lean/O4/Hardy/Trace.lean) ports the converse from the same original, including the Fourier boundary trace and support argument. It proves uniqueness using a damped slice and the local Fourier lemmas.
* [Ray](lean/O4/Sector/Ray.lean) adapts the vertical-line Cauchy-kernel estimate of [HalfPlane](lean/PaperLib/Analysis/Complex/HardySpace/HalfPlane.lean#L518) to horizontal lines.
* [Plancherel](lean/O4/Bethe/Plancherel.lean) specializes Fourier lemmas to Lebesgue measure, adapts names and imports and derives the inverse-transform formulas. It draws on TauCeti [Continuous](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Analysis/Fourier/Continuous.lean), [TemperedDistribution/Lp](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Analysis/Distribution/TemperedDistribution/Lp.lean), [LpSpace](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Analysis/Fourier/LpSpace.lean) and PaperLib [BochnerPlancherel](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/Fourier/BochnerPlancherel.lean).

The [main selection](input/upstream/original.sha256), [Gamma selection](input/upstream/gamma-selection.sha256) and [half-plane selection](input/upstream/halfplane.sha256) describe 25 files from the two upstream projects. Of these, 22 match the original bytes. The other three have unchanged counterparts under `input/upstream/`, together with the four source files excerpted for the Fourier lemmas. The [fragment list](input/upstream/fragment.sha256) identifies all seven originals. They have the suffix `.lean.orig` and lie outside the build paths. The files keep the terms of their respective projects.

[依赖与许可表](lean/audit/Dependency.tsv)对应 12 个固定版本和六份许可文本。选用的 25 份上游库文件中有 22 份保留原始字节，三份经过摘取或适配。另在题内模块中移植了逆 Paley–Wiener 论证、横线 Cauchy 核估计和 Fourier 积分引理。七份上游原件供追溯改写，均在导入路径之外。原始文件头和第三方版权标记属于各自上游，与匿名投稿人无关。通用定理和本题估计的分工见[证明映射](MAP.md)。

## Toolchain · 工具链

Lean, Mathlib and the packages resolved by [Lake](lean/lake-manifest.json) are external dependencies. Their binaries, caches and repositories are absent from this package. For Lean see the [pinned release](https://github.com/leanprover/lean4/tree/v4.37.0-rc1) and its [licence](https://github.com/leanprover/lean4/blob/v4.37.0-rc1/LICENSE). XeLaTeX, its packages and the STIX Two, Libertinus and Fandol fonts come from the reader's TeX installation. The local theorem customization is optional. The TeX source includes a standard `amsthm` fallback.

Lean、Mathlib、Lake 所列依赖及 TeX 发行版均为外部工具。未随附其可执行文件、缓存或项目仓库。正文可用标准 `amsthm` 环境在独立 TeX 环境排版。
