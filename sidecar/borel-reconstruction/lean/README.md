# Complete Lean proof · 完整形式证明

[Problem 62](../input/atlas/lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Challenge.lean#L11) · [Definition](ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Definition.lean) · [Solution](Solution.lean#L112) · [Final type and axioms](audit/Final.txt#L287) · [Comparator](audit/Comparator.json) · [Mathematical correspondence](../MAP.md)

The proof establishes `ResearchAtlas.Atlas0062O4ExactBorelReconstruction.exact_borel_reconstruction` with exactly the quantifiers of the original challenge. It supplies a single perturbative basis and upper sums for all sectors. For every $B>0$ the prescribed density exists, the sector series is absolutely convergent in total degree and its sum with $-2i e^{-2B}$ is the normalized energy. No extra model, regularity or summability premise remains.

[实际解答](Solution.lean#L112)证明原题，不附加物理或解析假设。[上侧和](Solution.lean#L60)给出具体的一族函数，[能量式](Solution.lean#L64)适用于任意题定密度。主定理将四个已证前提代入[通用归约](O4/Hankel/Projection.lean#L180)。见[数学对应](../MAP.md)，其中也标明正文另证的全锐角结论、一致收缩常数和定量尾界。

## Fixed version · 固定版本

| Item | Revision or evidence |
| --- | --- |
| Atlas 62 · Exact Borel reconstruction of the O(4) finite-density ground-state energy | Private text revision `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`, 9 October 2026. [Source notes](../SOURCE.md). |
| Formal statement | `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`. [Original definition](../input/atlas/lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Definition.lean) and isolated [challenge](../input/atlas/lean/ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Challenge.lean). |
| Proof and original reports | `fad92343aa6ffa4cd594018678f6dc617a95de1a`. [Solution](Solution.lean) SHA-256 `3178aef486eb97d218a6f227e7bb2071d466c55ea571341d1a3f8e745158b680`. |
| Supplement | `9d9912d455ac3e41e9c95fd58bda5be760cb68e1`. Original upstream excerpts, [dependency table](audit/Dependency.tsv), [toolchain](audit/Toolchain.json) and [licences](../NOTICE.md). |
| Lean and export format | [Lean 4.37.0-rc1](lean-toolchain), revision `0b77e12952ad39077d80d8bd6b66d601f225c321`. Both export headers record lean4export 3.1.0 and format 3.1.0. |
| Mathlib and packages | `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` and eight transitive packages in the [Lake lock](lake-manifest.json). |

The original and imported definitions are byte-identical. The solution imports the definition through its project libraries. No proof module imports `Challenge`. The original challenge contains the placeholder `sorry` and was built separately after the solution and its axiom audit. Its [warning](audit/Challenge.txt) belongs to that input alone. The solution's [final transitive axiom list](audit/Final.txt#L287) is `propext`, `Classical.choice` and `Quot.sound`.

原定义与工程所用定义逐字节相同。原题中的占位证明仅用于独立的题面输入，见[题面构建记录](audit/Challenge.txt)。解答的导入图不含题面模块。补充归档没有更改正式 Lean 源码、类型及公理报告、导出记录或 Comparator 判定。整套项目保留 [Lake 配置](lakefile.toml) 要求的相对目录，复用时请让 `lean/` 和 `input/` 保持同级。

## Historical comparison · 原核验

The [configuration](comparator.json) names one theorem and the three permitted axioms. [Comparator 0.1.0](audit/Comparator.json) returned **`accepted`** on macOS, with `sandboxed: false`. It read the two exports described in [Export.json](audit/Export.json). The field `definition_names` is null. There was no separate list of additional definitions to compare.

| Recorded stage | Judgement | Scope · 范围 |
| --- | --- | --- |
| `compare_statements` | `success` | Statement comparison for the named theorem · 指定定理的声明比较 |
| `check_axioms` | `success` | Axiom check against the configured list · 所用公理检查 |
| `kernel_reports` → `Lean default` | `success` | Sole reported kernel · 唯一列出的内核 |
| `resolve_dependencies` | `skipped` | Inputs already exported · 比较过程中未解析依赖 |
| `build_challenge`, `build_solution` | `skipped` | The two builds took place separately · 两端在比较前各自构建 |
| `export_challenge`, `export_solution` | `skipped` | Independent exports supplied as inputs · 比较直接读取预导出文件 |

This was a default-kernel comparison of precomputed inputs. The preceding work used cached dependencies and incremental builds. The record makes no claim of a clean rebuild, a sandboxed comparison, a `--paranoid` run or an independent external kernel check. The [build index](audit/Build.tsv) preserves the module, source digest and status columns of the original table. The report files are unchanged.

原核验在 macOS 上关闭沙箱，使用预先生成的两份独立导出。报告中实际通过的是声明、公理和 Lean 默认内核三项。其余五项跳过，原因是构建与导出在此前分开完成。此前使用了缓存和增量构建。没有从零重建、沙箱运行、`--paranoid` 或其他内核复核的记录。审阅版整理过程中只读原记录并核对摘要。

| Export | Bytes | SHA-256 |
| --- | ---: | --- |
| `Challenge.ndjson` | 187785486 | `f951bb8c61f6fa73d4a560099757f5da0d57f57c1282254e23a4e99ca5d5ddb9` |
| `Solution.ndjson` | 483200509 | `ffb72bcd2a784782c6187fb360fe5950830ab93036af931e141084e56c8f783f` |

Both original byte counts and digests were checked against the raw files during preparation of the review copy. The large NDJSON files are omitted. The historical relative paths in [Export.json](audit/Export.json) identify the original run. They are unnecessary for independent reconstruction. A different digest for a new export indicates different bytes and should be investigated separately from the proof judgement.

两份原始导出的长度和散列均已与实文件核对。匿名包保留导出根列表、原命令、长度和摘要，省去两份大体积中间文件。重建时可使用自己的输出目录。新导出的散列只用于比对字节，不能替代内核判定。

## Recorded declarations · 类型与公理

There are 109 incremental module records, including the problem definition, 82 `O4` modules, 10 `PaperLib` modules, 15 `TauCeti` modules and `Solution`. The local import graph of `Solution` contains 107 of them, including `Solution` itself. The [germ](O4/Borel/Germ.lean) and separate [factorial coefficient bound](O4/Borel/Coefficient.lean) are also available independently.

| Saved report | Entries | Objects checked · 核对对象 |
| --- | ---: | --- |
| [Initial](audit/Initial.txt) | 11 | Residues, bulk algebra and uniqueness · 留数、体项和唯一性 |
| [Object](audit/Object.txt) | 17 | Basis, density and summation criteria · 两个独立定义及求和判据 |
| [Lateral](audit/Lateral.txt) | 25 | Derivative Borel germ and upper summation · 导数型 Borel 芽与上侧求和 |
| [Reduction](audit/Reduction.txt) | 17 | Gluing and conditional model reduction · 角域拼合及条件归约 |
| [Growth](audit/Growth.txt) | 26 | Gamma bounds and exterior cancellation · 增长估计与零频消去 |
| [Physical](audit/Physical.txt) | 13 | Physical Hardy traces and projections · 实际边值和两个投影 |
| [Frequency](audit/Frequency.txt) | 15 | Half-line representation · 半轴表示 |
| [Gap](audit/Gap.txt) | 21 | Positive lower bound and energy · 一致正下界和能量 |
| [Cone](audit/Cone.txt) | 27 | All coefficients and factorial remainders · 全阶系数与余项 |
| [Jump](audit/Jump.txt) | 23 | Moment jumps and source residues · 矩的轮廓差和源点留数 |
| [Ray](audit/Ray.txt) | 27 | Tilted maps and scaled entries · 射线算子与缩放条目 |
| [Final](audit/Final.txt) | 21 | Physical witnesses and full theorem · 具体见证和整题 |

Each of the 243 archived axiom lists contains just the three axioms above. There are 240 distinct declarations. The final report repeats `Carleman.actualEntry_on_cone`, `Hankel.X_gap` and `Hankel.energy_compressed` from earlier reports. Intermediate implications retain their stated hypotheses.

109 条历史构建记录和 12 份声明核对报告用途不同。后者含 243 次公理输出，去重后为 240 个声明。每条输出均只列出上述三项公理。条件引理保留各自前提，原题的完整性由最终的实例化和单独的 Comparator 判定确定。

## Independent reproduction · 独立重现

### Inspect records offline · 离线核对

From the root of an unmodified review copy, use the first command to check the complete manifest. The second uses only Python 3 and reads the saved source, dependency, licence, import, declaration and comparison records. It never calls Lean, Lake or Comparator.

```sh
shasum -a 256 -c manifest.sha256
uv run --offline --no-project python -B lean/verify.py
```

也可直接运行 `python3 -B lean/verify.py`。若已持有两份原始导出，可附加 `--exports DIR`，其中 `DIR` 指向存放两份 NDJSON 文件的目录。离线检查无法重新判定证明。

### Build the solution · 独立构建解答

For a new check on a separate system, use a fresh copy and start in `lean/`. Install elan and use the supplied toolchain and Lake lock. The first build needs the pinned public dependencies or an existing cache at exactly those revisions. The cache retrieval step is optional when they are already built. No private package or repository checkout is needed.

```sh
export LEAN_NUM_THREADS=1
lake exe cache get
lake build Solution
lake env lean audit/Final.lean
```

Compare the type and axiom set with [Final.txt](audit/Final.txt). To inspect all the auxiliary declarations as well, build `O4` and run the individual audit files. These are outside the library globs.

```sh
lake build O4
for check in audit/*.lean
do
    lake env lean "$check" || exit 1
done
```

以上命令供独立环境使用。先从 `lean/` 构建解答，对照最终类型和公理。需要其余中间声明时再构建全部 `O4` 库并逐一运行审查文件。比较原题时还需保留同级 `input/atlas/` 目录。构建解答本身不依赖题面占位证明。

### Compare the theorem · 比较原题

A fresh direct comparison on a system with supported sandboxing and access to the pinned dependencies uses `lake comparator --json` in `lean/`. It can perform stages that the recorded run skipped.

To reproduce the original split procedure on a trusted, separately reviewed copy, build the challenge separately after the solution. The following example writes new exports under `.lake/review/`, using the ordered roots in the historical record. It does not invoke Comparator.

```sh
lake build Challenge
python3 -B - <<'PY'
import json
from pathlib import Path
import subprocess

out = Path(".lake/review")
out.mkdir(parents=True, exist_ok=True)
roots = json.loads(Path("audit/Export.json").read_bytes())["roots"]
for module in ("Challenge", "Solution"):
    dest = out / (module + ".ndjson")
    with dest.open("xb") as stream:
        subprocess.run(["lake", "env", "leanexport", module, "--", *roots],
                       stdout=stream, check=True)
PY
```

The historical macOS invocation used the following options, shown with the new relative paths. The first option explicitly disables sandboxing. Use it only with trusted inputs in an appropriately isolated environment.

```sh
lake comparator --inadvisably-no-sandbox --json \
    --challenge-from-export .lake/review/Challenge.ndjson \
    --solution-from-export .lake/review/Solution.ndjson
```

直接比较和历史分步比较应分开理解。前者可在支持沙箱的独立环境运行。后者使用已导出的两份输入，上例只替换相对存放路径。历史 macOS 命令明确关闭沙箱，仅适用于已审阅且可信的独立环境。若需比对新导出的字节，可在 `lean/` 运行 `python3 -B verify.py --exports .lake/review`。整理本审阅件时没有执行上述构建、导出或比较命令。
