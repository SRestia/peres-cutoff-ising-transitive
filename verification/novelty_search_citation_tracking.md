# Peres 截断猜想独立查新报告

**检索日期：2026 年 12 月 12 日**  
**检索方式：前向引文追踪、论文全文核查及补充关键词检索**

## 一、核心结论

**最终判定：no prior proof found（未发现已有完整证明）。**

截至本次检索，在实际取得并审查的文献中，未发现任何论文完整证明或反驳 Levin–Luczak–Peres 的 Conjecture 1。

已知结果覆盖了完全图、特定多分图、固定维离散环面、具有适当体积增长和对数 Sobolev 常数的图，以及满足显式充分高温条件的一般图。但尚未找到仅由顶点传递性和 \(O(n\log n)\) 混合时间推出截断的通用定理。

本次查新最重要的三个发现如下。

1. **Pedrotti–Salez（2026）已经建立非常接近目标的普适截断判据。** 其非平衡 Poincaré 常数仍需要额外控制，不能直接以平衡态谱隙代替。
2. **Shuo Zhang（2026 年 12 月 11 日修订）已经证明传递图上快速混合、快速松弛和有界磁化率之间的等价性。** 这是目标猜想的重要前置结果，但该论文没有证明截断。
3. **Salez（2025）的综述仍将快速混合区域内的 Ising 截断列为公开问题。** 其 Problem 2.8 与本题高度重叠。

因此，若 作者能在一般顶点传递图上完成从快速混合到非平衡 Poincaré 控制的桥接，或通过其他方法直接证明截断，本次引文查新支持其具有实质性的研究新颖性。

---

## 二、原始猜想与检索范围

### 2.1 原始文献

David A. Levin, Malwina J. Luczak, Yuval Peres, *Glauber dynamics for the mean-field Ising model: cut-off, critical power law, and metastability*, Probability Theory and Related Fields **146** (2010), 223–265。

- [arXiv:0712.0790 原文](https://arxiv.org/pdf/0712.0790)
- [Springer 期刊页面](https://link.springer.com/article/10.1007/s00440-008-0189-z)
- DOI：`10.1007/s00440-008-0189-z`

已直接核对原文第 3 页、§1.2 的 Conjecture 1。

设 \(G_n\) 是一列具有 \(n\) 个顶点的顶点传递图。若其铁磁 Ising 模型单点热浴 Glauber 动力学满足

\[
t_{\mathrm{mix}}^{(n)}(1/4)=O(n\log n),
\]

则该动力学呈现总变差截断，即对任意固定 \(0<\varepsilon<1/2\)，

\[
\frac{t_{\mathrm{mix}}^{(n)}(\varepsilon)}
{t_{\mathrm{mix}}^{(n)}(1-\varepsilon)}
\longrightarrow 1.
\]

原文将该猜想归于第三作者 Yuval Peres。

**值得特别注意的是，原始猜想没有明确加入最大度一致有界的假设。** 因此，只证明有界度图、固定维格点或某个显式高温区域的结果，都不能直接认定为完整解决。

### 2.2 本次判定标准

本次查新将下列结果视为潜在完整解决方案。

- 直接证明上述猜想。
- 证明覆盖上述猜想的更一般截断定理。
- 若干已发表或公开的定理可以直接组合，且组合过程中无需新的实质性数学论证。
- 构造满足全部假设但不发生截断的反例。

对于连续时间动力学，采用每个顶点更新率为 \(1\) 的归一化。其对应的快速混合尺度为 \(O(\log n)\)。

---

## 三、引文数据库与筛查计数

### 3.1 六组指定引文的实际检索结果

已使用 Semantic Scholar Graph API 和 OpenAlex Works API 获取前向引文。

Semantic Scholar 对原始论文使用了简报指定的 API，其他部分论文在 arXiv 标识符查询返回 HTTP 429 后，改用相应期刊 DOI 成功取得引文。

OpenAlex 同时使用 arXiv DOI、期刊 DOI 和标题核对作品身份，并启用了 `include_xpac=true`，以扩大对预印本及学位论文的覆盖。

| 被引论文 | Semantic Scholar 全部记录 | OpenAlex 实际取得记录 | 年份筛选 | S2 筛查数 | OA 筛查数 | 合并初筛条目 |
|---|---:|---:|---|---:|---:|---:|
| LLP，0712.0790 | 173 | 146 | 2019 至今 | 73 | 79 | 97 |
| Lubetzky–Sly，1401.6065 | 56 | 60 | 2022 至今 | 25 | 40 | 40 |
| Lubetzky–Sly，1202.4246 | 31 | 35 | 2022 至今 | 6 | 16 | 16 |
| Salez，2102.05597 | 66 | 77 | 全部年份 | 66 | 77 | 85 |
| Pedrotti–Salez，2607.05345 | 0 | 4 | 全部年份 | 0 | 4 | 4 |
| Bauerschmidt–Dagallier，2202.02301 | 33 | 41 | 全部年份 | 33 | 41 | 40 |
| **合计** | **359** | **363** | | **203** | **257** | **282** |

**计数说明**

- 共筛查 **460 条符合年份条件的数据库引文记录**。
- 282 是各组内部初步合并后的条目数之和。不同被引论文之间存在大量交叉引文，不能解释为 282 篇互不重复的论文。
- 初步合并依据为 arXiv ID、DOI 和归一化标题。部分会议版、期刊版、标题变更及错误匹配仍需人工识别，因此保留数据库原始筛查数作为主要可复核计数。
- 对指定年份的三组引文，另检查了缺失年份记录及较早预印本可能对应的较晚出版版本。
- 所有 Semantic Scholar 成功返回的引文列表均未超过单页 1000 条，未出现需要继续请求的 `next` 分页字段。OpenAlex 各组均未超过单页 200 条。

### 3.2 可复核数据库入口

| 论文 | Semantic Scholar 引文接口 | OpenAlex 引文接口 |
|---|---|---|
| LLP | [S2 引文](https://api.semanticscholar.org/graph/v1/paper/arXiv:0712.0790/citations?fields=title,year,externalIds&limit=1000) | [W2005219875](https://api.openalex.org/works?filter=cites:W2005219875&include_xpac=true&per_page=200) |
| LS 信息渗流 | [S2 引文](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1090/jams/841/citations?fields=title,year,externalIds&limit=1000) | [W1906977363](https://api.openalex.org/works?filter=cites:W1906977363&include_xpac=true&per_page=200) |
| LS 一般自旋系统 | [S2 引文](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1002/cpa.21489/citations?fields=title,year,externalIds&limit=1000) | [W2049328343](https://api.openalex.org/works?filter=cites:W2049328343&include_xpac=true&per_page=200) |
| Salez | [S2 引文](https://api.semanticscholar.org/graph/v1/paper/DOI:10.4171/jems/1348/citations?fields=title,year,externalIds&limit=1000) | [W3126232430](https://api.openalex.org/works?filter=cites:W3126232430&include_xpac=true&per_page=200) |
| Pedrotti–Salez | [S2 引文](https://api.semanticscholar.org/graph/v1/paper/arXiv:2607.05345/citations?fields=title,year,externalIds&limit=1000) | [W7167629675](https://api.openalex.org/works?filter=cites:W7167629675&include_xpac=true&per_page=200) |
| Bauerschmidt–Dagallier | [S2 引文](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1002/cpa.22172/citations?fields=title,year,externalIds&limit=1000) | [W4387665844](https://api.openalex.org/works?filter=cites:W4387665844&include_xpac=true&per_page=200) |

### 3.3 全文核查覆盖

| 引文组 | 实际核查情况 |
|---|---|
| LLP | 标题关键词命中 46 个初筛条目，人工合并重复的 Stein 方法论文后为 45 项。其中 44 项取得全文，1 项取得题录和摘要。另检查了标题未命中但内容可能相关的论文。 |
| LS 1401.6065 | 40 个合并条目中取得至少 37 项对应全文，包括 36 篇 arXiv 论文及 Tran 的博士论文。 |
| LS 1202.4246 | 16 个合并条目中取得至少 15 项对应全文。 |
| Salez | 85 个合并条目中取得至少 76 项对应全文，剩余条目按标题和可用摘要筛查。 |
| Pedrotti–Salez | OpenAlex 的 4 篇全部取得全文，并通过补充检索发现另 1 篇明确引用该文的预印本。 |
| Bauerschmidt–Dagallier | 进一步合并会议摘要和期刊版本后，取得 39 份不同的对应全文，全部进行 cutoff 及其拼写变体检索。 |

全文取得表示打开并提取了论文正文，随后针对摘要、定理、相关章节、关键词上下文及参考文献核查。没有逐行审计所有论文的证明。

---

## 四、第一组——引用 LLP 原始论文的研究

### 4.1 真正构成猜想部分解决的论文

| 文献 | 已有结果及与目标的差距 |
|---|---|
| Levin–Luczak–Peres，[0712.0790](https://arxiv.org/pdf/0712.0790) | 原论文证明完全图上固定高温参数 \(\beta<1\) 的截断，窗口为 \(O(n)\)。一般传递图仍是猜想。 |
| Ding–Lubetzky–Peres，[0806.1906](https://arxiv.org/pdf/0806.1906) | 给出 Curie–Weiss 模型随温度变化的完整混合相图，包括临界窗口内无截断的结果。临界窗口的混合时间超过本题假设。 |
| Heejune Kim，[2102.05279](https://arxiv.org/pdf/2102.05279) | 证明完全多分图在高温时的截断及 \(O(n)\) 窗口。等大小分部包含顶点传递特例，依赖固定分块结构。 |
| Seoyeon Yang，[2112.04976](https://arxiv.org/pdf/2112.04976) | 证明一般固定分量数的分块 Ising 模型的高温截断与临界相变，依赖有限维分块磁化强度投影。 |
| Karageorgiou–Prodromidis，[2510.18793](https://arxiv.org/pdf/2510.18793) | 给出高温 Curie–Weiss 截断极限轮廓，进一步精化完全图结果。 |
| Johan Jonasson，[2610.08103](https://arxiv.org/pdf/2610.08103) | 建立平均场 Gibbs–Ornstein–Uhlenbeck 方法。Proposition 4.10 覆盖固定正则基图的等块膨胀图，尚不覆盖一般传递图。 |
| Can–van der Hofstad–Kumagai，[1912.07798](https://arxiv.org/pdf/1912.07798) | 退火随机正则图模型具有截断结果，淬火情形主要得到混合上下界。随机正则性不能替代顶点传递性。 |

其中，**Jonasson 的 2026 年结果是本组最值得新增引用的论文之一**。它扩大了可处理的稠密图族，但仍利用固定维度的磁化强度描述及平均场结构。

### 4.2 更新机制、初始化或模型不同的近似命中

| 文献 | 未解决本题的原因 |
|---|---|
| Lubetzky–Sly，[1701.06042](https://arxiv.org/pdf/1701.06042) | 研究一维 Ising 模型的特殊快速初态。 |
| Sanghak Jeon，[2307.10127](https://arxiv.org/pdf/2307.10127) | 完全图上的随机化系统扫描更新，包含特定批量更新机制。 |
| Blanca–Tahmidur，[2607.09841](https://arxiv.org/pdf/2607.09841) | 平均场 Potts 模型的固定顺序扫描动力学。 |
| Samanta–Mukherjee–Zhang，[2412.16952](https://arxiv.org/pdf/2412.16952) | 研究 \(p\)-spin Curie–Weiss 模型的混合相与亚稳态，存在多体相互作用。 |
| Mun，[2211.11463](https://arxiv.org/pdf/2211.11463) | 研究 \(q\geq3\) 的多分量平均场 Potts 模型。 |
| Kim–Lee，[2602.19545](https://arxiv.org/pdf/2602.19545) | 低温 Curie–Weiss–Potts 混合渐近，研究模型和温度区域均有额外限制。 |
| He–Lok，[2404.18778](https://arxiv.org/pdf/2404.18778) | 利用收缩型 Glauber 动力学进行 Potts 分布近似，没有推出一般截断。 |
| Gheissari–Sinclair，[2106.11296](https://arxiv.org/pdf/2106.11296) | 低温 Ising 的特殊随机初始化，目标为从适当初态快速采样。 |
| Gheissari–Sly–Sohn，[2505.15783](https://arxiv.org/pdf/2505.15783) | 随机正则图低温快速相排序，完整系统的最坏初态混合仍然指数慢。 |
| Li–Sly，[2610.27673](https://arxiv.org/pdf/2610.27673) | 改善随机正则图低温相排序结果，完整系统仍存在指数级瓶颈。 |
| Paliy–Sohn，[2610.23777](https://arxiv.org/pdf/2610.23777) | 建立单相条件分布的 Poincaré/MLSI 界，需要磁化漂移和额外谱条件。 |
| Choi，[2609.15023](https://arxiv.org/pdf/2609.15023) | 研究带符号相互作用的星图以及群平均后的 Metropolis 动力学。 |
| Nam–Sly，[1805.04227](https://arxiv.org/pdf/1805.04227) | 格点上的 Swendsen–Wang 非局部簇更新截断。 |
| Blanca–Song，[2507.20482](https://arxiv.org/pdf/2507.20482) | 完全图上的 Swendsen–Wang 动力学截断。 |
| Rameh，[2610.21898](https://arxiv.org/pdf/2610.21898) | Glauber–Misanthrope 混合过程的扰动区域截断，包含额外粒子输运机制。 |
| Tschisgale，[2020 年硕士论文](https://publishup.uni-potsdam.de/files/48676/tschisgale_diss.pdf) | 整理 Curie–Weiss 和 Potts 模型既有理论并进行模拟。 |

### 4.3 快速混合、谱条件和采样复杂度方向

下列论文可能为证明提供工具，但均未发现本题所需的截断结论。

| 文献 | 主要差距 |
|---|---|
| [Glauber Dynamics for Ising Model on Convergent Dense Graph Sequences](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.APPROX-RANDOM.2017.23) | 通过 graphon 谱条件判断稠密图序列的快速或慢速混合。 |
| Chen–Chen–Yin–Zhang，[2411.03413](https://arxiv.org/pdf/2411.03413) | 唯一性阈值附近的快速混合界，没有一般截断定理。 |
| Caputo–Chen–Parisi，[2503.19419](https://arxiv.org/pdf/2503.19419) | 建立熵分解和 Gibbs 采样混合界，未推出渐近尖锐的截断窗口。 |
| Prodromidis–Sly，[2510.07254](https://arxiv.org/pdf/2510.07254) | 稀疏 Erdős–Rényi 图上的临界 Ising 多项式混合。 |
| Galanis 等，[2407.07645](https://arxiv.org/pdf/2407.07645) | 给出具有谱约束的 Ising 采样结果。 |
| Mikulincer–Sohn，[2512.22803](https://arxiv.org/pdf/2512.22803) | 处理具有负谱离群值的相互作用矩阵，主要目标是快速混合。 |
| Kunisky，[2307.12581](https://arxiv.org/pdf/2307.12581) | 讨论通用 Ising 采样及自由能近似的计算复杂性。 |
| Chen 等，[2505.05185](https://arxiv.org/pdf/2505.05185) | 通过随机局部化设计并行采样算法。 |
| Galanis–Štefankovič–Vigoda，[2603.21406](https://arxiv.org/pdf/2603.21406) | 稠密 Ising 临界窗口中的近似计数复杂性。 |
| [2609.13138](https://arxiv.org/pdf/2609.13138) | 研究 Sherrington–Kirkpatrick 模型的谱方法和混合，含自旋玻璃相互作用。 |
| [1809.02075](https://arxiv.org/pdf/1809.02075) | 分层自旋模型的谱隙临界指数。 |

其余关键词命中包括量子群布朗运动、Lévy 噪声下的 Wasserstein 截断、零范围过程、统计推断及工程应用，均已按实际研究对象排除。

---

## 五、第二组——引用 Lubetzky–Sly 两篇论文的研究

### 5.1 必须优先排查的核心先例

#### A. Lubetzky–Sly，Cutoff for the Ising model on the lattice

[arXiv:0909.4320](https://arxiv.org/pdf/0909.4320)

在固定维离散环面上，通过强空间混合等条件建立 Ising 截断。

**差距**：证明依赖格点几何和空间混合性质。

#### B. Lubetzky–Sly，Cutoff for general spin systems with arbitrary boundary conditions

[arXiv:1202.4246，Theorem 1](https://arxiv.org/pdf/1202.4246)

这是与本题最接近的一般图结果之一。

其定理引入局部诱导子图上的最小 log-Sobolev 常数

\[
\widehat{\alpha}_s
=
\min_{\operatorname{diam}(H)\leq \log^2 n}
\alpha_s(H),
\]

并通过一定半径内的最大球体积 \(\rho\) 控制截断窗口。

在论文的归一化下，其窗口估计为

\[
t_{\mathrm{mix}}(\varepsilon)
-t_{\mathrm{mix}}(1-\varepsilon)
\leq
16\Delta\widehat{\alpha}_s^{-2}\log\rho .
\]

因此，在最大度有界、局部 log-Sobolev 常数一致有正下界、相关球体积为 \(n^{o(1)}\) 时，可以得到截断。

**差距**：顶点传递图可以具有指数球增长。该结果无法直接覆盖一般扩张图或快速增长的 Cayley 图。

#### C. Lubetzky–Sly，Information percolation and cutoff for the stochastic Ising model

[arXiv:1401.6065，Theorem 1](https://arxiv.org/pdf/1401.6065)

在固定维环面

\[
(\mathbb Z/L\mathbb Z)^d
\]

上，对整个高温区域 \(\beta<\beta_c\) 证明截断，并获得连续时间 \(O(1)\) 窗口。

**差距**：覆盖完整的格点高温区域，证明没有推广至任意顶点传递图。

#### D. Lubetzky–Sly，Universality of cutoff for the Ising model

[arXiv:1407.1761，Theorem 1](https://arxiv.org/pdf/1407.1761)

这是本次查新必须明确列出的最强一般图先例。

存在绝对常数 \(\kappa>0\)，使任意最大度为 \(d\) 的图，只要

\[
0\leq\beta<\frac{\kappa}{d},
\]

其 Ising Glauber 动力学就发生截断，连续时间窗口为 \(O(1)\)。

该结果甚至不要求顶点传递性。

**差距**：条件 \(\beta d<\kappa\) 是显式的充分高温要求。未发现该论文证明快速混合自动满足这一条件。

因此，论文标题中的 *Universality* 不能解读为已经解决 LLP 的全部猜想。

---

### 5.2 2022 年以来的相关引用论文

| 文献 | 与目标的差距 |
|---|---|
| Ding–Song–Sun，[2107.09243](https://arxiv.org/pdf/2107.09243) | Corollary 1.8 给出格点上的强空间混合，并指出结合 LS13、LS14 可重新推出整个高温区域的格点截断。一般传递图仍未覆盖。 |
| Salez，[2508.21055](https://arxiv.org/pdf/2508.21055) | Problem 2.8 明确把快速混合区域内有界度 Ising 的截断列为公开问题。 |
| Pedrotti–Salez，[2501.13079](https://arxiv.org/pdf/2501.13079) | 通过曲率方法得到显式高温区域内的 Ising 采样器截断。 |
| Caddeo–Lubetzky，[2507.16188](https://arxiv.org/pdf/2507.16188) | 一般初始条件下的 noisy voter 模型截断。其与标准 Ising 的直接对应适用于一维环。 |
| Tran，[2310.15810](https://arxiv.org/pdf/2310.15810) | Glauber–Exclusion 过程的全高温区域截断，包含额外的交换动力学。 |
| Tran，[2024 年博士论文](https://theses.hal.science/tel-04636650v1/file/2024UPSLD007.pdf) | 系统研究若干相互作用粒子系统的截断，引用 Ising 信息渗流方法，未建立一般传递图结论。 |
| Stauffer–Vavtar，[2607.02477](https://arxiv.org/pdf/2607.02477) | 研究动态渗流环境中的自旋系统，涉及随机变化的边及特定环境更新率。 |
| Sly–Yang，[2608.26259](https://arxiv.org/pdf/2608.26259) | 固定维环面上 \(q\geq3\) 的充分高温 Potts 模型，得到 \(O(1)\) 截断窗口。 |
| Rameh，[2610.21898](https://arxiv.org/pdf/2610.21898) | 信息渗流推广至 Glauber–Misanthrope 过程，存在额外动力学与扰动限制。 |
| [Local Gibbs sampling beyond local uniformity，2502.10795](https://arxiv.org/pdf/2502.10795) | 借鉴信息渗流分析局部采样，正文明确区分其目标与截断分析。 |
| Hu，[2410.23974](https://arxiv.org/pdf/2410.23974) | 无限体积临界 Ising 的时间相关函数多项式衰减。 |
| Garoni–Perez，[2610.25746](https://arxiv.org/pdf/2610.25746) | 格点高温磁化强度的 Berry–Esseen 正态近似。 |
| [Polynomial mixing for 2D Ising with plus boundary conditions，2611.31180](https://arxiv.org/pdf/2611.31180) | 二维加边界条件下的多项式混合，正文中的若干 cutoff 指技术性截断阈值。 |
| Attali，[2611.36071](https://arxiv.org/pdf/2611.36071) | 精确磁化水平及其路径行为，研究对象不同于最坏初态的混合截断。 |
| Głuchowski–Menz，[2611.17861](https://arxiv.org/pdf/2611.17861) | 研究缺乏单调性时一般自旋系统的遍历性，未提供目标截断定理。 |

### 5.3 补充引文追踪

为避免只追踪简报指定的两个 LS 节点而遗漏重要后续工作，额外查询了另外两篇关键论文。

| 补充被引论文 | OpenAlex 全部引文 | 2019 年以来筛查 |
|---|---:|---:|
| Universality of cutoff for the Ising model | 41 | 34 |
| Cutoff for the Ising model on the lattice | 76 | 49 |

新增值得记录的近似命中如下。

- [Information Percolation and Cutoff for the Random-Cluster Model，1812.01538](https://arxiv.org/pdf/1812.01538)：处理随机簇模型的边更新动力学。
- [Cutoff for the Square Plaquette Model on a Critical Length Scale，1910.14439](https://arxiv.org/pdf/1910.14439)：研究四自旋 plaquette 相互作用。
- [Cutoff for the Fredrickson-Andersen one spin facilitated model，2103.00019](https://arxiv.org/pdf/2103.00019)：一维动力学受限自旋模型。
- [Semi-supervised Community Detection using Glauber Dynamics for an Ising Model，2506.09223](https://arxiv.org/pdf/2506.09223)：具有额外二次惩罚的社区发现模型。

这些补充引文与六组主要引文存在交叉，未重复加入主要计数。

---

## 六、第三组——Salez 与 Pedrotti–Salez 的曲率、局部 Poincaré 和 varentropy 路线

**这是本次查新中最需要防止误判的一组。**

### 6.1 Salez，Cutoff for non-negatively curved Markov chains

[arXiv:2102.05597](https://arxiv.org/pdf/2102.05597)

已核对 Theorem 1。

论文在对称支持和非负曲率等假设下建立充分条件

\[
t_{\mathrm{mix}}(\varepsilon)
\gg
\bigl(t_{\mathrm{rel}}\log\Delta_P\bigr)^2,
\]

其中 \(\Delta_P\) 为转移矩阵的稀疏性参数。

这一判据对许多非负曲率随机游走有效。

**无法直接解决 LLP 猜想的原因**

对随机扫描单点热浴动力学，在通常离散时间归一化下，即使

\[
t_{\mathrm{rel}}=\Theta(n),
\qquad
t_{\mathrm{mix}}=\Theta(n\log n),
\]

上述加强乘积条件依然过强。一般快速混合铁磁 Ising 动力学的所需曲率条件也没有由该结果自动保证。

### 6.2 Salez，Spectral gap and curvature of monotone Markov chains

[arXiv:2305.04688](https://arxiv.org/pdf/2305.04688)

该文证明单调 Markov 链的绝对谱隙等于在底层度量选择上优化后的 Ollivier–Ricci 曲率。

铁磁 Ising 热浴动力学具有单调性，因此这一结果非常相关。

**关键差距**：优化度量下的 Ollivier–Ricci 曲率下界，尚不能直接提供 Pedrotti–Salez 所需的原链 carré du champ 意义下的非平衡 Poincaré 下界。

如果使用该论文构建新证明，仍需要处理度量失真、局部梯度以及非平衡方差控制。

### 6.3 Pedrotti–Salez，A new cutoff criterion for non-negatively curved chains

[arXiv:2501.13079](https://arxiv.org/pdf/2501.13079)

已核对 §2.3、Example 7、公式 (6) 和 (7)。

该文确实将新的截断判据应用于 Ising 模型。

其显式充分条件为

\[
\Delta(1-e^{-2\beta})e^{2\Delta\beta}\leq1.
\]

在有界度和上述高温条件下证明截断。

此外，Example 7 使用的翻转率具有

\[
c_i(\sigma)\propto
\sqrt{\frac{\pi(\sigma^i)}{\pi(\sigma)}}
\]

的形式。标准热浴翻转率则为

\[
c_i^{\mathrm{HB}}(\sigma)
=
\frac{\pi(\sigma^i)}
{\pi(\sigma)+\pi(\sigma^i)}.
\]

两者的区别在比较精确截断结果时需要保留。Salez 的后续综述也讨论了热浴型速率下的类似曲率估计。

**判定**：非常接近，仍受显式高温条件限制。

### 6.4 Pedrotti–Salez，The local product condition implies cutoff

[arXiv:2607.05345，2026 年 7 月](https://arxiv.org/pdf/2607.05345)

已直接核对 Theorem 1、Proposition 1、Corollary 1、Remark 1–3。

设从确定初态出发的分布为

\[
\mu_t=P_t(x,\cdot).
\]

作者引入非平衡 Poincaré 常数 \(\gamma_\star\)，要求对所有时间及适当测试函数成立

\[
\gamma_\star\operatorname{Var}_{\mu_t}(f)
\leq
\mathbb E_{\mu_t}[\Gamma f].
\]

其 Theorem 1 给出

\[
\boxed{
t_{\mathrm{mix}}(\varepsilon)
-
t_{\mathrm{mix}}(1-\varepsilon)
\leq
\frac{3}{2\gamma_\star}
\log\frac1\varepsilon
}
\]

从而

\[
\gamma_\star t_{\mathrm{mix}}\longrightarrow\infty
\]

足以推出截断。

文章还明确讨论了通过正 Bakry–Émery 曲率获得有界度图上充分高温 Ising 采样器的 \(O(1)\) 连续时间窗口。

#### 为什么这一结果没有直接解决 LLP 猜想？

平衡态谱隙记为 \(\gamma\)。论文定义直接蕴含

\[
\gamma_\star\leq\gamma.
\]

所以，即使已经知道

\[
\gamma=\Omega(1)
\]

（每点更新率为 1 的连续时间归一化），也无法仅凭这一不等式推出

\[
\gamma_\star=\Omega(1).
\]

需要额外建立相反方向的可用比较，或证明足够弱的直接下界。

#### 一个尤其重要的细节

该论文 Remark 2 允许只控制接近混合窗口时的局部常数：

\[
\gamma_\varepsilon
=
\gamma\wedge
\inf_{t\in[
t_{\mathrm{mix}}(1-\varepsilon),
t_{\mathrm{mix}}(\varepsilon)]}
\gamma(\mu_t).
\]

因此，若采用该路线，理论上无需对整个时间区间获得统一常数。对于最坏初态的结论，还需要对相关初态提供一致控制。

**判定**：该结果提供了直接可用的最后一步，但留下了本题最实质性的模型专属估计。

### 6.5 Salez 综述中的公开问题

Justin Salez，*Modern aspects of Markov chains: entropy, curvature and the cutoff phenomenon*。

[arXiv:2508.21055，第 31 页 Problem 2.8](https://arxiv.org/pdf/2508.21055)

该文明确提出，希望证明有界度图上 Ising Gibbs 采样器在整个快速混合区域内发生截断。

其第 81 页 Example 5.4 仍通过显式高温条件

\[
\Delta(1-e^{-2\beta})e^{2\Delta\beta}\leq1
\]

说明已有方法能够处理的情形。

该公开问题与 LLP 猜想的关系如下。

- Salez 的表述允许更一般的有界度图。
- LLP 的表述要求传递性，但原文没有统一度数上界。
- 两者具有很大的交叠区域。

**查新意义**：这是来自直接研究截断判据的作者的明确公开问题记录，能够支持该方向截至 2025 年仍然存在实质性缺口。

---

## 七、Pedrotti–Salez 最新引文的逐篇核查

OpenAlex 对 [2607.05345](https://arxiv.org/abs/2607.05345) 返回 4 篇前向引文。四篇均已打开全文。

| 引用论文 | 核查结果 |
|---|---|
| Sly–Yang，[Information Percolation and cutoff for Potts Glauber Dynamics，2608.26259](https://arxiv.org/pdf/2608.26259) | 明确讨论局部 Poincaré 判据，主定理针对固定维环面上的充分高温 \(q\geq3\) Potts 模型。 |
| Benny Avelin，[Absorption cutoff and stationary singularities for rounded Gaussian random dynamical systems，2608.15914](https://arxiv.org/pdf/2608.15914) | 研究具有吸收态的舍入高斯随机系统，并说明局部 Poincaré 判据的适用障碍。 |
| [Repeated averaging on random \(d\)-regular graphs，2609.25729](https://arxiv.org/pdf/2609.25729) | 研究随机正则图上的平均化过程及 \(L^1\) 混合。 |
| Fathi–Guillin–Labbé–Salez，[Cutoff beyond non-negative curvature，2610.26019](https://arxiv.org/pdf/2610.26019) | 放宽梯度及曲率条件，应用于动理学扩散、部分非凸势、平均场动力学和对称群随机游走。全文未找到 Ising 或 Glauber 的应用。 |

补充全文检索发现了数据库引文列表没有列出的第五篇文献。

- [Cutoff for bounded product-weight random transpositions，Zenodo 22662125](https://zenodo.org/records/22662125)：已取得 PDF，参考文献 [7] 明确引用 Pedrotti–Salez 的 2607.05345，研究加权随机换位洗牌。未涉及 Ising。

**结论：以上五篇均未完成对一般传递图 Ising 模型的非平衡 Poincaré 应用。**

---

## 八、其他 varentropy、曲率及一般截断判据的近似命中

| 文献 | 与目标的差距 |
|---|---|
| Pedrotti，[2308.00516](https://arxiv.org/pdf/2308.00516) | §4.1 和 Theorem 4.4 给出特定 Glauber 翻转率下的曲率估计，依赖显式高温条件。 |
| Caputo–Münch–Salez，[2401.17148](https://arxiv.org/pdf/2401.17148) | 非负截面曲率下的 Wasserstein 收缩与熵收缩，需要额外几何条件。 |
| Wang–Choi，[2407.06982](https://arxiv.org/pdf/2407.06982) | 分类不同信息散度下的截断现象，并讨论相互关系，没有建立 LLP 的充分条件。 |
| Salez，[2501.01304](https://arxiv.org/pdf/2501.01304) | 非负曲率扩散过程的截断，依赖扩散链式法则。 |
| Pedrotti–Salez，[2509.08560](https://arxiv.org/pdf/2509.08560) | 通过传输不等式研究光滑空间及相关采样算法。 |
| Pedrotti，[2601.13259](https://arxiv.org/pdf/2601.13259) | 放宽曲率条件，主要应用包括 Langevin 动力学和 proximal sampler，尚未建立目标 Ising 估计。 |
| Okamura，[2609.28518](https://arxiv.org/pdf/2609.28518) | 放宽对称支持假设，仍需非负曲率及加强乘积条件。 |
| Ding–Liu–Zhou，[2611.02010](https://arxiv.org/pdf/2611.02010) | 在曲率和转移概率等额外限制下建立 log-Harnack 不等式及几何应用。 |
| [The varentropy criterion is sharp on expanders，2307.10066](https://arxiv.org/pdf/2307.10066) | 研究一般扩张图上的 varentropy 截断判据锐性，未处理其上的 Ising 配置链。 |
| [Every cutoff profile is possible，2509.23069](https://arxiv.org/pdf/2509.23069) | 一般 Markov 链截断轮廓构造，未给出铁磁 Ising 反例。 |
| [Cutoff on abelian groups，2611.23180](https://arxiv.org/pdf/2611.23180) | 解决一类阿贝尔群随机游走的乘积条件问题，不能直接推广到具有状态依赖转移率的 Ising 链。 |
| [Cutoff for random Cayley graphs of finite groups，2610.41347](https://arxiv.org/pdf/2610.41347) | 研究随机选择生成元后的 Cayley 图随机游走。 |
| Salez，[2201.03463](https://arxiv.org/pdf/2201.03463) | 一般网络上带储库排斥过程的截断，依赖该过程专属结构。 |

特别需要排除一种常见混淆。底图 \(G_n\) 具有顶点传递性，并不意味着 Ising 配置空间上的 Glauber Markov 链本身是传递随机游走。后者的转移概率依赖邻域自旋配置。

---

## 九、第四组——引用 Bauerschmidt–Dagallier 的论文

### 9.1 被引论文的实际结论

Roland Bauerschmidt、Benoit Dagallier，*Log-Sobolev inequality for near critical Ising models*。

[arXiv:2202.02301](https://arxiv.org/pdf/2202.02301)

已核对 Theorem 1.1 和公式 (1.7)。

在论文采用的耦合矩阵归一化条件下，其 log-Sobolev 常数满足

\[
\frac1{\gamma_{\beta,h}}
\leq
\frac12+
\int_0^\beta
\exp\left(2\int_0^t\chi_s\,ds\right)\,dt.
\]

利用磁化率单调性，可以进一步得到

\[
\frac1{\gamma_{\beta,h}}
\leq
\frac12+\beta e^{2\beta\chi_\beta}.
\]

因此，在相应归一化参数有界且磁化率有界的情况下，可获得一致正的 log-Sobolev 常数。

论文还说明，当更新率具有适当的一致界时，可与 heat-bath 等其他常用翻转率比较。

**关键差距**：上述结果控制 Gibbs 平衡测度的函数不等式。一般非平衡分布 \(P_t(x,\cdot)\) 的同类估计仍需证明。

### 9.2 引文全文中的 cutoff 命中

在合并后的 39 份不同全文中，使用 `cutoff`、`cut-off` 及包含换行和不同连字符的变体进行扫描。

**共有 19 份全文出现对应字符串。**

其中最值得核查的是以下三篇。

#### A. Ding–Song–Sun，A new correlation inequality for Ising models with external fields

[arXiv:2107.09243，第 4 页](https://arxiv.org/pdf/2107.09243)

论文在 Corollary 1.8 后明确指出，其强空间混合结果可以结合 Lubetzky–Sly 的早期工作，推出整个高温区域内的格点截断。

**差距**：这里涉及 \(\mathbb Z^d\) 上的有限区域及相应格点几何。

#### B. Michael Aizenman，Geometric Analysis of Ising Models, Part III

[arXiv:2509.02850，第 3 页](https://arxiv.org/pdf/2509.02850)

这是最容易在查新中造成误判的引文之一。

正文提到高于临界温度时 Ising Glauber 截断的证明，并指向参考文献 [18]。已核查该文末尾的 [18]，其指向的正是 Bauerschmidt–Dagallier 的 log-Sobolev 论文。

后者的实际主定理提供磁化率控制的平衡态 log-Sobolev 界。

**判定**：Aizenman 的概述不能单独作为任意传递图上 LLP 猜想已经解决的证据。必须区分格点高温截断及其证明所使用的函数不等式。

#### C. Haoran Hu，Polynomial rate of relaxation for the Glauber dynamics of infinite-volume critical Ising model

[arXiv:2410.23974](https://arxiv.org/pdf/2410.23974)

正文提到 Lubetzky–Sly 已证明的截断结果，但该文自身处理无限体积临界模型的时间相关性衰减。

**差距**：没有提出一般有限传递图截断定理。

### 9.3 其余 16 个字符串命中

以下文献中的相关词主要来自参考文献、技术截断函数、紫外或红外截断，以及与本题不同的动力学。

| 文献 | 排除原因 |
|---|---|
| [2411.03413](https://arxiv.org/pdf/2411.03413) | 引用 LLP，研究唯一性阈值附近快速混合。 |
| [2401.13299](https://arxiv.org/pdf/2401.13299) | 格点 Yang–Mills–Higgs 动力学中的技术截断。 |
| [2307.07619](https://arxiv.org/pdf/2307.07619) | 重整化群与随机动力学综述，引用已有 LS 截断论文。 |
| [2604.10525](https://arxiv.org/pdf/2604.10525) | Edge-tilting field dynamics 及 Swendsen–Wang 混合时间。 |
| [2503.19419](https://arxiv.org/pdf/2503.19419) | 熵分解和混合时间，cutoff 命中来自 LLP 题名。 |
| [2505.15783](https://arxiv.org/pdf/2505.15783) | 随机正则图低温相排序，引用已有截断论文。 |
| [2610.27673](https://arxiv.org/pdf/2610.27673) | 低温相排序及停止时间技术截断。 |
| [2310.04609](https://arxiv.org/pdf/2310.04609) | Kawasaki 保守动力学。 |
| [2609.07277](https://arxiv.org/pdf/2609.07277) | 重整化中的空间或格点截断。 |
| [2610.35286](https://arxiv.org/pdf/2610.35286) | 格点规范理论中的截断函数。 |
| [2205.01642](https://arxiv.org/pdf/2205.01642) | 重整化群中的紫外、红外截断。 |
| [2510.07254](https://arxiv.org/pdf/2510.07254) | 稀疏随机图临界 Ising 多项式混合。 |
| [2305.18788](https://arxiv.org/pdf/2305.18788) | 非线性 Ising 动力学，引用既有截断工作。 |
| [2605.29608](https://arxiv.org/pdf/2605.29608) | Wolff 簇动力学的 log-Sobolev 不等式。 |
| [2610.25746](https://arxiv.org/pdf/2610.25746) | 磁化强度的正态近似，引用 LS 格点截断结果。 |
| [Zenodo 24020627](https://zenodo.org/records/24020627) | Yang–Mills 理论中的物理截断及其移除问题。 |

**结论**：未发现引用 Bauerschmidt–Dagallier 并已经将其推广为一般顶点传递图截断定理的论文。

---

## 十、最重要的近期发现——Zhang 的 LPW Question 4 证明

### 10.1 文献身份

Shuo Zhang，*Relaxation time and mixing time of Ising Glauber dynamics on vertex-transitive graphs*。

- [Zenodo 作品记录，DOI 10.5281/zenodo.25030288](https://doi.org/10.5281/zenodo.25030288)
- [v1.2 版本，DOI 10.5281/zenodo.25063356](https://doi.org/10.5281/zenodo.25063356)
- [已打开的 PDF 全文](https://zenodo.org/api/records/25063356/files/lpw-q4-ising.pdf/content)
- 修订日期：2026 年 12 月 11 日。

该论文通过 Bauerschmidt–Dagallier 的 OpenAlex 前向引文发现。已交叉核查 OpenAlex、DataCite、Zenodo 元数据及论文 PDF。

### 10.2 已证明的最相关结果

Theorem 1.1 对有限连通顶点传递图上的零场铁磁 Ising 热浴动力学给出

\[
\boxed{
t_{\mathrm{rel}}=O(n)
\iff
t_{\mathrm{mix}}=O(n\log n)
\iff
\sup_n\chi_n<\infty.
}
\]

图的度数和温度允许随 \(n\) 变化。

此外，论文 Proposition 7.1 给出有界磁化率对 \(\beta\deg(G)\) 的控制。

该论文直接解决的是 Levin–Peres–Wilmer《Markov Chains and Mixing Times》第二版 §26.1 Question 4，即传递图 Ising 动力学快速混合与快速松弛之间的等价性。

### 10.3 为什么它仍未证明 LLP Conjecture 1？

它可以使目标问题化为

\[
\sup_n\chi_n<\infty
\quad\Longrightarrow\quad
\text{cutoff}.
\]

同时也给出了平衡态谱隙乘积条件所需的关键输入。

但对于截断，还需要额外的方法建立混合时间窗口相对于混合时间可忽略，或者获得足够强的非平衡函数不等式。

本次在其 PDF 中没有检出 cutoff 或 local Poincaré 的对应定理，也未发现作者声称已经解决 LLP Conjecture 1。

**判定：这是重要且高度直接的前置结果。**

本次仅核查了该预印本的定理陈述、相关证明结构和适用范围，没有独立完成对其全部数学证明的同行评审。

---

## 十一、现有结果能否直接拼接成完整证明？

### 11.1 可以从已有结果推出的部分解决

在接受 Zhang v1.2 的定理，并使用标准铁磁相关性单调性的前提下，可以得到一个值得明确记录的组合推论。

考虑满足以下条件的图序列。

- 有限连通顶点传递图。
- 最大度一致有界。
- 具有一致次指数球增长。
- 零场铁磁 Ising 单点热浴动力学满足 \(t_{\mathrm{mix}}=O(n\log n)\)。

则有以下推导。

首先，由 Zhang 的 Theorem 1.1 和 Proposition 7.1，

\[
\sup_n\chi(G_n)<\infty,
\qquad
\sup_n\beta_n\Delta_n<\infty.
\]

对每个自由边界诱导子图 \(H\subseteq G_n\)，铁磁相关性单调性给出

\[
\chi(H)\leq\chi(G_n).
\]

因此，可以应用 [Bauerschmidt–Dagallier 的 Theorem 1.1](https://arxiv.org/pdf/2202.02301)，并利用更新率的一致比较，得到 LS 局部子图所需要的一致正 log-Sobolev 下界。

接着应用 [Lubetzky–Sly 1202.4246 的 Theorem 1](https://arxiv.org/pdf/1202.4246)，得到连续时间截断。

由于 \(\beta_n\Delta_n\) 一致有界，离散热浴链具有一致正的自环概率，可以结合 [Chen–Saloff-Coste，1304.4587，Theorem 3.1](https://arxiv.org/pdf/1304.4587) 的离散与连续时间截断比较，将截断结论转回离散时间。

因此，现有结果已经非常接近下列特例：

\[
\boxed{
\begin{gathered}
\text{有界度、统一次指数增长的连通传递图}\\
t_{\mathrm{mix}}=O(n\log n)
\Longrightarrow
\text{cutoff}.
\end{gathered}}
\]

这是本次查新依据多篇文献作出的组合推论。本次没有找到将其以完全相同形式单独发表的论文。

### 11.2 为什么不能推广到全部传递图？

对于指数增长的传递图，相关半径的球体积可能达到

\[
\rho=n^{\Theta(1)}.
\]

于是 LS 的窗口估计只能给出

\[
w_{\mathrm{mix}}(\varepsilon)=O(\log n)
\]

量级的控制，而连续时间快速混合本身也是 \(\Theta(\log n)\) 量级。

这不足以推出

\[
w_{\mathrm{mix}}(\varepsilon)=o(\log n).
\]

最大度无界时，LS 的窗口公式还显式依赖 \(\Delta\)，进一步限制其适用范围。

### 11.3 为什么 Zhang 加 Pedrotti–Salez 仍不能完成证明？

目前已有的推导链为

\[
\begin{aligned}
t_{\mathrm{mix}}^{\mathrm{disc}}
&=O(n\log n)\\
&\Downarrow\quad\text{Zhang}\\
\chi&=O(1),\\
t_{\mathrm{rel}}^{\mathrm{disc}}
&=O(n)\\
&\Downarrow\\
\gamma_{\mathrm{eq}}^{\mathrm{cont}}
&=\Omega(1).
\end{aligned}
\]

而 Pedrotti–Salez 能够提供的是

\[
\gamma_\star^{\mathrm{cont}}\log n
\longrightarrow\infty
\quad\Longrightarrow\quad
\text{cutoff}.
\]

两者之间尚缺

\[
\boxed{
\chi=O(1)
\quad\Longrightarrow\quad
\gamma_\star^{\mathrm{cont}}
=\omega(1/\log n)
}
\]

或等价强度的窗口期局部估计。

本次没有发现这一桥接结论已经在一般铁磁传递图上得到证明。

---

## 十二、可能的反例及误判排查

### 12.1 一般 Markov 链乘积条件的反例

一般 Markov 链满足

\[
t_{\mathrm{mix}}/t_{\mathrm{rel}}\to\infty
\]

仍可能没有截断。Pedrotti–Salez 的论文正是从这一问题出发，引入非平衡 Poincaré 常数。

这些反例没有自动提供铁磁 Ising 单点热浴动力学的反例。

### 12.2 临界 Curie–Weiss 的无截断结果

Ding–Lubetzky–Peres 的 [0806.1906](https://arxiv.org/pdf/0806.1906) 在临界窗口中证明无截断。

但其混合时间为

\[
\Theta(n^{3/2}),
\]

不满足目标猜想的 \(O(n\log n)\) 假设。

### 12.3 低温单相快速混合

单相限制、正磁化限制、特殊随机初始化和条件 Gibbs 分布可能具有 \(O(n\log n)\) 混合性质。

这些结论不能构成原始无约束最坏初态动力学的反例。

### 12.4 传递图随机游走反例

关于 Cayley 图、循环群、传递扩张图和一般随机游走的截断或无截断工作涉及不同的状态空间和转移规则。

未发现其中任何一篇将无截断构造实现为满足 LLP 全部假设的铁磁 Ising 热浴链。

**反例检索结果：未发现符合原始猜想全部假设的反例。**

---

## 十三、补充检索与来源可达性说明

### 13.1 补充检索

除指定引文列表外，还对 OpenAlex 进行了以下全文组合检索。

| 搜索表达式 | 返回记录数 |
|---|---:|
| `"varentropy" AND "Glauber" AND "Ising"` | 4 |
| `"Glauber" AND "transitive graphs" AND "cutoff" AND "Peres"` | 12 |
| `"local Poincaré" AND "Ising" AND "cutoff"` | 8 |
| `"non-equilibrium Poincaré" AND "Ising"` | 0 |
| `"local product condition" AND "cutoff"` | 7 |

这些检索限定为 2019 年以来的作品，结果与主要引文列表存在重叠。

另以 `cutoff Ising`、`cut-off Ising`、`cutoff Glauber`、`Ising transitive`、`cutoff spin systems` 等标题组合进行补查，并进行了公开网页及 arXiv 搜索。

未发现遗漏的完整证明。

### 13.2 实际未能访问或未能完整覆盖的来源

| 来源 | 实际情况 |
|---|---|
| Google Scholar | 直接标题和 DOI 查询均返回 HTTP 403，未取得其完整被引列表，不能声称完成 Google Scholar 全量筛查。 |
| Semantic Scholar | 若干 arXiv 标识符请求返回 HTTP 429，改用对应期刊 DOI 后成功取得所需列表。2607.05345 的 arXiv 引文接口返回空列表，实际通过 OpenAlex 和补充检索取得五篇引用。 |
| OpenAlex | 成功取得六组引文。LLP 作品元数据显示 147 次引用，启用扩展记录后实际列表取得 146 条。指定 2019 年以来筛选结果为 79 条，已另用日期过滤接口复核。 |
| IEEE Networking Letters | [Ising-Heuristic Cooperative Routing](https://eurekamag.com/research/111/060/111060756.php) 只取得题录及摘要，未取得付费全文。内容为低轨卫星路由算法，使用 Ising 启发式方法。 |
| Scilit、Bishtref | 部分题录页面无法直接打开，未依赖这些页面作出数学结论。 |
| 部分博士论文及不完整题录 | 若无法获取全文，则只依据标题和取得的摘要筛查，未将其计为全文核查。 |
| 未收录的新预印本、非公开手稿 | 无法保证数据库已经完整收录，尤其是 2026 年下半年的最新研究。 |

特别是 Pedrotti–Salez 的引文数在不同数据库之间已经表现出明显时间差，因此不能从某一数据库没有返回论文推断不存在引用。

---

## 十四、最终新颖性判定

| 问题 | 本次查新结论 |
|---|---|
| LLP Conjecture 1 是否已有完整证明？ | **未发现。** |
| 是否已有满足全部假设的反例？ | **未发现。** |
| 是否已有重要部分解决？ | **有。** 完全图、特定分块图、离散环面、充分高温的一般图，以及符合特定几何和函数不等式条件的图。 |
| 是否已有普适的非平衡 Poincaré 截断判据？ | **有。** Pedrotti–Salez，2607.05345。 |
| 是否已有传递图上快速混合与有界磁化率的等价性结果？ | **有公开预印本。** Zhang，2026 年 12 月 11 日修订的 v1.2。 |
| 是否找到将上述两个结果直接连接起来的一般 Ising 定理？ | **未发现。** |
| 是否可以宣称已经完成全球所有文献的穷尽性排查？ | **不能。** Google Scholar 不可达，数据库也有收录延迟。 |

### 建议用于论文新颖性陈述的表述

据我们所知，Levin、Luczak 和 Peres 提出的关于顶点传递图上快速混合蕴含 Ising Glauber 动力学截断的猜想，此前仅在若干特殊图族及附加高温、几何或函数不等式条件下得到解决。近期关于传递图快速松弛与快速混合等价性的结果，以及基于局部 Poincaré 常数的普适截断判据，为解决该猜想提供了重要工具。一般情形所需的进一步估计尚未在我们检索到的文献中建立。

**最终 verdict：no prior proof found。**