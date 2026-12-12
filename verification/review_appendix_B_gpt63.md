# Appendix B 独立审稿报告

## 1. 裁决

**不成立（fails）。** 命题 B.1 和推论 B.5 的常数均有误，且存在明确反例。引理 B.2–B.4 及式 (B.3) 成立。将主结论中的常数 \(1\) 改为 \(3/2\)，原证明即可修复。

## 2. 审稿发现

### 1. 命题 B.1 的最后一个不等式错误（第 49–53 行）

**严重程度：致命（fatal）。**

第 51 行声称
\[
\sqrt{\varepsilon(1-\varepsilon)}\le\varepsilon.
\]
事实上，对所有 \(0<\varepsilon<1/2\)，严格反向不等式成立。因此第 53 行的结论不能推出。

**修正。** 取
\[
u=\frac1{\gamma_\star}
\log\frac{\sqrt{1-\varepsilon}}{\varepsilon^{3/2}}.
\]
由 (B.3) 得
\[
d_x(s+u)
\le e^{-\gamma_\star u}
\sqrt{\frac{1-\varepsilon}{\varepsilon}}
=\varepsilon.
\]
故原论证实际证明的是
\[
\boxed{
t_x(\varepsilon)-t_x(1-\varepsilon)
\le
\frac1{2\gamma_\star}
\log\frac{1-\varepsilon}{\varepsilon^3}
\le
\frac{3}{2\gamma_\star}\log\frac1\varepsilon.
}
\]
这里 \(3/2\) 是该估计直接给出的统一系数，未断言其为最优常数。

### 2. 命题 B.1 本身为假（第 7–10 行）

**严重程度：致命（fatal）。**

以下反例排除了仅通过改进证明来保留原命题的可能。

取 \(\Omega=\{0,1\}^7\)，七个坐标独立地各以速率 \(1/2\) 翻转，即
\[
Lf(y)=\frac12\sum_{i=1}^7[f(y^{(i)})-f(y)],
\]
其中 \(y^{(i)}\) 表示翻转第 \(i\) 个坐标。该链不可约，平稳分布为均匀分布。取 \(x=(1,\ldots,1)\)。

**局部庞加莱常数。** 有
\[
\mu_t=\operatorname{Bernoulli}(p_t)^{\otimes7},
\qquad p_t=\frac{1+e^{-t}}2.
\]
记 \(\Delta_i f\) 为固定其余坐标后两个函数值之差。由乘积测度的方差张量化（逐坐标应用全方差公式和 Jensen 不等式），
\[
\operatorname{Var}_{\mu_t}f
\le p_t(1-p_t)\sum_i\mu_t[(\Delta_i f)^2]
=4p_t(1-p_t)\mu_t(\Gamma f).
\]
单坐标函数取等号，故
\[
\gamma(\mu_t)=\frac1{4p_t(1-p_t)}
=\frac1{1-e^{-2t}},
\qquad \gamma_\star=1.
\]

**混合时间。** 取 \(\varepsilon=1/128\)。由于
\[
d_x(0)=1-\frac1{128}=1-\varepsilon,
\]
故 \(t_x(1-\varepsilon)=0\)。

取多数事件 \(A=\{y:\sum_i y_i\ge4\}\)，则 \(\pi(A)=1/2\)。令
\[
F(r)=\Pr\!\left\{\operatorname{Bin}
\left(7,\frac{1+r}{2}\right)\ge4\right\}.
\]
直接求导得
\[
F(0)=\frac12,\qquad
F'(r)=\frac{35}{32}(1-r^2)^3.
\]
在 \(t=\log128\) 时，\(e^{-t}=\varepsilon\)，因此
\[
\begin{aligned}
d_x(\log128)
&\ge F(\varepsilon)-F(0)\\
&\ge\frac{35}{32}(1-\varepsilon^2)^3\varepsilon\\
&>\varepsilon.
\end{aligned}
\]
由连续性和单调性，
\[
t_x(\varepsilon)-t_x(1-\varepsilon)
>\log128
=\frac1{\gamma_\star}\log\frac1\varepsilon.
\]
原命题被严格否证，且反例本身可逆。

**修正。** 采用发现 1 中的修正版。

### 3. 推论 B.5 同样为假（第 55–60 行）

**严重程度：致命（fatal）。**

上述反例具有顶点传递性，所有起点的局部庞加莱常数和混合距离均相同。因此可取 \(C=1\)，且 \(t_*(a)=t_x(a)\)。第 57 行亦被同一反例否证。第 60 行的第一步依赖错误的命题 B.1。

**修正。** 明确规定 \(C>0\)，并将结论改为
\[
\boxed{
t_*(\varepsilon)-t_*(1-\varepsilon)
\le\frac C2\log\frac{1-\varepsilon}{\varepsilon^3}
\le\frac{3C}{2}\log\frac1\varepsilon.
}
\]
原有取最大值的步骤可以保留。

### 4. 自包含性声明不准确（第 3、14 行）

**严重程度：轻微（minor）。**

第 14 行直接援引有限不可约链的收敛定理，故原稿严格而言尚未自包含。收敛结论本身正确。

**修正。** 补入以下证明。取 \(\lambda>\max_y\sum_{z\ne y}q(y,z)\)，令 \(K=I+L/\lambda\)。由不可约性，
\[
P_1=e^{-\lambda}\sum_{k\ge0}\frac{\lambda^k}{k!}K^k
\]
逐项非负且所有矩阵元素严格为正。令
\[
b=\sum_z\min_yP_1(y,z)>0.
\]
提取各行质量为 \(b\) 的公共部分，得到
\[
\|\mu P_1-\nu P_1\|_{\rm TV}
\le(1-b)\|\mu-\nu\|_{\rm TV}.
\]
迭代并利用连续时间的单调性即得 \(d_x(t)\to0\)。

### 5. 两处参数约定缺失（第 5、38、55 行）

**严重程度：轻微（minor）。**

- 单点空间下 \(\gamma_\star=+\infty\)，应明确约定 \(1/(+\infty)=0\)，或在命题中单独处理该情形。
- 推论 B.5 应明确 \(0<C<\infty\)。若允许负 \(C\)，则假设自动满足而结论右侧为负，显然错误。

## 3. 已核验且正确的部分

| 位置 | 核验结论 |
|---|---|
| 第 5 行 | 生成元、\(\Gamma\) 展开及其 \(1/2\) 系数正确。 |
| 引理 B.2 | 总变差的等价表示、马尔可夫核收缩性、连续性、单调性、收敛性以及分位时间的可达性均正确。 |
| 引理 B.3 | 可容许常数集合闭合，取有限下界 \(g\) 合法。反向半群求导、均值恒定、\(V'=2\mu_r(\Gamma h_r)\)、指数 \(2g\) 及不等式方向均正确。 |
| 式 (B.1) | 通过连续性延拓至 \(s=0\) 合法，\(s=t\) 时取等号。令时间区间整体趋于无穷得到平稳版本亦正确。 |
| 引理 B.4 | 公共部分分解、混合方差公式及系数 \(\sqrt{d/(1-d)}\) 均正确。\(d=0\) 已妥善处理。 |
| 第 38 行 | 非单点空间中 \(\gamma_\star<\infty\) 的论证正确，无需下确界实际取得。 |
| 第 40–47 行 | 式 (B.3) 正确。两个示性函数的标准差各至多 \(1/2\)，相加至多 \(1\)，没有遗漏因子。 |
| 第 49 行 | \(\varepsilon=1/2\) 时窗口为零。即使 \(s=0\)，仍有 \(d_x(s)\le1-\varepsilon\)，此处正确。 |
| 第 60 行 | 在逐起点窗口界成立的前提下，取最大值的推理正确。 |
| 全文 | 有效论证均不需要可逆性。 |

**审阅范围：** 已直接读取 `R_brief.md` 和 `appendix_B.md` 全文。所有推导及反例均独立核验，未查阅外部文献或其他审稿意见。