# 审阅交接

2026 年 12 月 12 日 UTC。本文用于仓内续接，未列入匿名压缩包。此版沿用上次审阅稿 `6fa6a70f2d4ae0fd53528327a09090bdc2290db1` 的正文第 1 至 6 节，更新第 7 节和两份说明。匿名成稿、证明映射和复现入口见 [README](README.md)。两种语言共用数学源码，符号、方程、引理和引文可分别核对。论文为待独立审阅的数学证明稿。没有公开发布、推送或变更远程配置。

## 版本

* 原题以 Atlas 62 非公开题面版本 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5` 和 [原始输入](../../research/o4-exact-borel-reconstruction/input/62-o4-exact-borel-reconstruction.md) 为准。四份 PDF 均保留原题题号、题名、版本、形式陈述与证明版本。题库条目不设登录链接，学术引用保留公开论文。核对了研究登记快照 `04c8d54a0360cb69a1a367f75580c1c4d5343076` 的 `problem/o4-borel-62/status.toml`。其中的 Proof 是研究登记值，不等于外部审稿或形式化验收。
* [原稿](../../research/o4-exact-borel-reconstruction/output/result.md) 与四份推导取自 `36972121b95caf69be0a5feaf1433a4e03422618`。本次核稿时原单元无后续内容差异。BBV 2025 第二版的所用 TeX 文件 SHA-256 为 `f4c3ee303ec0d827598bea6fb55d86c8bc6eb2be32dcc327f626f9437f3069c5`。查重、文献与版本歧义见 [SOURCE](SOURCE.md)。
* 补充推导取自 `0ddd86e08ecb575aa6f2bcdeac0f9b4c3752d7f2` 的[桥接补证](https://github.com/TheorySwampland/o4-sigma-model--lean/blob/main/research/o4-exact-borel-reconstruction-lean/work/BRIDGE.md)、[物理投影](https://github.com/TheorySwampland/o4-sigma-model--lean/blob/main/research/o4-exact-borel-reconstruction-lean/draft/Bethe/Physical.md)与[象限估计](https://github.com/TheorySwampland/o4-sigma-model--lean/blob/main/research/o4-exact-borel-reconstruction-lean/draft/Carleman/Quadrant.md)。这些材料的使用限于数学推导，正式编译证据单列。相对链接指向继续更新的工作区，历史引用以上述提交为准。
* 对照的审查资料为 `lean/screen/core.md` 与 `lean/review/solved-core.md`，所读快照的 SHA-256 依次为 `26993b3641703bd6aff098ac52660c9614a0c9f4f9096f94b3447262ee709e9d`、`4e294e44297693d965a1b7e2864eeafcb7004c1fed7e72219a60580c73c83334`。题面及完整形式化版本见 [Lean 说明](lean/README.md) 和 [MAP](MAP.md)。
* 原题声明固定在 `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`。后续登记 `6075d18f74b1de0a0e95d4037415c7732f467233` 将 Lean 证明标为 Verified，文献仍为 Proposed proof。两次提交的原题、定义、工具链和依赖锁相同。另已逐字节比对 `41b69a05` 和 `7ef5dba1` 的两份 Lean 输入。
* [完整解答](lean/Solution.lean#L112)及三份原始记录取自 `fad92343aa6ffa4cd594018678f6dc617a95de1a`，其中 `output/` 树为 `bbd5e229749e10aeb9e97d012fcbd57ce12c2a33`。证明和物理公式的入口见研究单元的[证明索引](https://github.com/TheorySwampland/o4-sigma-model--lean/blob/main/research/o4-exact-borel-reconstruction-lean/output/PROOF.md)。[Comparator](lean/audit/Comparator.json)、[Export](lean/audit/Export.json)、[Final](lean/audit/Final.txt) 均按原始字节收录。
* 补充归档固定在 `9d9912d455ac3e41e9c95fd58bda5be760cb68e1`，其上游 220 项清单的 SHA-256 为 `3a26a787eda49581dbf7d7315bca3ee36dfd21e127fa2b3dea8f4ceac04000f2`。`0bb3fcfa069d91d3e21c7519b3f75a7b5ddd5e13` 仅补记离线核对。正式源码、类型、公理、原核验报告与首次交付一致。对照 Git 对象及补充清单筛入 162 项，其中 [Build.tsv](lean/audit/Build.tsv) 只保留原表模块名、源文件 SHA-256 和状态，其余保留字节。另附适配本包路径的[离线核对程序](lean/verify.py)。弃用原工作空间的无关私有依赖配置。

## 形式化范围

* 题定 $p$ 和整族上侧和在量化 $B$ 之前固定。原题要求充分小的正角产生同一函数芽，初始区间可依方向而变。物理轮廓固定为 $1+i$。`physicalEdge_upper`、`physicalModel_valid`、`physicalModel_matches`、`physicalModel_edge` 已分别提供条件归约所需的四项前提。对每个 $B>0$ 得到题定的密度、按总阶绝对收敛和含 $-2i e^{-2B}$ 的复等式。
* 原验证在 macOS 上关闭沙箱，默认 Comparator 读取题面和解答的两份预导出。声明比较、公理核对、唯一列出的 Lean 默认内核均通过，总判定为 `accepted`。依赖解析、题面构建、解答构建、题面导出、解答导出五项在该次比较中跳过。两端分别构建和导出，复用已有缓存。未做干净重建、沙箱验证或 `--paranoid` 检查。
* 109 个增量编译模块中，整题实际导入图含 `Solution` 在内共 107 个。另两项为 `O4.Borel.Germ` 和 `O4.Borel.Coefficient`。12 份公理报告共 243 次，去重后 240 个声明，只列 `propext`、`Classical.choice`、`Quot.sound`。题面占位警告在 [Challenge](lean/audit/Challenge.txt)，解答没有导入该模块。
* [第 7 节](tex/scope.tex) 式 (7.1) 补明半轴投影与正文两次 Cauchy 投影的关系。形式证明确立 $I+X_B\ge(1-1/\sqrt{2})I$ 及逐 $B$ 严格收缩。正文的所有上侧锐角、一致 $1/\sqrt2$ 收缩、$4/5$ 指数和式 (1.9) 的显式尾界均超出原题判定。第 6 节直接转动含 $Q$ 的被积函数，形式证明转动核、向量和标量的三类矩，不能声称逐行形式化。

## 论文增量

1. [第 1 节](tex/opening.tex) 固定完整加权基和有序分拆。低频窗给物理解的独立存在唯一性。$4^z$、指数权、导数型 Borel 核与射线切向量全部保留。
2. [第 3 节](tex/local.tex) 在固定实半轴上对复尺度作全纯延拓，逐阶和实际标量分别用实伸缩确定。原来的点态 $O(|z|^{-1/2})$ 不足以推出平方可积性，另给出跨射线 Schur 界。每个方向的初始区间可以不同。
3. [第 2 节](tex/kernel.tex) 以 Euler 乘积的辐角积分给四分之一圆弧界。[第 4 节](tex/operator.tex) 在测试函数二次型中转动射线，将相角界用于实部并再次用于实部与虚部之和，得到 $V_BV_B^*\le I+X_B$ 和统一收缩常数 $1/\sqrt2$。这里用测试函数消去大弧，未把无测试因子的虚轴积分当作普通绝对收敛积分。
4. [第 5 节](tex/sector.tex) 用有限秩截断识别每个 Taylor 系数，并用三圆定理将解析生成函数控制到 $|\lambda|\le e^{2B/5}$。由 $s_\ell/(2\ell-1)^2=s_\ell-s_{\ell-1}$ 求端点范数界，式 (5.7) 写出统一常数。Parseval 给绝对尾和界。所取指数便于陈述，不声称最优，也不外推到 $B=0$。
5. [第 6 节](tex/physical.tex) 固定源标号 $1$，用零频积分先消常数，再在虚轴上做相反方向的 Cauchy 投影。在半径 $2N+1$ 的闭右半圆上统一估计外弧。直接算 $RQ$ 在 $1$ 处的延拓值，避免交换标号极限和无穷求和。在点态方程中先取样，再对有界积分泛函使用 $L^2$ 展开。

## 单语成品与恢复

四个独立入口共用 [style.tex](tex/style.tex) 的 `\bi{中文}{English}`，由 `\ifChinese` 仅选一支。`\ifBrief` 决定标题及说明样式。论文由 [article.tex](tex/article.tex) 引入各节，说明由 [significance.tex](tex/significance.tex) 排版，题面版本条目共用 [atlas.tex](tex/atlas.tex)。本目录保留合写 TeX，未另作源文件拆分。

| 成品 | 入口 | 宏 | 页数 |
| --- | --- | --- | ---: |
| [中文论文](output/pdf/paper-zh.pdf) | [paper-zh.tex](tex/paper-zh.tex) | `\Chinesetrue`、`\Brieffalse` | 17 |
| [英文论文](output/pdf/paper-en.pdf) | [paper-en.tex](tex/paper-en.tex) | `\Chinesefalse`、`\Brieffalse` | 18 |
| [中文说明](output/pdf/significance-zh.pdf) | [significance-zh.tex](tex/significance-zh.tex) | `\Chinesetrue`、`\Brieftrue` | 2 |
| [英文说明](output/pdf/significance-en.pdf) | [significance-en.tex](tex/significance-en.tex) | `\Chinesefalse`、`\Brieftrue` | 2 |

本机一次调用一个入口。在本目录运行，例如

```sh
sh build.sh paper-en
```

## 校验与封装

* 211 组双语正文块的行内数学与引用一致，显示公式直接共用。两份全文各有 79 个标签、9 项文献、15 个不同网址。说明各有 4 项文献、3 个不同网址。中英标签编号、引用顺序与链接目标各自相同。英文 PDF 正文与属性不含汉字。中文按语种出稿，保留英文文献原题和专名。题库均为无链接文字。
* 四份编译日志均无未定义引文或引用、缺字、溢出或字体替代警告。字体均内嵌。检查了文本边界、文档属性、匿名性和单语输出，未逐页目检。文档时间固定为 2026 年 12 月 12 日 UTC 零时。解包副本隔离用户级 TeX 和 latexmk 配置后，四个入口均用标准 `amsthm` 通过，页数、标签、引文和网址与本机样式分别相同。两篇论文的字体样式或折行可不同，重排得到的 PDF 无须逐字节重合。
* 本次没有运行 Lean、Lake、导出器或 Comparator。逐字节比对声明与三个原报告，另只读核对两份已有 NDJSON 的长度和 SHA-256。原记录的导出参数与散列均保留，两份约 640 MiB 的中间文件不随包分发。复用项目中 25 份选用文件有 22 份与上游原文一致。随附 7 份原始对照文件、6 份许可、12 项依赖登记和必要的第三方署名，见 [NOTICE](NOTICE.md)。
* 匿名包仅含 [manifest.sha256](manifest.sha256) 正列的文件和清单本身，未纳入本交接、构建日志、缓存、Git 历史和本地账号。已核对 191 个包内相对链接。从未修改的全新解包副本复现时运行下面的命令。修改稿件后先审查新增路径，重算清单，再生成新 ZIP。

```sh
shasum -a 256 -c manifest.sha256
uv run --offline --no-project python -B lean/verify.py
uv run --offline --no-project python -B archive.py
```

[匿名审阅 ZIP](output/borel-reconstruction.zip) 共 191 项，解包后 190 个清单文件均通过校验。使用解包副本重建归档后字节一致。

* ZIP SHA-256 为 `1b6e3f9b275dcad5a0d57c3fd07aefc9d92998c9a355b2d2f1ced56f9378d673`。
* 清单 SHA-256 为 `dd0fe25e87008b43f8983c88acb7b6545ebc79f0a8b6fc071d66077c707a95a4`，属交付时；此后撤销全机锁只更新了清单中 `build.sh` 一行。
