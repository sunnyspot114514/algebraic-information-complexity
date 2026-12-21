# 代数信息复杂度

[🇺🇸 English](README.md) | [🇨🇳 中文说明](README.zh-CN.md)

**同一个计算任务，在不同的信息表示与获取接口下，可能需要完全不同的信息成本。**

本仓库整理三个具体研究模型：结构先验下的乘法精度、理想表示的信息成本，以及在线线性信息获取。

## 1. 线性依赖限制了在线信息获取的代价

给定已知字典 D，列数 M、秩 r、零空间维数 ν=M−r。任务是字典张成的向量；查询永久保存，已有结果可免费线性组合。

**允许有限域随规模增长时，精确最小新增 Greedy 的 ν+1 上界渐近紧致。** 固定二元域也存在竞争比随 ν 线性增长的构造。已对 20 个有限字典精确枚举全部候选表示，核验前序任务的唯一最小新增购买。

| 模型 | 竞争比或保证 |
|---|---:|
| 任意单位成本线性查询 | 1 |
| 线性无关字典 | 1 |
| 单个偶数长度回路 k，单位成本 | 2−2/k |
| 一般字典、正可加成本、精确最小新增 Greedy | ≤ ν+1 |
| 可变有限域下 Greedy 最坏情形，固定 ν | 上确界 ν+1 |
| 直和分量的零空间维数 νᵢ | ≤ 1+max νᵢ |

[模型与证明](docs/ONLINE.md) · [运行日志](results/greedy.txt) · [相关文献](docs/SOURCES.md)

| 零空间维数 ν | 中心空间维数 s | Greedy | 离线最优 | 竞争比 |
|---:|---:|---:|---:|---:|
| 1 | 64 | 126 | 64 | 1.969 |
| 2 | 16 | 42 | 16 | 2.625 |
| 2 | 64 | 186 | 64 | **2.906** |
| 3 | 16 | 52 | 16 | 3.250 |

这些是构造实例的精确购买数量，不是运行速度或对最优在线算法的下界。

### 精确 Minimax 初步实验

**精确 Minimax 扩展（2026-12-19）。** 秩 3–4：61 个二元字典；秩 5：覆盖全部 **325 个有标号字典**，按坐标置换对称性化为 15 种模式。最优确定性竞争比最大值由 3/2 提高至 **5/3**。所有测试中最优平局 Greedy 与 Minimax 数值相同，但并不构成一般性定理。[方法与范围](docs/MINIMAX.md) · [秩 5 数据](results/minimax_rank5.csv)。

### 基底策略与随机化下界

单回路确定性竞争比精确为 max(1,(k−1)/ceil(k/2))。多分支构造给出任意零空间维数 ν 的随机在线竞争比下界 2−1/(ν+1)（上确界意义），九组受限博弈枚举一致。详见[证明](docs/BASIS_STRATEGIES.md)与[结果](results/multibranch.csv)。

### 层级依赖下界

利用二元 simplex 码与树状任务构造，证明所有确定性及随机在线策略的最坏竞争比均可达到 Ω(log(ν+1)) 下界。详见[证明](docs/HIERARCHICAL.md)与[有限核验](results/hierarchical.csv)；后者仅核验码距，并非完整 Minimax 实验。

### 对偶覆盖算法

通过最小不相容线性约束与在线 primal-dual 覆盖，得到多项式时间的 ν+1 竞争比算法，无需精确最小支持搜索。详见[证明](docs/DUAL_COVER.md)及[核验](results/dual_cover.txt)。

### 一般集合覆盖归约与 slack 反例（2026-12-20）

二元线性码构造从树推广到任意集合系统，零空间维数等于总关联数减去全集大小。借助经典在线集合覆盖下界，得到一族单位成本字典的确定性竞争比下界 **Ω(log²(ν+1)/log log(ν+2))**。更强的随机化推论尚待原文核验。[证明](docs/SET_COVER_EMBEDDING.md) · [有限检查](results/set_cover_embedding.txt)。

单次高斯消元可提取最小不相容回路。最大化最小剩余 slack 能改善个别实例，但在加权的零空间维数二问题中**最坏竞争比仍为 3**，即使每次选择唯一：(12A+5)/(4A+7) → 3。[证明与图结构刻画](docs/DUAL_COVER_GE.md) · [12,790 组测试及紧界构造](results/dual_cover_ge.txt)。

### 历史签名预言机

历史任务可无损压缩至其张成空间的基底。二元零度二的离线最优成本可用二次规模签名对枚举精确计算；一般零度得到 XP 算法。已与购买子集穷举交叉核验 11343 个实例。[证明](docs/SIGNATURE_ORACLE.md) · [结果](results/signature_oracle.json)

### 参数化困难性

通过多色 Clique 归约，证明一般历史任务的精确离线获取在零空间维数参数下为 W[1]-hard，即使二元简单字典与单位成本亦然。[证明](docs/PARAMETERIZED_HARDNESS.md) · [核验](results/clique_gadget.txt)

### 参数化边界

固定域下，联合参数 (ν,d)（历史任务秩 d）及 (ν,b)（正整数购买预算 b）均有精确 FPT 算法；单任务因此在 ν 下为 FPT。在线 Greedy 另有 min(d,ν+1) 保证。[证明与 ETH 条件推论](docs/PARAMETER_BOUNDARIES.md) · [核验](results/parameter_boundaries.txt)

## 2. 结构信息会改变乘法所需精度

在实数截断多项式乘法中，使用 n 次双线性乘法、精确且免费线性运算、独立最坏情形相对乘法扰动。若被截断单项式满足统一先验 |aᵢbⱼ| ≤ ε^κ，则草稿的匹配上下界为 [n+n(n−1)(1−κ)/2]L+O(1)，其中 ε=2⁻ᴸ。三阶非均匀约束进一步揭示候选瓶颈效应。

[精度复杂度证明草稿](docs/PRECISION.md)

## 3. 信息表示限制会产生编码成本差距

在有限环 (Z/2ᴺZ)[z]/(zⁿ) 中，令 d=min(N,n)。矩形精度与一般理想余类编码的最大成本比为 d；目标理想 (z−2) 给出阶梯与关联表示之间 (d+1)/2 的成本比。这里比较编码成本，不是实际观测或硬件开销。

[有限环研究笔记](docs/IDEALS.md)

## 方法与复现

Python 3.10+，只使用标准库。在仓库根目录运行：

```bash
python scripts/check_greedy.py
python scripts/check_ideals.py
python scripts/check_minimax.py
python scripts/check_multibranch.py
python scripts/check_hierarchical.py
python scripts/check_dual_cover.py
python scripts/check_dual_cover_ge.py
python scripts/check_set_cover_embedding.py
python scripts/check_signature_oracle.py
python scripts/check_clique_gadget.py
python scripts/check_parameter_boundaries.py
python scripts/check_minimax_rank5.py
```

前者穷举 20 个字典的核余类表示并检查模秩；后者验证 96 个目标精度剖面与六个求值商环。[Greedy 日志](results/greedy.txt) · [有限环日志](results/ideals.txt)

| 文件 | 用途 |
|---|---|
| [docs/ONLINE.md](docs/ONLINE.md) | 在线模型、界限与证明 |
| [docs/PRECISION.md](docs/PRECISION.md) | 双线性构造与证明审计 |
| [docs/IDEALS.md](docs/IDEALS.md) | 有限环、匹配对偶、编码成本 |
| [docs/SOURCES.md](docs/SOURCES.md) | 文献边界与开放问题 |
| [docs/ROADMAP.md](docs/ROADMAP.md) | 后续研究计划 |

## 研究背景

受 OpenAI 算术张量几何启发，本研究探索信息表示与获取约束如何影响计算成本。与信息复杂度、精度传播和编码理论的联系见[相关文献](docs/SOURCES.md)。

## 局限性

- 当前是研究档案，非同行评议论文或形式化证明证书。
- 证明草稿仍需独立审计，有限枚举不构成渐近证明。
- 精度传播、信息复杂度、函数压缩、多项式函数计数及在线网络设计已有成熟理论；具体界限的原创性仍待核查。
- Greedy 假设能精确求解最小新增购买集合，竞争比不代表多项式运行时间。
- 编码、获取和算术成本是不同量，不主张硬件性能收益。
