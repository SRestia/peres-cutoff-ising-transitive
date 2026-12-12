# 独立核查报告：LLP 猜想 1 的文献与假设审计

**核查日期：2026 年 12 月 12 日**  
**核查对象：** `manuscript.md`，*Cutoff for fast-mixing Ising heat-bath dynamics on vertex-transitive graphs*

## 一、参考文献核查

共 14 条参考文献。已打开其中 13 篇的 arXiv 摘要页及 PDF，核对正文所引编号、适用条件及发表信息。另 1 篇配套稿 [A] 未能取得原文。

以下版本号指核查时 arXiv 显示的最新版本。年份分别列出首次上传年份及正式出版年份。定理编号按照稿件所引的 arXiv 版本核查。

| 编号 | 作者、题名、版本及发表状态 | 原文核查及与稿件的一致性 |
|---|---|---|
| **[A]** | 匿名，*Relaxation time and mixing time of Ising Glauber dynamics on vertex-transitive graphs*。稿件称 v1.2，未经同行评审。[稿件提供的概念 DOI](https://doi.org/10.5281/zenodo.25030288) | **未核实。** DOI、Zenodo 记录及 DataCite 接口均未能打开，题名检索也未找到可独立确认的原文。无法确认作者、年份、当前版本、Theorem 1.1 及 §§3、5–15 的内容与编号。稿件附录 A 确实给出了所需方向的论证，但不能据此确认外部文献本身。 |
| **[BD]** | Roland Bauerschmidt、Benoit Dagallier，*Log-Sobolev inequality for near critical Ising models*。[2202.02301v2](https://arxiv.org/abs/2202.02301)，2022。[CPAM 77 (2024), 2568–2576](https://doi.org/10.1002/cpa.22172)，已同行评审。 | [Theorem 1.1，(1.1)–(1.5)](https://arxiv.org/pdf/2202.02301#page=1) **一致。** 有限自旋集，实对称正定矩阵，非对角元非正，谱范数至多 1，逆温度正，任意实外场。零场磁化率积分、Dirichlet 形式的 \(1/2\) 及熵不等式的 \(2/\gamma\) 均正确。稿件矩阵平移及缩放合法，零参数由连续性补足。 |
| **[CCR]** | J.-R. Chazottes、P. Collet、F. Redig，*Evolution of concentration under lattice spin-flip dynamics*。[2103.08264v2](https://arxiv.org/abs/2103.08264)，2021。[J. Stat. Phys. 184 (2021), 5](https://link.springer.com/article/10.1007/s10955-021-02796-0)，已同行评审。 | [Theorem 5.2](https://arxiv.org/pdf/2103.08264#page=23) **概述正确，条件宜补充。** 原文针对 \(\mathbb Z^d\) 上连续时间翻转动力学，初始测度满足 UVB (19)，定理正式陈述采用 §2.3 Condition A。结论对每个 \(t>0\) 成立，常数可以依赖时间。能量为各坐标振幅上确界的平方和，没有给出稿件 (1.2) 的一致逐行估计。原文定理前一句写 Condition C，与正式陈述存在文字差异。 |
| **[CSC]** | Guan-Yu Chen、Laurent Saloff-Coste，*Comparison of cutoffs between lazy walks and Markovian semigroups*。[1304.4587v1](https://arxiv.org/abs/1304.4587)，2013。[J. Appl. Probab. 50 (2013), 943–959](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/comparison-of-cutoffs-between-lazy-walks-and-markovian-semigroups/4F24BC90B77C0CB63EDF7773D0C96817)，已同行评审。 | [Definition 2.1](https://arxiv.org/pdf/1304.4587#page=3)、[Theorems 3.4–3.5](https://arxiv.org/pdf/1304.4587#page=7) **一致。** 不可约、正常返，固定 \(0<\delta<1\)，最坏初态 TV，无可逆性要求。懒链中心 \(b_n\) 对应连续中心 \((1-\delta)b_n\)，窗口保持同阶。稿件选取统一 \(\delta<p\) 正确，\(K_n\) 合法，(8.4) 时间缩放正确。原文的 \(\sqrt{b_n}=O(w_n)\) 是必要结论，本稿亦满足。 |
| **[DSS]** | Jian Ding、Jian Song、Rongfeng Sun，*A new correlation inequality for Ising models with external fields*。[2107.09243v3](https://arxiv.org/abs/2107.09243)，2021，修订于 2022。[PTRF 186 (2023), 477–492](https://link.springer.com/article/10.1007/s00440-022-01132-1)，已同行评审。 | [Theorem 1.1](https://arxiv.org/pdf/2107.09243#page=2) **一致。** 任意有限图、有限非负边耦合，\(g\) 可取正负无穷，\(h\ge0\) 可取正无穷，逐点要求 \(\min(|g_v|,h_v)<\infty\)。附录 A.2 的单点钉扎满足条件，右端化为 \(2\Sigma_{iy}\) 正确。原文允许把逆温度吸收到耦合中。 |
| **[FGLS]** | Max Fathi、Arnaud Guillin、Cyril Labbé、Justin Salez，*Cutoff beyond non-negative curvature*。[2610.26019v2](https://arxiv.org/abs/2610.26019)，2026。[作者主页](https://www.ceremade.dauphine.fr/~salez/publications.html)列为预印本。 | [Theorem 2.4](https://arxiv.org/pdf/2610.26019#page=10) **一致。** 有限状态，生成元 \(T-I\) 的连续时间链，支撑对称，正非对角转移概率至少 \(1/b\)，修正对数 Sobolev 常数下界，全部函数和时间上的梯度比较。确定初态 TV，常数仅依赖精度。稿件取 \(b=n/p,\widehat\alpha=\alpha/n\) 及每点时间 \(O_\varepsilon(1+\log\log n)\) 正确。原定理提供上界，建议将稿件的 “of order” 明确写成上界。 |
| **[KLMP]** | Supanat Kamtue、Shiping Liu、Florentin Münch、Norbert Peyerimhoff，*Bakry–Émery calculus for entropic curvature, new diameter estimates, and spectral gaps*。[2312.09686v1](https://arxiv.org/abs/2312.09686)，2023。[作者主页](https://skamtue.github.io/)列为预印本。 | [Theorem 5.2](https://arxiv.org/pdf/2312.09686#page=27) **概述正确。** 原文全篇假设有限、不可约、可逆，另要求均值 \(\theta\le\theta_a\) 及 \(CD_\theta(K,N)\)。结论为带密度权重的反向 Poincaré 不等式。稿件只作方法比较，未直接套用。 |
| **[LLP]** | David A. Levin、Malwina J. Luczak、Yuval Peres，*Glauber dynamics for the mean-field Ising model: cut-off, critical power law, and metastability*。[0712.0790v2](https://arxiv.org/abs/0712.0790)，2007。[PTRF 146 (2010), 223–265](https://link.springer.com/content/pdf/10.1007/s00440-008-0189-z.pdf)，已同行评审。 | [§§1.1–1.3、Conjecture 1、Theorem 1](https://arxiv.org/pdf/0712.0790#page=1) **一致。** 原模型为统一正相互作用、零场、离散均匀随机扫描热浴。猜想涉及传递图上的最坏初态 TV。Theorem 1 为 \(K_n,J=1/n\)、固定 \(\beta<1\)，中心 \(n\log n/[2(1-\beta)]\)，窗口 \(n\)。[v1](https://arxiv.org/pdf/0712.0790v1#page=3)、v2 及期刊版猜想内容一致。 |
| **[LS1]** | Eyal Lubetzky、Allan Sly，*Cutoff for general spin systems with arbitrary boundary conditions*。[1202.4246v3](https://arxiv.org/abs/1202.4246)，2012。[CPAM 67 (2014), 982–1027](https://collaborate.princeton.edu/en/publications/cutoff-for-general-spin-systems-with-arbitrary-boundary-condition/)，已同行评审。 | [Theorem 1](https://arxiv.org/pdf/1202.4246#page=2) **概述正确。** 连通有限图，最大度 \(\Delta\ge2\)，铁磁，可有非均匀相互作用及外场，连续时间。采用直径至多 \(\log^2n\) 子图上的自由边界对数 Sobolev 常数下界及球体积 \(\rho\)。充分条件包括 \(\Delta/\widehat\alpha_s=O(1)\)、\(\rho=n^{o(1)}\)。 |
| **[LS2]** | Eyal Lubetzky、Allan Sly，*Information percolation and cutoff for the stochastic Ising model*。[1401.6065v3](https://arxiv.org/abs/1401.6065)，2014，修订于 2015。[JAMS 29 (2016), 729–774](https://collaborate.princeton.edu/en/publications/information-percolation-and-cutoff-for-the-stochastic-ising-model/)，已同行评审。 | [Theorem 1](https://arxiv.org/pdf/1401.6065#page=2) **一致。** 固定维数 \(d\ge1\)，离散环面，连续时间，固定 \(\beta<\beta_c\)，最坏初态 TV，中心由磁化衰减定义，窗口 \(O(1)\)。常数依赖 \(\beta,d\)，不能理解为逼近临界点时仍一致。 |
| **[LS3]** | Eyal Lubetzky、Allan Sly，*Universality of cutoff for the Ising model*。[1407.1761v2](https://arxiv.org/abs/1407.1761)，2014。[Ann. Probab. 45 (2017), 3664–3696](https://collaborate.princeton.edu/en/publications/universality-of-cutoff-for-the-ising-model/)，已同行评审。 | [Theorem 1](https://arxiv.org/pdf/1407.1761#page=3) **一致。** 任意有限图，最大度 \(d\) 可随 \(n\) 任意变化，\(0\le\beta<\kappa/d\)，连续时间最坏初态 TV。原文明确给出绝对常数 \(\kappa,C>0\)，窗口 \(O(1)\)。稿件对一致性的描述准确。 |
| **[PS]** | Francesco Pedrotti、Justin Salez，*The local product condition implies cutoff*。[2607.05345v2](https://arxiv.org/abs/2607.05345)，2026。[作者主页](https://www.ceremade.dauphine.fr/~salez/publications.html)列为预印本。 | [Theorem 1、(4)–(7)](https://arxiv.org/pdf/2607.05345#page=4)、[Proposition 1](https://arxiv.org/pdf/2607.05345#page=5)、[Remarks 1、3](https://arxiv.org/pdf/2607.05345#page=7) **一致。** 连续时间，存在不变概率，正时间绝对连续，TV 收敛，满足原文的函数代数条件。无需可逆性。窗口上界确为 \(3\log(1/\varepsilon)/(2\gamma_\star)\)。确定初态满足 Proposition 1 的初始方差条件。Remark 1 确实提出带前因子的指数梯度估计，Remark 3 支持一致逐行界转为最坏初态界。 |
| **[Sa]** | Justin Salez，*Modern aspects of Markov chains: entropy, curvature and the cutoff phenomenon*。[2508.21055v1](https://arxiv.org/abs/2508.21055)，2025。Saint-Flour 讲义，[作者主页](https://www.ceremade.dauphine.fr/~salez/publications.html)列为预印本。 | [Problem 2.8](https://arxiv.org/pdf/2508.21055#page=31) **一致。** 原问题要求在有界度图上 Ising Gibbs 采样的整个快速混合区域证明 cutoff，未限制顶点传递。稿件正确说明自身只处理其中一类。原问题未在该句中精确定义快速混合区域的全部量词。 |
| **[V]** | Florian Völlering，*A variance inequality for Glauber dynamics applicable to high and low temperature regimes*。[1208.2578v2](https://arxiv.org/abs/1208.2578)，2012，修订于 2014。[Electron. J. Probab. 19 (2014), no. 46](https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/view/2791/0.html)，已同行评审。 | [Theorem 3.1](https://arxiv.org/pdf/1208.2578#page=4) **概述正确。** 原文针对 \(\mathbb Z^d\) 上平移不变、动力学遍历的近邻 Markov 随机场及热浴半群，要求 \(D_p(0)<\infty\) 和函数坐标振幅平方可和。估计对象为 \(\operatorname{Var}_\mu(S_Tf)\)，并非任意非平衡转移行的方差。 |

**文献核查小结。** 9 篇已正式发表，4 篇可核实为预印本或讲义，1 篇 [A] 状态无法独立确认。已打开的 13 篇中未发现错误的定理编号、关键不等式常数或时间归一化。主要问题是 [A] 的可追溯性，以及 §9 少数背景性引用省略了原定理的适用条件。

建议为 [A] 补充可访问的**特定版本 DOI、发布日期及固定版本 PDF**。概念 DOI 即便能够解析，也不能单独保证引用的 v1.2 编号永久对应。

## 二、主定理与 §2 的假设审计

### 2.1 LLP 原始猜想及其语境

[LLP 2007 原始版本，第 3 页](https://arxiv.org/pdf/0712.0790v1#page=3) 的 Conjecture 1 原文为：

> Let \((G_n)\) be a sequence of transitive graphs. If the Glauber dynamics on \(G_n\) has \(t_{\rm mix}(n)=O(n\log n)\), then there is a cut-off.

[最新 arXiv 版本 §§1.1–1.2](https://arxiv.org/pdf/0712.0790#page=1) 和[期刊版第 225 页](https://link.springer.com/content/pdf/10.1007/s00440-008-0189-z.pdf#page=3) 的表述相同。

必须结合猜想之前的定义阅读。LLP 在 (1.1) 前后明确规定

\[
\Omega=\{-1,+1\}^{V},\qquad J(v,w)\equiv J,\qquad J>0,\qquad \beta\ge0.
\]

其 Hamiltonian 仅包含邻接自旋的二体相互作用，没有外场项。(1.3) 给出的更新概率等价于

\[
p(\sigma;v)=
\frac{1+\tanh\!\left(\beta J\sum_{w\sim v}\sigma(w)\right)}2.
\]

每步均匀随机选择一个顶点，按其余自旋给定后的条件 Gibbs 分布重抽。(1.4)–(1.5) 定义

\[
d_n(t)=\max_{\sigma\in\Omega_n}
\|\mathbb P_\sigma(X_t^n\in\cdot)-\mu_n\|_{\rm TV},
\qquad
t_{\rm mix}(n)=\min\{t:d_n(t)\le1/4\}.
\]

因此稿件将 \(\beta_{\rm LLP}J\) 合并为单个有效耦合 \(\beta\)，与原始更新核完全一致。LLP 在猜想之后的 §1.3 才专门取 \(G_n=K_n,J=1/n\)。

### 2.2 逐项审计

下表中的“反例”指扩大模型类别之后，快速混合仍成立而 cutoff 可能失败。“障碍”表示现有论证失效或某个更强结论失效，不能据此断言扩大后的 cutoff 命题为假。

| 假设或约定 | (a) 是否来自 LLP | (b) 是否由其他条件推出 | (c) 删除后的反例、障碍或影响 |
|---|---|---|---|
| 有限图，\(n=|V|\to\infty\) | 有限图明确规定，规模增长为原猜想的渐近语境。 | 有限性不能由传递性推出。规模趋于无穷是独立的序列条件。 | 固定有限图反复出现不能保证 cutoff。无限图上的全局 TV 混合可能根本不成立。 |
| 简单、无向、无自环 | LLP 用无向邻接关系及顶点对集合表示边。简单性是自然模型约定，未单列成文字假设。 | 无向性来自无序二体相互作用的表述，简单性不能由传递性推出。 | 自环仅贡献常数。统一重边可吸收到耦合中。不同重数会产生非均匀有效耦合，有向模型需另定义 Gibbs 律。 |
| 顶点传递 | **原猜想核心条件。** | 不能。正则性、连通性乃至快速混合均不足以推出。 | **有反例。** 一条缓慢混合的边加 \(n-2\) 个孤立点，采用全图统一耦合，可以快速混合而无 cutoff，见下文。 |
| 不要求 Cayley 图或边传递 | LLP 只要求传递图，通常理解为顶点传递。 | Cayley 图必然顶点传递，逆命题不成立。边传递亦不由顶点传递推出。 | 无须补加。限制为 Cayley 图会缩小原猜想的范围，例如 Petersen 图为顶点传递非 Cayley 图。 |
| 正则，公共度数 \(d\) | 原猜想的推论。 | **能。** 自同构保持邻接关系。 | §3.3 使用正则性得到 \(LS=-(1-\beta d)S-R\)。放弃传递性后需重新审查该恒等式及其他对称性。 |
| 度数允许随 \(n\) 变化且无统一上界 | 原猜想未限制度数。 | 传递性只保证单图正则，不能保证序列度数有界。 | 完全图的度数为 \(n-1\)。加入有界度假设会遗漏 LLP 自己的基本例子。 |
| 不要求连通，允许无边图 | LLP 未明示要求连通。稿件明确允许不连通。 | 顶点传递不能推出连通性，但可推出各分量同构且分别顶点传递。 | 不连通本身不是障碍。大量小分量会使单独的磁化率界不足，见下文。无边图等价于独立自旋。 |
| 每点二值自旋，完整状态空间 \(\{-1,1\}^V\) | 明确来自 LLP。 | 属于 Ising 模型定义，不能仅由图和快速混合推出。 | 多自旋值、受约束状态空间等需要新的条件分布及相关不等式，§2 的投影与差分公式不能直接沿用。 |
| 仅有沿边二体相互作用 | 来自 LLP (1.1)。 | 不能由零场、传递性或铁磁性单独推出。 | 多体作用可能破坏局部场的线性表达、(2.6) 及 §3 的梯度计算。未核得一般反例。 |
| 零外场 | **来自 LLP。** Hamiltonian 中没有单点场项。 | 不由铁磁性或顶点传递性推出。全局翻转对称性在当前二体模型中等价于零场。 | 非零场破坏 \(\pi S=0\)、(2.5) 及磁化率解释。允许任意非均匀场时可构造单个慢分量反例。统一非零场的完整推广未由本稿解决。 |
| 单图所有边使用相同耦合 | **来自 LLP 对 \(J(v,w)\equiv J\) 的明确规定。** | 不能。即使图顶点传递，边也可能属于不同自同构轨道，裸图传递性不约束额外权重。 | **有反例。** 完美匹配图上仅一条边使用慢耦合，其余边耦合为零，即得到下文的慢边例子，且裸图仍顶点传递。 |
| 铁磁，有效耦合 \(\beta\ge0\) | 来自 \(J>0,\beta_{\rm LLP}\ge0\)。 | 不能由其他假设推出。 | 负耦合破坏自然偏序单调性及 Griffiths 非负相关。二分图可翻转一侧自旋规约到铁磁模型，非二分图一般不能。未据此得到原 TV 命题的普遍反例。 |
| 耦合有限，允许 \(\beta=0\) | LLP 的有限实参数模型包含零逆温度。 | 有限性是保证全支撑的模型条件。正温度有限耦合可推出所有翻转率为正。 | 无限耦合下，有边铁磁图的全正和全负可成为吸收态，最坏初态混合失效。无边图的参数无关紧要。 |
| \(\beta_j\) 可随图变化 | LLP 未要求统一的有效耦合下界或上界，§1.3 的 \(J=1/n\) 已随规模变化。稿件明确允许任意变化。 | 不能由传递性推出。 | 这是覆盖范围的扩展。固定有效耦合会排除均场标准归一化。相关常数必须对序列一致。 |
| 单点更新 | LLP 明确规定。 | 不能由 Gibbs 不变性、可逆性或快速混合推出。 | **有反例。** 稿件 §9.2 在独立自旋上加入速率 \(1/\log n\) 的整体刷新，仍快速混合而无 cutoff。 |
| 热浴条件重抽 | LLP (1.3) 明确规定。 | 单点、可逆、保持 Gibbs 律均不足以推出热浴。 | 普通离散 Metropolis 在 \(\beta=0\) 每步必翻转，具有周期 2。还可取趋零的正耦合得到快速混合但无 cutoff 的 Metropolis 例子，见下文。 |
| 每一步均匀、独立随机选点 | LLP 定义的齐次 Markov 更新核。 | 不由图传递性推出。均匀核可用独立均匀随机变量实现。 | **有反例。** 独立公平自旋中指定一点以 \(1/(n\log n)\) 的概率被选，其余均分剩余概率。该点产生 \(n\log n\) 尺度的指数尾，无 cutoff。系统扫描亦不能直接套用稿件的生成元。 |
| 离散时间，以一次更新为单位 | LLP 原始时间约定。 | 是更新核的计时选择。 | 改为连续时间必须控制随机步数及窗口。仅知两个时间尺度同阶不足以转移 cutoff。稿件 §8.3 使用 [CSC] 完成比较。 |
| 每点独立速率 1 的 Poisson 时钟 | 作者增加的连续时间表述。 | **能构造。** \(L=n(T-I)\)，Poisson 叠加后总速率为 \(n\)，标记顶点均匀。 | 统一改变速率只缩放时间。非均匀速率可能产生单慢点反例。 |
| 独立均匀标记及所有初态共用的单调图形耦合 | 作者采用的证明构造。 | **能。** 热浴概率由条件律决定，非负耦合使其对邻居逐坐标递增。 | 改用其他等价随机实现不会改变链。失去吸引性时，§§4–6 的极端初态夹逼与必要输入论证不再直接成立。 |
| 不可约、可逆、非周期、\(T\) 半正定 | LLP 指出可逆性，稿件其余性质均为推论。 | **能。** 有限耦合保证所有单翻转正概率和自环。每个 \(\Pi_i\) 为条件期望正交投影，平均后仍半正定。 | 无需额外假设。一般单点链可能有负谱或周期性，热浴投影结构不再成立。 |
| 统一正下界 \(p\) 及固定懒化参数 \(\delta\) | LLP 没有额外要求。 | 单图可由有限 \(\beta d\) 得到。序列一致性由稿件 Proposition 3.1 推导。 | 单图自环为正不代表能取固定 \(\delta>0\)。若缺少一致下界，§8.3 的 [CSC] 应用不能直接成立。无需假设 \(T(x,x)\ge1/2\)。 |
| 最坏确定初态 | LLP (1.4) 明确规定。 | 对最坏随机初态取上确界与最坏确定初态等价，由 TV 的凸性得到。 | 改为某个指定初态会改变命题。从平衡律出发距离恒为零。仅证明全正初态 cutoff 也不足以自动推出最坏初态结论。 |
| 总变差距离 TV | LLP (1.4) 明确规定。 | 不能由混合或可逆性推出其他距离意义下的同一结论。 | 以独立公平自旋为例，连续时间 TV 中心为 \(\frac12\log n+O(1)\)，分离距离中心为 \(\log n+O(1)\)。不能直接替换。 |
| 固定混合阈值 \(1/4\) | LLP (1.5) 明确规定。 | 在快速混合上界中，任意固定小于 \(1/2\) 的正阈值可由标准 TV 收缩比较互换。 | 若阈值依赖 \(n\) 或过于接近 1，不能直接采用同一论证。固定 \(1/4\) 无实质缩窄。 |
| \(t_{\rm d}(1/4)=O(n\log n)\) | **原猜想的核心前提。** | 不能由铁磁性、零场、传递性等结构条件推出。 | **有已发表研究中的明确反例。** 临界 Curie–Weiss 模型混合时间为 \(\Theta(n^{3/2})\)，无 cutoff，见 [Ding–Lubetzky–Peres，Theorem 2](https://arxiv.org/pdf/0806.1906#page=4)。 |
| 用固定精度混合时间比值定义 cutoff | 与 LLP 的窗口定义等价。 | 在中心发散及距离单调的条件下，可由分位数比较得到等价表述。 | 稿件进一步给出具体窗口 \(O(n)\) 和 \(O(1)\)，强于仅断言 cutoff。不能把固定精度误解成对所有趋零精度一致。 |
| \(\sup_j\chi_j<\infty\) | 作者提出的替代充分条件之一。 | 按稿件 Proposition 3.1 和附录 A，由原快速混合假设推出。这一步是实质性数学结果。 | 若删除而仅保留 \(\sup\beta d<\infty\)，临界 Curie–Weiss 即为反例。原证明的外部配套稿 [A] 尚未独立核实。 |
| \(\sup_j\beta_jd_j<\infty\) | 作者提出的另一替代充分条件。 | 按 Proposition 3.1，由快速混合推出。连通图序列上，亦可由一致磁化率界及 (2.6) 推出。 | 对不连通图，单独的磁化率界不足。取大量独立同构边、\(\beta_j\to\infty\)，磁化率始终小于 2，分量谱隙却趋于零。 |
| 自旋翻转对称性、相关矩阵等行和、\(\operatorname{Var}_\pi S=n\chi\)、(2.5)–(2.6) | §2 的结构性推论。 | **能。** 分别来自零场、统一耦合下的顶点传递、单调耦合和铁磁 Griffiths 不等式。 | 这些性质在非均匀场、非传递或受挫系统中可能失效。它们不是作者隐藏加入的独立前提。 |
| 完整 carré du champ、Dirichlet 形式及方差恒等式 (2.2)–(2.4) | 作者采用的分析框架。 | **能。** 由指定的有限状态生成元及可逆性直接得到。 | 加入额外跳跃后必须同步修改 \(\Gamma\)。§9.2 展示遗漏整体刷新能量会使方差估计失效。 |

### 2.3 几个关键反例的直接验证

以下为本次核查给出的直接构造，除明确标注的文献结果外，不归于外部论文。

**（1）删除顶点传递性或统一边耦合。**

取一条边和 \(n-2\) 个孤立点，令

\[
1-\tanh\beta_n=\frac1{\log n}.
\]

令慢边两端自旋分别为 \(x_1,x_2\)。在均匀随机扫描热浴下，

\[
T(x_1+x_2)
=\left(1-\frac1{n\log n}\right)(x_1+x_2).
\]

因此从全正初态出发，

\[
d_{\rm d}(k)\ge
\frac12\left(1-\frac1{n\log n}\right)^k.
\]

另一方面，孤立点可通过首次更新耦合，慢边的极端初态耦合具有上述相同的衰减因子，故

\[
d_{\rm d}(k)
\le n e^{-k/n}
+2e^{-k/(n\log n)}.
\]

于是 \(t_{\rm d}(1/4)=O(n\log n)\)，但松弛时间至少为 \(n\log n\)。谱隙与混合时间的乘积保持有界，不能出现 cutoff。也可直接用以上两界选择两个固定精度，得到不趋于 1 的分位数比值。

将底图改为完美匹配，仅保留一条边的上述正耦合，其余边耦合置零，动力学完全相同。此时底图顶点传递，说明允许任意边权后结论也会失败。

若允许任意非均匀外场，则可在完美匹配上保持所有边耦合等于上述 \(\beta_n\)，仅让一条边保持零场，其余点施加足够强的正外场。后者在 \(O(n\log n)\) 步内以高概率全部刷新到正号，前者依然产生同一慢模态。

**（2）删除均匀扫描。**

取 \(\beta=0\)，所有自旋独立公平。指定一点的更新概率为 \(q_n=1/(n\log n)\)，其余点均分剩余概率。该点在 \(k\) 步后的边际 TV 距离为

\[
\frac12(1-q_n)^k.
\]

其余点可在 \(O(n\log n)\) 步内通过首次更新耦合。因此整链快速混合，但保留 \(n\log n\) 尺度的单坐标指数尾，无 cutoff。

**（3）热浴不能直接替换为普通离散 Metropolis。**

取 \(n=2m\) 个顶点组成完美匹配，所有边的耦合相同，选择

\[
q_n=1-e^{-2\beta_n}=\frac1{n\log n}.
\]

每步均匀选点并提出翻转。在单条边上均匀选端点的 Metropolis 核具有特征值

\[
1,\quad q_n,\quad 0,\quad -(1-q_n).
\]

全链为这些单边核的随机扫描乘积，故也有特征值 \(-(1-q_n)\)，来自所有分量负特征函数的乘积。因而

\[
d_{\rm d}(k)\ge \tfrac12(1-q_n)^k.
\]

同时，张量积谱展开给出 \(O(n\log n)\) 混合上界。具体地，除最高和最低两个谱端点外，与任一端点相差 \(r\) 个局部特征模式的项，其特征值绝对值至多 \(1-r/(2m)\)，项数及归一化特征函数平方可由 \(\binom mr C^r e^{O(mq_n)}\) 控制。取充分大的固定 \(C_0\) 和 \(k=C_0n\log n\)，这些项在平方 \(L^2\) 距离中的总贡献趋于零，最低端点贡献为 \(O(e^{-2C_0})\)。

故该模型仍满足快速混合上界，但负谱导致慢衰减而无 cutoff。此例保留了顶点传递、统一有限铁磁耦合、零场及均匀扫描，说明更新规则的区别有实质意义。

**（4）不连通图上磁化率界不能单独替代快速混合。**

取 \(n/2\) 条互不相交且耦合相同的边，令 \(\beta_n\to\infty\)。则

\[
\chi_n=1+\tanh\beta_n<2,\qquad
\lambda_{\rm comp}=1-\tanh\beta_n\longrightarrow0.
\]

每点速率 1 的连续时间动力学满足

\[
t_*(1/4)\gtrsim
\frac{\log n}{1-\tanh\beta_n}.
\]

因此 \(\chi_n\) 一致有界仍不能保证 \(O(\log n)\) 的连续混合上界，也不能保证 (1.2) 的一致常数。稿件为不连通情形增加的第二个替代条件确有必要保留。该例本身并不否定更慢时间尺度上的 cutoff。

## 三、结论

1. **从命题覆盖范围看，Theorem 1.1 完整覆盖 LLP Conjecture 1 的原始表述。** 零场、统一铁磁耦合、单点热浴、均匀随机扫描、最坏确定初态及 TV 距离均来自 LLP 原文。没有发现作者通过这些限定实质性缩小原猜想。

2. **稿件还给出了更强的结论。** 包括允许耦合与度数随规模变化、明确处理不连通图、离散 \(O(n)\) 窗口、连续 \(O(1)\) 窗口，以及一致的局部 Poincaré 与梯度估计。磁化率及 \(\beta d\) 的一致界在主命题中属于待证明的推论，未被额外假定。

3. **原猜想范围内未发现遗漏的模型类别。** 任意非均匀相互作用、外场、反铁磁系统、Metropolis 更新、非传递图及 [Sa, Problem 2.8] 的一般情形均超出 LLP 原始猜想。部分扩大版本已有上述直接反例。

4. **尚存的核查缺口是 [A]。** 已核文献未发现足以否定主定理应用的引用错误，但 [A] 的原文和版本无法独立确认。附录 A 提供了在本稿内部审查该关键方向的可能性，仍应另行逐步验证其证明。

**最终判断：就假设、定义及结论的逻辑覆盖而言，属于完整覆盖 LLP 原猜想。此次文献与假设审计尚不足以认证整篇证明已经无误。**