# 审阅交接

2026 年 12 月 12 日 UTC。本文用于仓内续接，未列入匿名压缩包。匿名成稿、证明映射和复现入口见 [README](README.md)。两种语言共用数学源码，符号、方程、引理和引文可分别核对。论文为待独立审阅的数学证明稿。没有公开发布、推送或变更远程配置。

## 版本

* 原题以 Atlas 62 非公开题面版本 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5` 和 [原始输入](../../research/o4-exact-borel-reconstruction/input/62-o4-exact-borel-reconstruction.md) 为准。匿名材料仅保留原题书目信息与版本，公开文献链接指向论文。核对了研究登记快照 `04c8d54a0360cb69a1a367f75580c1c4d5343076` 的 `problem/o4-borel-62/status.toml`。其中的 Proof 是研究登记值，不等于外部审稿或形式化验收。
* [原稿](../../research/o4-exact-borel-reconstruction/output/result.md) 与四份推导取自 `36972121b95caf69be0a5feaf1433a4e03422618`。本次核稿时原单元无后续内容差异。BBV 2025 第二版的所用 TeX 文件 SHA-256 为 `f4c3ee303ec0d827598bea6fb55d86c8bc6eb2be32dcc327f626f9437f3069c5`。查重、文献与版本歧义见 [SOURCE](SOURCE.md)。
* 补充推导取自 `0ddd86e08ecb575aa6f2bcdeac0f9b4c3752d7f2` 的[桥接补证](../../research/o4-exact-borel-reconstruction-lean/work/BRIDGE.md)、[物理投影](../../research/o4-exact-borel-reconstruction-lean/draft/Bethe/Physical.md)与[象限估计](../../research/o4-exact-borel-reconstruction-lean/draft/Carleman/Quadrant.md)。这些材料的使用限于数学推导，正式编译证据单列。相对链接指向继续更新的工作区，历史引用以上述提交为准。
* 对照的审查资料为 `lean/screen/core.md` 与 `lean/review/solved-core.md`，所读快照的 SHA-256 依次为 `26993b3641703bd6aff098ac52660c9614a0c9f4f9096f94b3447262ee709e9d`、`4e294e44297693d965a1b7e2864eeafcb7004c1fed7e72219a60580c73c83334`。题面及局部形式化版本见 [Lean 说明](lean/README.md) 和 [MAP](MAP.md)。
* 形式化封存版本为 `6f719fafd9fd0a1c0ddaf3c102569d79a0bbc576`，原始 output 树对象为 `b019b50dfa2078ad210dd90ed47a8797215d324f`。只选定义、库、审查脚本、配置、许可和既有核验文本。先前 `efa0504` 记录的 70 条声明包括保留四项物理前提的条件归约。新增 Growth 记录的 26 条包括实际密度给出外源积分和零频消去。此前的 Plancherel 源码差异已恢复并复核。Physical 记录新增 13 条，已从独立密度证明实频投影至式 (6.6)，含能量公式。式 (6.7) 的旋转与留数重构仍属解析证明。本版区分 75 个模块的增量编译记录与 109 个指定声明的公理表，不推断整题已验。

## 论文增量

1. [第 1 节](tex/opening.tex) 固定完整加权基和有序分拆。低频窗给物理解的独立存在唯一性。$4^z$、指数权、导数型 Borel 核与射线切向量全部保留。
2. [第 3 节](tex/local.tex) 在固定实半轴上对复尺度作全纯延拓，逐阶和实际标量分别用实伸缩确定。原来的点态 $O(|z|^{-1/2})$ 不足以推出平方可积性，另给出跨射线 Schur 界。每个方向的初始区间可以不同。
3. [第 2 节](tex/kernel.tex) 以 Euler 乘积的辐角积分给四分之一圆弧界。[第 4 节](tex/operator.tex) 在测试函数二次型中转动射线，将相角界用于实部并再次用于实部与虚部之和，得到 $V_BV_B^*\le I+X_B$ 和统一收缩常数 $1/\sqrt2$。这里用测试函数消去大弧，未把无测试因子的虚轴积分当作普通绝对收敛积分。
4. [第 5 节](tex/sector.tex) 用有限秩截断识别每个 Taylor 系数，并用三圆定理将解析生成函数控制到 $|\lambda|\le e^{2B/5}$。由 $s_\ell/(2\ell-1)^2=s_\ell-s_{\ell-1}$ 求端点范数界，式 (5.7) 写出统一常数。Parseval 给绝对尾和界。所取指数便于陈述，不声称最优，也不外推到 $B=0$。
5. [第 6 节](tex/physical.tex) 固定源标号 $1$，用零频积分先消常数，再在虚轴上做相反方向的 Cauchy 投影。在半径 $2N+1$ 的闭右半圆上统一估计外弧。直接算 $RQ$ 在 $1$ 处的延拓值，避免交换标号极限和无穷求和。在点态方程中先取样，再对有界积分泛函使用 $L^2$ 展开。

## 校验与恢复

* 最终中文全文 16 页，英文全文 17 页，重要性说明各 2 页。全文各有 78 个交叉引用标签、9 项文献，说明各有 3 项文献。两语标签与编号、引文次序和链接目标分别相同。对 205 组双语块核对了行内公式与引用，显示公式直接共用。
* 四份最终编译日志无未定义引用、未定义引文、缺字、溢出或字体替代告警。检查过内嵌字体、文本边界、PDF 属性、网址和文本匿名性。没有逐页目检。PDF 生成时间统一使用审阅日 UTC 零时，便于重建。
* 代码复用保留原声明与版权信息，包括上游 SectorBounds 文件的原始来源标记。匿名包未包含私人通信、编译路径日志、绝对路径或投稿人署名。

* 源码的默认入口为 `tex/paper-en.tex`、`tex/paper-zh.tex`、`tex/significance-en.tex` 和 `tex/significance-zh.tex`。本地单份构建使用 [build.sh](build.sh) 中的 `TEX_LOCK` 分支，保持共享锁及低优先级。复用时从本目录调用，例如下面一行。不要外层重复套锁。
* 在不加载用户级 TeX 路径和 latexmk 设置的副本内另测两种语言的全文。标准 `amsthm` 分支单独可编译，主定理及全部标签编号与本机样式相同。两种语言均以相同的标签和参考文献顺序为准，页码可不同。
* 没有为稿件调用 Lean、Lake 或 Comparator。检查仅涉及已有文本、类型、记录的公理集合、源码哈希、引用和许可。若有新形式化结果，先比较新快照的 `output/` 和 `work/check/`，按已验收模块更新整份版本清单与映射。不得将候选稿移入本套材料。

```sh
TEX_LOCK="$(cd ../../../../research-discussion/zoo/resource && pwd)/tex.lock" sh build.sh paper-en
```

匿名包以 `manifest.sha256` 正列的文件和清单自身为唯一内容，不包含本说明、构建缓存或本地工作区状态。核对命令为 `shasum -a 256 -c manifest.sha256`。在原件未改动时执行 `uv run --no-project python -B archive.py` 即可重建 `output/borel-reconstruction.zip`。更新稿件后，先核对本清单所列相对路径，再重新计算变更文件的摘要。

本版压缩包共 121 项，SHA-256 为 `d2ebc9053b30e40536cc6cb119c5f3b71dd11d873da16daa378f05bcda4910d9`。将归档解出后逐项校验 120 个文件及清单，再从独立副本按脚本生成相同字节的压缩包。引用核对后，论文的 15 个不同网址和说明的 3 个不同网址均无私有题面入口。
