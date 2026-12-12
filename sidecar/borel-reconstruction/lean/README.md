# Partial formalization · 部分形式化

The recorded Lean source snapshot is `a6a191fe0034e4514b99a17aaab7c48f31a65b01`. The [map](../MAP.md) distinguishes the local results, the conditional reduction and the analytic proof. **No complete proof of `exact_borel_reconstruction` is included.** The [model reduction](O4/Hankel/Projection.lean) has four extra hypotheses. The original placeholder challenge is excluded.

随附材料为上述固定版本的部分形式化。**整题没有 Comparator 验收结论。** [原题定义](ResearchAtlas/Atlas0062O4ExactBorelReconstruction/Definition.lean)保持不变，形式化中以 `0` 表示外标号 $1$，以正整数 $\ell$ 表示内标号 $-2\ell$。离散序列坐标从零开始，坐标 $j$ 对应节点 $j+1$。复双线性收尾与取共轭的 Hilbert 内积分开使用。

## Recorded evidence · 已有证据

* [Build.tsv](audit/Build.tsv) carries the module name, source SHA-256 and status selected from the original build index. The 73 entries comprise the statement definition, 47 modules under `O4`, 10 under `PaperLib` and 15 under `TauCeti`. The record concerns individual incremental builds. It is not a clean build of the exported tree.
* [Initial](audit/Initial.txt), [Object](audit/Object.txt), [Lateral](audit/Lateral.txt), [Reduction](audit/Reduction.txt) and [Growth](audit/Growth.txt) preserve 11, 17, 25, 17 and 26 distinct declaration checks. The reports record the imported types and the transitive axioms for those declarations. The fourth report includes the restored `Bethe.lp_norm_sq_eq_integral` signature with the `CompleteSpace` parameter. Its unused-variable linter message is expected.
* The [basis](O4/Carleman/Basis.lean), [density](O4/Bethe/Density.lean) and [sector germ](O4/Borel/Coefficient.lean) results are unconditional with the problem's own parameters. The [directional criterion](O4/Borel/Upper.lean), [angle argument](O4/Borel/Angle.lean), [sector reduction](O4/Sector/Reconstruction.lean) and [model reduction](O4/Hankel/Projection.lean) retain their stated hypotheses. In particular, a positive radius for each germ does not imply continuation down an entire Borel ray.

[模块表](audit/Build.tsv)只保留名称、源码摘要与历史状态。73 个模块有各自的增量构建记录，不能由此推断本目录已从零重建。五份记录合计 96 个不同声明。第四份包含已还原参数并单独复核的 Plancherel 引理。表中没有在研草稿、构建产物或外部工作区覆盖配置。

The [growth report](audit/Growth.txt) includes the gamma phase and sector bounds, holomorphy and inverse criteria, and the [exterior-source calculation](O4/Bethe/Exterior.lean). In particular `integral_exterior`, `zero_frequency` and `bracket_zero` require only $B>0$ and an interval density solving the prescribed equation. The projection criteria still require decay and boundary hypotheses. The report does not establish the contour identity for the actual energy.

[第五份记录](audit/Growth.txt)覆盖 Gamma 相角和余项、全纯性与旋转逆的判据，以及外源零频消去。给定 $B>0$ 和原题密度便能得到外源总积分 $-e^B/2$。投影判据仍含衰减和边界前提，尚不能据此推出实际能量的完整等式。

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
lake env lean audit/Growth.lean
```

Compare the printed types and axiom sets to the saved text files with the corresponding names. The five inspection scripts are outside the library globs. The sequence above is a replay procedure for the partial results. It does not invoke a challenge comparator.

独立副本的首次构建需可取得所锁定的公开依赖或使用相符缓存。以上命令从本目录运行，先构建库，再对照同名文本中的类型、假设与传递公理。无需私有仓库、原机器的构建目录或题面仓的二进制文件。整理审阅稿时未执行上述命令。第三方选取及其许可见[归属说明](../NOTICE.md)。
