### 逐项审查判定

（注：题面待核断言 (8)、(2) 及问题 2 所称“式 (6)”分别对应原文式 (4)、式 (1) 第二式与式 (7)，下文按原文编号说明。）

#### 1. §5.1 删点似然比 $S_i^x$、局部性与四阶矩：**成立**（需写明可测与可积条件）
- **换测度式 (5) 的适用范围**：$G$ 须对 $\sigma(\mathcal O_i)\vee\mathcal F_{(1,t]}$ 可测（$\mathcal F_{(1,t]}$ 为后段全部独立随机数），作为 $(\mathcal O_i,\omega_{(1,t]})$ 的**同一**可测函数在 $x,x^i$ 下取值一致（不显式依赖 $x_i$），且在 $\mathbb P_x,\mathbb P_{x^i}$ 下均可积（从而 $\mathbb E_x|R_i^x G|=\mathbb E_{x^i}|G|<\infty$）。由于 $x_{-i}=(x^i)_{-i}$，$Y$ 是 $\mathcal O_i$ 的同一可测函数，故 $Z=f(F(Y))$ 合法。
- **消去与半径 2**：全记录含“钟时+写入符号”，且热浴重抽不依赖本点旧值；对 $v\not\sim i$，$k_v$ 仅依赖 $x_{-i}$ 与 $o_{-i}$，严格正且在 $x,x^i$ 下相同，在比值中精确消去。$B_b(o,z)$ 仅涉及 $i$ 的邻点（半径 1）及其邻点（半径 $\le 2$），故 $R_i^x$ 只读 $B_2(i)$ 初值、$B_2(i)\setminus\{i\}$ 记录和 $Y_i$，正确。
- **四阶矩界 (6)**：由 $B_b\in[(1-e^{-1})p^{1+J_i},1]$ 及真实无条件下 $J_i\sim\mathrm{Pois}(\deg i)$（$\deg i\le D$），得 $\mathbb E_x|S_i^x|^4\le C_3(D,p)<\infty$，与 $n,x,i$ 无关，成立。

#### 2. §5.2 式 (7)：**成立**
- $H_{ir}$ 仅依赖 $U$ 和 $B_r(i)\setminus\{i\}$ 的首段钟时，不读 $i$ 的钟及任何写入符号，故 $H_i=\sum_r H_{ir}$ 与 $1-H_i$ 均对 $\sigma(\mathcal O_i)\vee\mathcal F_{(1,t]}$ 可测且律与初态无关。
- 在大耦合下，$1-H_i$ 于两起点一致；反追分歧并删回路可得合格简单路，故 $\{1-H_i=1\}$ 上 $Y^x|_U=Y^{x^i}|_U$，由本质变量定义得 $Z^x=Z^{x^i}$，从而 $\mathbb E_{x^i}[Z(1-H_i)]-\mathbb E_x[Z(1-H_i)]=0$。
- **可测性要求**：将 $\mathbb E_{x^i}[ZH_i]-\mathbb E_x[ZH_i]$（或将无路径项写为 $\mathbb E_x[S_i^x Z(1-H_i)]=0$ 后与 $\mathbb E_x[S_i^x Z]$ 相减）化为 $\mathbb E_x[S_i^x ZH_i]$ 确实**需要** $Z(1-H_i)$ 与 $ZH_i$ 对 $\sigma(\mathcal O_i)\vee\mathcal F_{(1,t]}$ 可测，此处满足。再对 $G=H_{ir}$ 用 (5) 得 $\mathbb E_x T_i=0$，推出 (7)。

#### 3. §5.3 远点正交 (8) 与 $r\ne r'$ 交叉项：**成立**
- 当 $\operatorname{dist}(i,j)>\max(2,r)$ 时，$i\notin B_2(j)\cup B_r(j)$ 且 $j\notin B_r(i)$。于是 $H=H_{ir}H_{jr}$ 不读 $i,j$ 的钟，同时对 $\sigma(\mathcal O_i)\vee\mathcal F_{(1,t]}$ 与 $\sigma(\mathcal O_j)\vee\mathcal F_{(1,t]}$ 可测，且律与初态无关；$S_j^x$ 对 $\sigma(\mathcal O_i)$ 可测且作为 $\mathcal O_i$ 的函数与 $S_j^{x^i}$ 相同，且 $L^4$ 界保证可积。
- 第一次对 $i$ 用 (5)（$G=HS_j^x$）得 $\mathbb E_{x^i}[HS_j^{x^i}]-\mathbb E_x[HS_j^x]$；第二次分别在 $x^i,x$ 下对 $j$ 用 (5)（$G=H$），两项各自为 $0$。两步均合法。
- **不同 $r,r'$ 交叉项**：无需正交。作者先对每个固定 $r$ 界出 $\|\sum_i z_i T_{ir}\|_2$，再在 $L^2(\mathbb P_x)$ 中对有限和 $0\le r\le n-1$ 用三角不等式直接绕开交叉项，合法。

#### 4. §5.3 式 (9)、Gram 稀疏求和与 $\ell^2$ 对偶：**成立**
- **是 $a(t-1)$ 而非 $\sqrt{a(t-1)}$**：作者先对首段全随机性取条件，利用后段独立与 $\Pr(v_r\in U)\le a(t-1)$ 把 $a(t-1)$ 提到外面，再对每条固定简单路用 Cauchy–Schwarz 得 $\mathbb E_x[(S_i^x)^2\mathbf 1_{E_\gamma}]\le C_3^{1/2}/\sqrt{r!}$。因此得到的是更锐的 $a(t-1)$，合法。
- 行稀疏度至多 $|B_{\max(2,r)}(i)|\le (D+1)^2(D+1)^r$；配合 $|\mathbb E_x[T_{ir}T_{jr}]|$ 的 Cauchy–Schwarz 界、$2|z_iz_j|\le z_i^2+z_j^2$、收敛级数 $\sum_r [D(D+1)]^{r/2}/(r!)^{1/4}<\infty$，以及对单位向量 $z$ 取 $\ell^2$ 对偶与 $c_i\le 1$，严格推出原文 (4)（题面 (8)）。

#### 5. §6 吸收论证：**成立**
- 微分 $s\mapsto P_{t-s}[(P_sf)^2]$ 即得 $V_tf=2\int_0^t P_{t-s}\Gamma(P_sf)\,ds$；展开可得精确恒等式 $P_{t-s}V_sf=V_tf-V_{t-s}(P_sf)\le V_tf$。
- 取固定 $T\ge 1$ 使 $2\int_T^\infty k(s)\,ds\le 1/2$：当 $t\le T$ 时尾段为空，直接得界；当 $t>T$ 时切分并利用有限状态空间上 $V_tf(x)<\infty$ 安全移项，得 $V_tf\le C_P P_t\Gamma f$（$C_P=4\int_0^T B(s)\,ds$），回代 (4) 并以 (10) 补 $t\le 1$ 即得 (1)。

#### 6. “证得太多”检验：未证得太多，反例均在对应步骤失效
- **(a) 全局刷新链（速率 $1/\log n$）**：① **输入失效**：$q_n(t)\ge e^{-t/\log n}$ 不满足与 $n$ 无关的指数衰减（若强行代入 $n$ 依赖衰减，§6 需 $T\asymp\log n$，导致 $C_P\asymp e^{c\log n}$ 发散）。② **动力学结构失效**：纯全局刷新无单点独立钟，无刷新时 $Y_i=x_i$ 确定，$B_{-x_i}(o,Y_i)=0$，§5.1 似然比不存在；若是 Glauber 叠加全局刷新，§6 方差恒等式对应的是含非局部刷新项的完整 $\Gamma$，而非单点 $\Gamma$。
- **(b) 低温 $\chi\to\infty$**：**输入 $q(t)\le C_0e^{-c_0t}$ 失效**（若同时 $\beta_n\to\infty$，则 $p\to 0$ 还使 §5.1 的 $C_3$ 与 §6 的 $B(s)$ 失效）。对总磁化强度 $f(x)=\sum_v x_v$，若 $a(t)\le C_1e^{-c_1t}$ 成立，由单调耦合 $|P_tf(x^i)-P_tf(x)|\le 2a(t)$ 及平衡态方差恒等式即得 $\chi_n=\mathrm{Var}_\pi(f)/n\le 4\int_0^\infty a(t)^2\,dt<\infty$，故 $\chi_n\to\infty$ 必然破坏一致指数衰减输入。

#### 7. 附加断言判断：**前半为真，后半为假（整体不成立）**
- **前半为真**：对任意 $T\ge 1$，$\mathcal O_i(T)\subset\sigma(\mathcal O_i(1),\mathcal R_{(1,T]})$；给定 $\mathcal O_i(1)$ 已完全确定 $X_1$，故后段全记录 $\mathcal R_{(1,T]}$ 在 $x,x^i$ 下条件律相同，从而 $R_i^x(T)=\mathbb E_x[R_i^x(1)\mid\mathcal O_i(T)]$。由 Jensen 不等式，$\mathbb E_x|S_i^x(T)|^4\le \mathbb E_x|S_i^x(1)|^4\le C_3$ 对所有 $T\ge 1$ 一致成立。（但作者 §5.1 原界依赖 $J_i(T)\sim\mathrm{Pois}(\deg i\cdot T)$ 会随 $T$ 指数增长，不能直接推出该一致界。）
- **后半为假**：不能把首段取为 $[0,t/2]$。此时 §5.3 式 (9) 的有序单纯形体积 $1/r!$ 变为 $(t/2)^r/r!$，Gram 求和因子 $\big(\sum_r [D(D+1)]^{r/2}((t/2)^r/r!)^{1/4}\big)^2$ 按 $\exp(\Omega(D^2 t))$ 增长，在 $c_1$ 较小时会彻底压倒 $a(t/2)\le C_1e^{-c_1t/2}$，无法得到指数衰减的反向 Poincaré。

---

### 总判定与必须修正处
- **总判定**：在给定输入下，§5–§6 证明待核断言 (8) 与 (2) **整体成立**，核心机制正确，无实质缺口。
- **建议／必须修正处**（均为严格化表述，无结构性错误）：
  1. §5.1 明确式 (5) 要求 $G$ 对 $\sigma(\mathcal O_i)\vee\mathcal F_{(1,t]}$ 可测、不显式依赖 $x_i$，且在 $\mathbb P_x,\mathbb P_{x^i}$ 下均可积。
  2. §5.2 写清无路径部分期望差为零来自大耦合，而对 $Z(1-H_i)$（或 $ZH_i$）用 (5) 是将期望差化为 $\mathbb E_x[S_i^x ZH_i]$。
  3. §6 补明 $t\le T$ 情形（尾积分为空）及有限状态空间保证 $V_tf(x)<\infty$ 从而移项合法。
