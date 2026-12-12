# Partial formalization · 部分形式化

The recorded Lean source snapshot is `8057b12851df35bc9a2c39182f5a1775953947f2`. The [map](../MAP.md) distinguishes the local results, the conditional reduction and the analytic proof. **No complete proof of `exact_borel_reconstruction` is included.** The [model reduction](O4/Hankel/Projection.lean) has four extra hypotheses. The original placeholder challenge is excluded.

随附材料为上述固定版本的部分形式化。**整题没有 Comparator 验收结论。** [原题定义](ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Definition.lean)保持不变，形式化中以 `0` 表示外标号 $1$，以正整数 $\ell$ 表示内标号 $-2\ell$。离散序列坐标从零开始，坐标 $j$ 对应节点 $j+1$。复双线性收尾与取共轭的 Hilbert 内积分开使用。

## Recorded evidence · 已有证据

* [Build.tsv](audit/Build.tsv) carries the module name, source SHA-256 and status selected from the original build index. The 70 entries comprise the statement definition, 44 modules under `O4`, 10 under `PaperLib` and 15 under `TauCeti`. The record concerns individual incremental builds. It is not a clean build of the exported tree.
* [Initial](audit/Initial.txt), [Object](audit/Object.txt), [Lateral](audit/Lateral.txt) and [Reduction](audit/Reduction.txt) preserve 11, 17, 25 and 17 distinct declaration checks. The reports record the imported types and the transitive axioms for those declarations. The final report includes the restored `Bethe.lp_norm_sq_eq_integral` signature with the `CompleteSpace` parameter. Its unused-variable linter message is expected.
* The [basis](O4/Carleman/Basis.lean), [density](O4/Bethe/Density.lean) and [sector germ](O4/Borel/Coefficient.lean) results are unconditional with the problem's own parameters. The [directional criterion](O4/Borel/Upper.lean), [angle argument](O4/Borel/Angle.lean), [sector reduction](O4/Sector/Reconstruction.lean) and [model reduction](O4/Hankel/Projection.lean) retain their stated hypotheses. In particular, a positive radius for each germ does not imply continuation down an entire Borel ray.

[模块表](audit/Build.tsv)只保留名称、源码摘要与历史状态。70 个模块有各自的增量构建记录，不能由此推断本目录已从零重建。四份记录合计 70 个不同声明。最后一份包含已还原参数并单独复核的 Plancherel 引理。表中没有在研草稿、构建产物或外部工作区覆盖配置。

The historical module count and the declaration count happen to agree. A module may contribute several declarations or none to these reports. The reports are fixed at `efa0504cc6b4a9f51c21d0d67f09e48f6077e7cd`. Four later files have module-level records only here. They are [Phase](O4/Gamma/Phase.lean), [Sector](O4/Gamma/Sector.lean), [HalfPlane](O4/Gamma/HalfPlane.lean) and the unchanged [SectorBounds](TauCeti/Analysis/Complex/SectorBounds.lean). No later draft enters the snapshot.

模块数和记录中的声明数恰好相同，二者没有逐一对应关系。四份声明记录之后收入的四个模块只列单项编译证据。

## Independent replay · 独立重现

Use elan with [Lean 4.37.0-rc1](lean-toolchain) and the supplied [Lake configuration](lakefile.toml) and [dependency lock](lake-manifest.json). Mathlib is fixed at `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`. The first build needs network access to the pinned public dependencies or a matching existing cache. Only this directory and its contents are required for the Lean part. In a standalone copy run the following from the directory containing `lakefile.toml`.

```sh
export LEAN_NUM_THREADS=1
lake exe cache get
lake build O4 ResearchAtlas PaperLib TauCeti
lake env lean audit/Initial.lean
lake env lean audit/Object.lean
lake env lean audit/Lateral.lean
lake env lean audit/Reduction.lean
```

Compare the printed types and axiom sets to the saved text files with the corresponding names. The four inspection scripts are outside the library globs. The sequence above is a replay procedure for the partial results. It does not invoke a challenge comparator.

独立副本的首次构建需可取得所锁定的公开依赖或使用相符缓存。以上命令从本目录运行，先构建库，再对照同名文本中的类型、假设与传递公理。无需私有仓库、原机器的构建目录或题面仓的二进制文件。整理审阅稿时未执行上述命令。第三方选取及其许可见[归属说明](../NOTICE.md)。
