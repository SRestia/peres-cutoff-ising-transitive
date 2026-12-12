# Cutoff for fast-mixing Ising heat-bath dynamics on vertex-transitive graphs

Shuo Zhang ([ORCID 0009-0001-3612-7703](https://orcid.org/0009-0001-3612-7703)), with Claude (Anthropic), GPT (OpenAI) and Gemini (Google); see the contribution statement before the references.

> **Status (12 December 2026, v1.2): complete proof with a verification record — not peer reviewed.**
> The proof was written by an AI system (GPT-6.3 Astra, OpenAI). Verification, all by reviewers who did not write the text and worked without each other's reports, each review containing a deliberately planted false claim, all of which were caught:
> (i) the core argument (Sections 4–7) and the reductions, in three reviews by two non-author vendors (one by Gemini 4 Neon, two by Claude);
> (ii) the whole manuscript including Appendix A, in five segment reviews by fresh GPT-6.3 Astra sessions (Sections 1–3, 4–5, 6–7, 8–9, Appendix A against the companion preprint) and two further reviews by Gemini 4 Neon (Sections 1–3 and 8; Section 3.1 and Appendix A);
> (iii) a reference check of every cited result against its source, an audit of every hypothesis against the original conjecture (conclusion: the theorem covers Conjecture 1 as formulated), and citation-tracking literature searches (about 460 citing records screened) that found no earlier proof.
> The whole-manuscript reviews found no gap beyond the planted claims and a few minor points, all corrected in this version. There is no peer review and no formal (Lean) verification. The only unrefereed input is our companion preprint [A]: the special case of the Pedrotti–Salez theorem [PS] that is used is proved in Appendix B, written by GPT-6.3 Astra and checked by a separate session whose copy contained a planted false constant, which was caught. All constants are non-constructive, so the window bounds are qualitative. The review reports are at <https://github.com/SRestia/peres-cutoff-ising-transitive/tree/main/verification>.

## Abstract

Consider the zero-field ferromagnetic Ising model on a finite vertex-transitive graph with $n$ vertices. If uniform random-scan heat-bath dynamics mixes in $O(n\log n)$ updates, it exhibits worst-case total-variation cutoff with a window of at most order $n$. With rate one at each site the window is bounded. Both the common edge coupling and the degree may vary, and the graph may be disconnected. This proves Conjecture 1 of Levin, Luczak and Peres in this setting. The reduction to bounded susceptibility uses our companion preprint [A]. We give the relevant argument in Appendix A. The main step is a Poincaré inequality uniform over all transition probabilities. In bounded degree, we first show that the expected number of essential inputs of a spin decays exponentially. Integrating out one site's update history then gives a local likelihood ratio. An orthogonality argument turns these ratios into a reverse Poincaré inequality with a decaying coefficient, which can be absorbed in the variance identity. In high degree a direct squared-gradient estimate suffices. We conclude with the local window theorem of Pedrotti and Salez.

## 1. Introduction and main result

How much does the order of the mixing time tell us about the shape of the approach to equilibrium? For Ising Glauber dynamics, Levin, Luczak and Peres [LLP, Conjecture 1] record a conjecture of Peres that on transitive graphs an upper bound of order $n\log n$ already forces cutoff. They proved it for the complete graph in the high-temperature regime. On general transitive graphs the mixing-time hypothesis contains no explicit spatial information. In particular it gives no bound on the growth of balls.

We use finite simple undirected graphs. The field is zero and every edge of a given graph has the same finite coupling $\beta\ge 0$, in the convention of §2. This absorbs the common interaction strength $J$ of [LLP, (1.3)] into the inverse temperature. Write $t_{\rm d}(a)$ for the mixing time at total-variation level $a$ maximized over deterministic starts in discrete time, and $t_*(a)$ for its counterpart with independent rate-one clocks. Subscripts indexing the sequence are usually suppressed. All logarithms are natural.

**Theorem 1.1.** Let $(G_j,\beta_j)$ be any sequence as above with $G_j$ vertex-transitive and $n=|V(G_j)|\to\infty$. Suppose that the discrete chain chooses one uniform vertex independently at every step and redraws its spin from the conditional Gibbs law. If $t_{\rm d}(1/4)=O(n\log n)$, put $m_n=t_*(1/4)$. Then
$$
\tfrac12\log n-O(1)\le m_n=O(\log n),\qquad
t_*(a)=m_n+O_a(1),\qquad
t_{\rm d}(a)=n m_n+O_a(n)
\tag{1.1}
$$
for every fixed $0<a<1$. In particular, both chains exhibit cutoff. For $0<\varepsilon<1/2$ the differences of the mixing times at $\varepsilon$ and $1-\varepsilon$ are $O_\varepsilon(1)$ and $O_\varepsilon(n)$, respectively.

Here and throughout, $\Gamma$ is the **full** carré du champ of the pure single-site generator $L$ in (2.2). Under the hypotheses there are $C_P,C',c>0$ independent of $j$ such that for all $t\ge0$, all real functions $f$ and every configuration $x$,
$$
 V_t f(x)\le C_P P_t\Gamma f(x),\qquad
 \Gamma(P_t f)(x)\le C'e^{-ct}P_t\Gamma f(x).
\tag{1.2}
$$
The same conclusions hold under the alternative assumptions $\sup_j\chi_j<\infty$ and $\sup_j\beta_j d_j<\infty$, where $d_j$ is the degree and $\chi_j$ the susceptibility. For connected graphs the first of these two bounds implies the second.

The constants can depend on the sequence through the two uniform bounds just stated. Their size is of qualitative interest only. The proof selects a time $T_0$ nonconstructively, and even the explicit bounds for $C_3$ and $C_P$ in §§6–7 can be astronomical. The center in (1.1) is a quantile. We do not identify its asymptotic coefficient or assert an optimal window.

**Strategy.** A spectral gap concerns the stationary measure. The window theorem [PS, Theorem 1] uses the same energy density against the law at each time from a given start. Our task is therefore to prove the first inequality in (1.2) simultaneously for every row. Remark 1 of [PS] explicitly proposes exponential gradient sub-commutation with a fixed prefactor as a way beyond positive curvature. We establish this estimate as well. In bounded degree we obtain it *after* proving the variance bound. This order matters because the short-time gradient estimate may grow exponentially.

Section 3 reduces the problem to bounded susceptibility and treats large degrees. Section 4 supplies exponential forgetting of one spin. Sections 5–7 pass from this scalar estimate to (1.2) in bounded degree. Section 8 proves (1.1), and §9 discusses related results and examples. Our use of [A, Theorem 1.1] is confined to the fast-mixing implication. This companion preprint, version 1.2, has not been peer reviewed. Appendix A includes the argument for that implication, with its external correlation input stated explicitly.

## 2. Setup and notation

Let $G=(V,E)$, $\Omega=\{-1,1\}^V$, and
$$
 \pi(x)=Z^{-1}\exp\!\left(\beta\sum_{\{i,j\}\in E}x_ix_j\right),
 \quad S(x)=\sum_{i\in V}x_i,\quad
 \Sigma_{ij}=\pi(x_ix_j),\quad \chi=\max_i\sum_j\Sigma_{ij}.
\tag{2.1}
$$
We write $\pi f$ for expectation. Global spin reversal gives $\pi S=0$. Transitivity makes all row sums equal, so $\operatorname{Var}_\pi S=n\chi$. Write $x^i$ for a flip and $x^{i,\pm}$ for setting spin $i$ to $\pm1$. Set $D_i f=f(x^{i,+})-f(x^{i,-})$, $h_i(x)=\beta\sum_{j\sim i}x_j$, $p_i(x)=(1+\tanh h_i(x))/2$, and $s_i=(1+x_i)/2$. Let $\Pi_i$ redraw spin $i$ with plus probability $p_i$. It is conditional expectation given the other spins and hence an orthogonal projection in $L^2(\pi)$. With $c_i(x)$ the probability to write $-x_i$,
$$
\begin{aligned}
 T&=n^{-1}\sum_i\Pi_i,\qquad L=n(T-I),\qquad P_t=e^{tL},\\
 Lf&=\sum_i(p_i-s_i)D_i f=\sum_i c_i(x)[f(x^i)-f(x)],\\
 \Gamma f&=\tfrac12 L(f^2)-fLf=\tfrac12\sum_i c_i(x)(D_i f)^2,\\
 \mathcal E(f,g)&=-\pi(fLg)
 =\tfrac12\sum_i\pi\!\left[c_i(x)(f(x^i)-f(x))(g(x^i)-g(x))\right].
\end{aligned}
\tag{2.2}
$$
In particular $\mathcal E(f,f)=\pi\Gamma f$. For any upper bound $B$ on $\beta d$,
$$
 p=(1+e^{2B})^{-1}\le c_i(x)\le 1-p,\qquad
 p\le p_i(x)\le 1-p,\qquad T(x,x)\ge p .
\tag{2.3}
$$
Until a uniform bound is established one can take $B=\beta d$ on each graph. Every single flip has positive rate. Both chains are irreducible and reversible, and $T$ is positive semidefinite. We may put $\beta=0$ on edgeless graphs without changing any law.

Write $V_t f=P_t(f^2)-(P_t f)^2$. Two identities used throughout are
$$
 V_t f=2\int_0^t P_{t-s}\Gamma(P_s f)\,ds,\qquad
 P_{t-s}V_s f=V_t f-V_{t-s}(P_s f)\le V_t f\quad(0\le s\le t).
\tag{2.4}
$$
The derivative of $P_{t-s}[(P_s f)^2]$ is $-2P_{t-s}\Gamma(P_s f)$. Integration gives the first formula and expansion of the squares gives the second.

For probability measures $\mu,\nu$, let $\|\mu-\nu\|_{\rm TV}=\max_A|\mu(A)-\nu(A)|$. Set $d_x(t)=\|\delta_xP_t-\pi\|_{\rm TV}$, $d_*(t)=\max_x d_x(t)$, $t_x(a)=\inf\{t\ge0:d_x(t)\le a\}$, and $t_*(a)=\max_x t_x(a)$. Write $d_{\rm d}(k),t_{\rm d}(a)$ for the corresponding worst quantities with $T^k$, $k$ a nonnegative integer. Distances are nonincreasing by contraction. Cutoff means that the ratio of the mixing times at any two fixed levels in $(0,1)$ tends to one. A window $w_n=o(b_n)$ about $b_n\to\infty$ means that each such quantile differs from $b_n$ by $O_a(w_n)$, equivalently the distances at $b_n\pm Cw_n$ tend to the respective extremes in the iterated limit $n\to\infty$, $C\to\infty$ (using upper and lower limits and integer rounding as appropriate). This equivalence follows by testing the two distances at levels $a$ and $1-a$ and using monotonicity; in discrete time it requires $\liminf_n w_n>0$, since otherwise rounding only gives $O_a(w_n+1)$. The discrete window used below is $w_n=n$.

Use independent rate-one Poisson clocks and independent uniform $[0,1]$ marks. At a ring of $i$ write plus if the mark is at most $p_i$. Using these same random variables from every starting state defines an order-preserving random map $F_t$ because each $p_i$ is increasing. Denote the extreme configurations by $+$ and $-$. At any vertex $o$, transitivity, order and spin reversal give
$$
 q_G(t):=\Pr(X_t^+(o)\ne X_t^-(o))
 =\tfrac12(\mathbb E_+X_t(o)-\mathbb E_-X_t(o))
 =\mathbb E_+X_t(o),\qquad \mathbb E_+S(X_t)=nq_G(t).
\tag{2.5}
$$
The graph subscript includes its coupling. In particular $q_G(t)\ge e^{-t}$ by the event of no ring at $o$.

**Correlation facts.** We record a proof of the zero-field Griffiths inequalities used here. For $A\subset V$ put $x_A=\prod_{i\in A}x_i$. Expanding each edge factor as $\cosh\beta_e(1+x_ix_j\tanh\beta_e)$ shows that $\pi x_A\ge0$ for nonnegative couplings, since uniform spin averages of monomials are zero or one. For independent replicas $x,y$, put $u_i=(x_i+y_i)/2$, $v_i=(x_i-y_i)/2$. Given the set where $u_i\ne0$, the nonzero $u$ and $v$ spins are independent zero-field systems on complementary induced graphs with doubled couplings, by $x_ix_j+y_iy_j=2(u_iu_j+v_iv_j)$. Each $x_A-y_A$ expands with nonnegative coefficients in $u,v$ (only odd numbers of $v$ factors survive). Thus $2\operatorname{Cov}(x_A,x_C)=\mathbb E[(x_A-y_A)(x_C-y_C)]\ge0$ by the first inequality. Differentiating a spin expectation with respect to an edge coupling now proves monotonicity. Deleting all edges except a shortest path, whose successive spin products are independent with mean $\tau=\tanh\beta$, gives
$$
 \Sigma_{ij}\ge\tau^{\operatorname{dist}(i,j)}
 \quad\text{within a component},\qquad \chi\ge1+d\tau .
\tag{2.6}
$$
Here the diagonal contribution is one. Spins in different components are independent and centered.

## 3. Reductions and the high-degree case

### 3.1. The susceptibility input and disconnected graphs

**Input A ([A, v1.2, Theorem 1.1]).** For a sequence of finite connected vertex-transitive graphs of orders $m\to\infty$, with the model and discrete heat bath of §2 and arbitrary varying degrees and finite $\beta\ge0$, the conditions
$$
 (1-\lambda_2(T))^{-1}=O(m),\qquad
 t_{\rm d}(1/4)=O(m\log m),\qquad \sup\chi<\infty
$$
are equivalent. Here $\lambda_2$ is the second largest eigenvalue. We use only the implication from mixing to susceptibility. For projections onto components we use its continuous-time form $t_*(1/4)=O(\log m)\Rightarrow\sup\chi<\infty$, proved by the same lower bound [A, §§14–15]. Appendix A derives both forms.

**Proposition 3.1.** Under the mixing hypothesis of Theorem 1.1 there are finite bounds $\chi\le\bar\chi$, $\beta d\le B$ on the entire sequence. With the edgeless convention there is also a bound $\beta\le\bar\beta$.

*Proof.* On connected graphs the hypotheses of Input A hold directly. For use on disconnected graphs, first note that $P_t$ is the mixture of $T^r$ with Poisson weights of mean $nt$. Taking $t=C\log n$ for a sufficiently large fixed $C$, the probability of fewer than $t_{\rm d}(1/4)$ steps is $o(1)$, by Chebyshev's inequality with mean at least twice this threshold. Thus $d_*(t)\le1/4+o(1)$. For a Markov kernel $K$ the contraction coefficient on signed measures of total mass zero is at most $\max_{x,y}\|K(x,\cdot)-K(y,\cdot)\|_{\rm TV}$, by separating positive and negative parts and averaging pairs of rows. Consequently $d_*(2t)\le2d_*(t)^2$, and $t_*(1/4)=O(\log n)$.

Transitivity implies that the graph consists of $k$ isomorphic connected components of order $m=n/k$, each vertex-transitive. Indeed, an automorphism mapping one vertex to another maps their components onto each other. In continuous time the dynamics is the independent product of the component dynamics. The full susceptibility equals that of one component. If $m\ge\sqrt n$, projection bounds the component mixing time by $O(\log n)=O(\log m)$, so the continuous form of Input A applies along these indices.

If $m<\sqrt n$, then $k>\sqrt n$. Let $\lambda$ be the gap of the negative rate-one-per-site generator on a component. Choose a real gap eigenfunction $\phi$ with $\pi_{\rm comp}\phi=0$, $\|\phi\|_\infty=1$ and value $1$ at a chosen start, changing sign if needed. Start all components there. The sum of their $\phi$ values has expectation $ke^{-\lambda t}$ at time $t$ and zero in equilibrium. Both variances are at most $k$ by independence. Testing at half the first mean gives
$$
 d_*(t)\ge1-8e^{2\lambda t}/k .
\tag{3.1}
$$
At a time $C'\log n$ with distance at most $1/4$, this forces $2\lambda C'\log n\ge\log(3k/32)$. Hence $\lambda$ is bounded away from zero for large $n$. The component magnetization has variance $m\chi$ and energy $\sum_i\pi_{\rm comp}(1-\tanh^2 h_i)\le m$, since each update is an orthogonal projection. Its Rayleigh quotient gives $\lambda\le1/\chi$. This proves the asserted susceptibility bound in all cases.

Suppose now that $\beta\to\infty$ on a subsequence of graphs with edges. By (2.6) the degrees are bounded there. Pass further so that either $m\to\infty$ or $m$ is bounded. In the former case balls of any fixed radius have bounded size, so from a root there are geodesics of every fixed length $R$ eventually. Their contribution to $\chi$ is at least $\sum_{r=0}^R\tau^r\to R+1$, a contradiction for large $R$. This also proves the connected assertion in Theorem 1.1 using only bounded susceptibility. In the latter case $m\ge2$ and $k\asymp n$. On the component the indicator of all plus has variance $\pi_{\rm comp}(+)(1-\pi_{\rm comp}(+))$ and energy $\pi_{\rm comp}(+)m/(1+e^{2\beta d})$. Spin symmetry gives $\pi_{\rm comp}(+)\le1/2$, so $\lambda\le2m/(1+e^{2\beta d})\to0$, contradicting (3.1). In fact in this case (3.1) gives $t_*(1/4)\gg\log n$ in the sense of a diverging ratio, and the Poisson comparison above excludes every subsequence with bounded $t_{\rm d}(1/4)/(n\log n)$. Finally $\beta/\tanh\beta$ is bounded on $[0,\bar\beta]$ by continuity at zero. Apply (2.6) once more to obtain $B$. $\square$

Thus disconnected graphs themselves are allowed. The obstruction for many small components with edges is a vanishing component gap. Bounded susceptibility alone would miss it.

### 3.2. A squared-gradient calculation

We work henceforth under $\chi\le\bar\chi$ and $\beta d\le B$, and use $p$ from (2.3). Write $\mathcal G(f)=\sum_i(D_i f)^2$. We first prove a comparison valid without transitivity.

**Lemma 3.2.** If the maximum degree is $d$, $\beta d\le B$, and $|D_i p_j|\le l\,\mathbf1_{\{i\sim j\}}$, then for all $t\ge0$,
$$
 \mathcal G(P_t f)\le e^{-2\kappa t}P_t\mathcal G(f),
 \qquad \kappa=1-dl-\frac{dl^2}{2p}.
\tag{3.2}
$$
One can take $l=\min(1,\beta)$.

*Proof.* The bound on the derivative of $\tanh$ gives the assertion about $l$. Set $g=P_t f$, $u_i=D_i g$, $v_{ij}=D_iD_jg$ for $i\ne j$, and $a_{ij}=D_i p_j$. For $L_j=(p_j-s_j)D_j$ one has
$$
 D_i L_jg=L_j u_i+a_{ij}u_j(x^i)\quad(i\ne j),\qquad
 D_iL_i g=-u_i,\quad L_i u_i=0 .
$$
Indeed in subtracting the two products for $j\ne i$, keep the coefficient $p_j(x)-s_j(x)$ on the difference of $u_j$ and take the other value of $u_j$ on the coefficient difference. Since $u_j(x^i)=u_j(x)-x_i v_{ij}$ and $[u_i(x^j)-u_i(x)]^2=v_{ij}^2$, the square rule from (2.2) yields
$$
 (\partial_t-L)\mathcal G(g)
 =-2\mathcal G(g)+2\sum_{i\ne j}a_{ij}u_i u_j
 +\sum_{i\ne j}(-2x_i a_{ij}u_i v_{ij}-c_j v_{ij}^2).
\tag{3.3}
$$
The middle sum including its factor two is at most $2dl\mathcal G(g)$, by $2|u_i u_j|\le u_i^2+u_j^2$. Each last summand is at most $a_{ij}^2u_i^2/c_j$ by completing the square. Summing gives at most $(dl^2/p)\mathcal G(g)$. Thus the derivative in $s$ of $e^{2\kappa s}P_{t-s}\mathcal G(P_s f)$ is nonpositive. Compare the endpoints to obtain (3.2). $\square$

Since $p\mathcal G/2\le\Gamma\le(1-p)\mathcal G/2$, when $\kappa>0$ equations (2.4) and (3.2) give
$$
 \Gamma(P_t f)\le\frac{1-p}{p}e^{-2\kappa t}P_t\Gamma f,\qquad
 V_t f\le \frac{1-p}{p\kappa}(1-e^{-2\kappa t})P_t\Gamma f.
\tag{3.4}
$$
The second estimate integrates the first against $2P_{t-s}$. The sign of $\kappa$ still needs justification.

### 3.3. Why high degree gives a positive exponent

**Proposition 3.3.** On transitive graphs with the two uniform bounds, as $d\to\infty$,
$$
 1-\beta d=\chi^{-1}+O(d^{-1}).
\tag{3.5}
$$
In particular for all sufficiently large $d$, depending only on $B,\bar\chi$, one can use $l=\beta$ in (3.2) with $\kappa\ge1/(2\bar\chi)$.

*Proof.* We use the equilibrium Poincaré bound of Lemma 4.1 below, whose proof is independent of this proposition and of any dynamical gradient estimate. Write $R=\sum_i(h_i-\tanh h_i)$. Regularity gives $LS=-(1-\beta d)S-R$. By the conditional projection formula and transitivity,
$$
 (1-\beta d)\chi+n^{-1}\pi(SR)=n^{-1}\mathcal E(S,S)
 =\pi(\operatorname{sech}^2 h_o).
\tag{3.6}
$$
Nonnegative correlations and the row sums give $\pi h_i^2\le\beta^2 d\chi=O(d^{-1})$. Hence the right side is $1+O(d^{-1})$.

Flipping a neighbor changes $h_i$ by $2\beta$ in absolute value and changes $h_i^2$ by at most $4\beta(|h_i|+\beta)$. Applying the equilibrium inequality to $h_i^2$ gives
$$
 \operatorname{Var}_\pi(h_i^2)\le C d\beta^2(\pi h_i^2+\beta^2)=O(d^{-2}).
$$
Adding $(\pi h_i^2)^2$ yields $\pi h_i^4=O(d^{-2})$. Put $b_i=\min\{1,(|h_i|+2\beta)^2\}$. Then $\pi b_i^2=O(d^{-2})$. The derivative of $h-\tanh h$ is $\tanh^2 h$, so
$$
 |R(x^v)-R(x)|\le 2\beta\sum_{i\sim v} b_i,\qquad
 \pi[(R(x^v)-R(x))^2]\le4\beta^2d\sum_{i\sim v}\pi b_i^2=O(d^{-2}).
$$
The same equilibrium bound now gives $\operatorname{Var}_\pi R=O(n/d^2)$. Since $\pi S=0$, Cauchy–Schwarz yields $|\pi(SR)|/n=O(1/d)$. Substitute in (3.6) and use $\chi\ge1$. Finally $d\beta^2/(2p)\le B^2/(2pd)$, proving the claim. $\square$

### 3.4. Combining degrees

On every subsequence one may pass further to bounded degrees or to $d\to\infty$. Equation (3.4) proves (1.2) in the latter case eventually. For uniformity one may simply choose a single integer $D\ge1$ so that Proposition 3.3 applies whenever $d>D$. Sections 5–7 treat all $d\le D$ together, using $\bar\beta=B$ there after the edgeless convention. Taking the larger prefactors and the smaller exponent combines the bounds even for oscillating degrees. This step uses no estimate on the growth of balls beyond bounded degree in the second class.

## 4. Single-site forgetting

**Lemma 4.1.** Under $\chi\le\bar\chi$ and $\beta d\le B$ there is $C_{\rm L}$ depending only on $B,\bar\chi$ such that
$$
 \operatorname{Ent}_\pi(g^2)\le C_{\rm L}\mathcal E(g,g),\qquad
 \operatorname{Var}_\pi g\le(C_{\rm L}/2)\mathcal E(g,g)
\tag{4.1}
$$
for every real $g$. Here $\operatorname{Ent}_\pi H=\pi(H\log H)-(\pi H)\log(\pi H)$ for $H\ge0$, with $0\log0=0$.

*Proof.* In the convention of Bauerschmidt and Dagallier [BD, Theorem 1.1, (1.1)–(1.5)], the finite spin law is proportional to $\exp(-b(x,Ax)/2+(h,x))$ with $A$ symmetric positive definite, nonpositive off the diagonal, $\|A\|\le1$, $b>0$, and real field $h$. Write $\chi_s$ for the maximum zero-field two-point row sum at parameter $s$ with the same $A$. For $\mathcal D(g)=\frac12\sum_i\pi[(g(x^i)-g(x))^2]$ their inequality reads
$$
 \operatorname{Ent}_\pi H\le(2/\gamma)\mathcal D(\sqrt H),\qquad
 \gamma^{-1}\le\tfrac12+\int_0^b\exp\!\left(2\int_0^t\chi_s\,ds\right)dt .
\tag{4.2}
$$
Take any integer $D\ge\max(1,d)$ and set
$$
 A=\frac{(D+1)I-\mathrm{Adj}}{2D+1},\qquad b=\beta'=(2D+1)\beta,\qquad h=0 .
$$
The adjacency spectrum lies in $[-D,D]$ by $2|z_i z_j|\le z_i^2+z_j^2$ on edges. Hence the spectrum of $A$ lies in $[1/(2D+1),1]$ and its off-diagonals have the required sign. The diagonal adds a constant to the exponent, and each unordered edge has coefficient $\beta$. At $s\le b$ its coefficient is $s/(2D+1)$, so Griffiths monotonicity from §2 gives $\chi_s\le\chi$. The zero parameter follows by continuity on each finite space. Taking $H=g^2$, using $||a|-|b||\le|a-b|$ and $\mathcal D(g)\le\mathcal E(g,g)/p$, we may take
$$
 C_{\rm L}=\frac{2}{\gamma p},\qquad
 \gamma^{-1}=\tfrac12+\beta'e^{2\beta'\bar\chi}
\tag{4.3}
$$
where $\gamma$ now denotes a permissible lower bound. For bounded degree this works with fixed $D$. For varying degrees take $D=\max(1,d)$ separately, so $\beta'\le3B$ and one can replace $\beta'$ in the bound by $3B$ throughout. Expanding the entropy inequality at $1+\delta g$ gives $2\delta^2\operatorname{Var}_\pi g+o(\delta^2)$ on the left and $C_{\rm L}\delta^2\mathcal E(g,g)$ on the right. This proves (4.1). $\square$

**Proposition 4.2.** For the transitive systems above, $q_G(t)\le C_0e^{-c_0t}$ for all $t\ge0$, uniformly in the graph, with constants depending only on $B,\bar\chi$.

*Proof.* Write $H(\nu\mid\pi)=\pi(r\log r)$ for $r=d\nu/d\pi$. By reversibility the density $r_t$ from any start solves $\partial_t r_t=Lr_t$ and is positive for $t>0$. The scalar inequality $(a-b)(\log a-\log b)\ge4(\sqrt a-\sqrt b)^2$ for $a,b>0$ follows by Cauchy–Schwarz applied to the integral of $u^{-1/2}$ between the two values. Thus
$$
 \frac{d}{dt}H(\nu_t\mid\pi)=-\mathcal E(r_t,\log r_t)
 \le-4\mathcal E(\sqrt{r_t},\sqrt{r_t})\le-\alpha H(\nu_t\mid\pi),
 \qquad \alpha=4/C_{\rm L}.
$$
Integrate from zero by continuity. All plus maximizes the Gibbs weight, so $\pi(+)\ge2^{-n}$ and $H(\delta_+P_t\mid\pi)\le n(\log2)e^{-\alpha t}$.

For the Herbst estimate take $\psi(r)=\log\pi e^{rS}$, $0<r\le1$, and $g=e^{rS/2}$. A flip changes $g$ by at most $(e^r-1)g\le er g$. Divide (4.1) by $\pi e^{rS}$ to get $r\psi'(r)-\psi(r)\le C_{\rm L}e^2nr^2/2$. Integrate $(\psi(r)/r)'$ using $\psi'(0)=0$ to obtain $\psi(r)\le C_{\rm L}e^2nr^2/2$. The entropy variational inequality of Donsker and Varadhan here follows from nonnegativity of entropy relative to $e^{rS-\psi(r)}\pi$ (Jensen's inequality). By (2.5),
$$
 rnq_G(t)=r\mathbb E_+ S(X_t)
 \le H(\delta_+P_t\mid\pi)+\psi(r)
 \le n(\log2)e^{-\alpha t}+C_{\rm L}e^2nr^2/2 .
\tag{4.4}
$$
Take $r=e^{-\alpha t/2}$. This proves the claim with $c_0=\alpha/2$ and $C_0=\log2+C_{\rm L}e^2/2$. Transitivity is crucial here. The factor $n$ cancels because the total magnetization has mean $nq_G(t)$. Testing a single spin directly would lose this cancellation. $\square$

## 5. Essential variables of the graphical map

Fix $D\ge1$, $\bar\beta<\infty$, $\bar\chi\ge1$. In §§5–7 all suprema over graphs range over the entire class of finite transitive systems with $d\le D$, $\beta\le\bar\beta$ and $\chi\le\bar\chi$. We can use $B=D\bar\beta$. All uniform constants in these sections depend at most on this triple, except where a time parameter is indicated.

After fixing every clock and mark in the interval, define
$$
 A_t(v)=\{i:\exists x\in\Omega,\ F_t(x)_v\ne F_t(x^i)_v\},
 \quad N_t(v)=|A_t(v)|,\quad U_t=\bigcup_v A_t(v).
$$
The witness $x$ may depend on the realized map, the input and the output. A function on the cube depends only on its essential variables, by changing the other coordinates one at a time. Put $a_G(t)=\mathbb E N_t(o)$, $b_G(t)=\mathbb E N_t(o)^2$, and $a(t)=\sup_G a_G(t)$. A monotone Boolean function is nonconstant exactly when it differs at the extremes. Consequently
$$
 \Pr(N_t(o)>0)=q_G(t),\quad
 a_G(t)^2\le q_G(t)b_G(t),\quad
 \Pr(i\in U_t)\le\sum_v\Pr(i\in A_t(v))=a_G(t)\le a(t).
\tag{5.1}
$$
The middle bound is Cauchy–Schwarz. For the last one the matrix with entries $\Pr(i\in A_t(v))$ is invariant under simultaneous automorphisms. Its row sums are constant and its column sums are constant. The two constants coincide by summing the finite matrix in both orders. Symmetry of the matrix is unnecessary.

**Lemma 5.1.** For each fixed $s\ge0$ the variables $N_s(v)$ have uniformly bounded moments of every fixed positive integer order, and
$$
 \sup_{G,v}\sum_w[\operatorname{Cov}(N_s(v),N_s(w))]_+\le K_s<\infty ,
\tag{5.2}
$$
where $K_s$ depends only on $s,D$ and $[z]_+=\max(z,0)$.

*Proof.* Let $R_v$ be the maximum length $r$ of a walk $v=v_0,\ldots,v_r$ with strictly decreasing ring times at the successive departure vertices $v_0,\ldots,v_{r-1}$ in the interval of length $s$. Length zero is allowed. For a fixed walk the expected number of choices of rings is $s^r/r!$. Indeed, conditional on counts the ring times at each vertex are unordered independent uniforms before sorting. If a site occurs $j$ times one chooses an ordered tuple of distinct rings, with expected count $\mathbb E[(M)_j]=s^j$ for $M\sim\mathrm{Pois}(s)$ by its mass formula. The probability of the prescribed strict order is $1/r!$. Thus
$$
 \Pr(R_v\ge r)\le (Ds)^r/r!,\qquad
 N_s(v)\le |B_{R_v}(v)|\le(D+1)^{R_v}.
\tag{5.3}
$$
Here $B_r(v)$ is a graph ball, bounded by counting length $r$ walks allowing stays. To evaluate a spin one follows its last update backwards, querying the neighbors just before that ring, stopping at initial spins. This proves the second bound and the moment assertion.

For $0<k=\operatorname{dist}(v,w)<\infty$ put $r=\lceil k/2\rceil$. The truncated variable $N'_v=N_s(v)\mathbf1_{\{R_v<r\}}$ uses only clocks and marks in $B_{r-1}(v)$. Existence of a walk of length $r$ uses clocks only at the departure sites, and on its complement evaluation never leaves this ball. The two truncated variables are independent because $2(r-1)<k$. They are nonnegative and at most their originals, so writing $N_v=N_s(v)$,
$$
 \operatorname{Cov}(N_v,N_w)
 \le\mathbb E[N_vN_w\mathbf1_{\{\max(R_v,R_w)\ge r\}}]
 \le C_{s,D}\sqrt{(Ds)^r/r!}.
$$
The last inequality uses Cauchy–Schwarz, the fourth moments and a union bound. Different components are independent. Include the diagonal term $w=v$ separately as $\operatorname{Var} N_v\le\mathbb E N_v^2$. The sum of the remaining bounds is finite since there are at most $(D+1)^k$ sites at distance $k$, and the factorial dominates the resulting exponential. $\square$

**Proposition 5.2.** There exist $C_1,c_1>0$ such that
$$
 a(t)\le C_1e^{-c_1t}\qquad(t\ge0).
\tag{5.4}
$$

*Proof.* Run an interval of length $s$, then an independent interval of length $t$. Conditional on the latter map, let $J$ be its essential input set for $o$. The composite map has at most $\sum_{v\in J}N_s(v)$ essential inputs there. Indeed, any change of output requires a change at some intermediate coordinate in $J$. The conditional mean of this sum is $a_G(s)|J|$, and by (5.2) its conditional variance is at most $K_s|J|$. Taking expectations yields
$$
 a_G(t+s)\le a_G(s)a_G(t),\qquad
 b_G(t+s)\le a_G(s)^2 b_G(t)+K_s a_G(t).
\tag{5.5}
$$
Let $M_s=\max(1,a(s))$. Since $a_G(0)=b_G(0)=1$, induction gives $a_G(ms)\le M_s^m$ and $b_G(ms)\le(1+mK_s)M_s^{2m}$ for integers $m\ge0$. In the induction the extra term $K_s M_s^m$ is at most $K_s M_s^{2(m+1)}$. Now (5.1) and Proposition 4.2 imply
$$
 a(ms)\le\sqrt{C_0e^{-c_0ms}(1+mK_s)}\,M_s^m .
\tag{5.6}
$$
If $a(s)\ge1$ at every positive integer, then $\ell=\inf_{s\in\mathbb N,\ s\ge1}s^{-1}\log a(s)$ is finite and nonnegative by (5.3). For each such fixed $s$, divide the logarithm of (5.6) by $ms$ and send $m\to\infty$. This gives $\ell\le s^{-1}\log a(s)-c_0/2$, contradicting the definition of $\ell$ upon taking the infimum. Hence some integer $T_0\ge1$ has $a(T_0)<1$. This choice is nonconstructive and is made for the whole class. Since $a(T_0)\ge e^{-T_0}>0$, take $c_1=-\log a(T_0)/T_0$. Taking suprema in (5.5) gives submultiplicativity of $a$. Write $t=mT_0+r$, $0\le r<T_0$, and use the uniform bound (5.3) for $r\le T_0$ to take $C_1=e^{c_1T_0}\sup_{0\le r\le T_0}a(r)$. $\square$

## 6. A local likelihood ratio and reverse Poincaré inequality

We next compare two rows starting at $x$ and $x^i$. The key is to represent all these comparisons on the *same* probability space under $x$, with a bound on the norm of every linear combination.

**Proposition 6.1.** There exists $C_2=C_2(D,p)<\infty$ such that for every $t\ge1$, every $x$ and every real $f$,
$$
 \Gamma(P_t f)(x)\le C_2 a(t-1)V_t f(x).
\tag{6.1}
$$

Fix $t\ge1$. Use $(0,1]$ as the first interval, and denote by $\mathcal F_{(1,t]}$ the sigma-field of all clocks and marks on the independent second interval. Let $F$ be the map on that interval and $U$ the union of its essential input sets. For $t=1$ use the identity map. Put $Y=X_1$ and $Z=f(F(Y))$.

### 6.1. Removing one trajectory

In the first interval record at each vertex every ring time and the sign **written**, including writes equal to the old spin. Discard the uniform marks from this record. The observation $\mathcal O_i$ consists of all records outside $i$ and the single sign $Y_i$. In particular the other initial signs, which are common to the two starts, and $\mathcal O_i$ specify $Y$. Define
$$
 R_i^x=\frac{d\mathcal L_{x^i}(\mathcal O_i)}
 {d\mathcal L_x(\mathcal O_i)}(\mathcal O_i),\qquad S_i^x=R_i^x-1.
$$

**Lemma 6.2.** The two observation laws are mutually absolutely continuous. For any common test function $G$ of $\mathcal O_i$ and the second-interval randomness, integrable under both starts and with no explicit dependence on the initial sign at $i$,
$$
 \mathbb E_x[S_i^x G]=\mathbb E_{x^i}G-\mathbb E_x G .
\tag{6.2}
$$
In particular $G$ must be measurable with respect to $\sigma(\mathcal O_i)\vee\mathcal F_{(1,t]}$ with the same representative under the two starts. The score $S_i^x$ uses only initial signs in $B_2(i)$, records in $B_2(i)\setminus\{i\}$ and $Y_i$. Moreover,
$$
 \mathbb E_x|S_i^x|^4\le C_3,\qquad
 C_3=(1-e^{-1})^{-4}p^{-4}\exp\{D(p^{-4}-1)\}.
\tag{6.3}
$$

*Proof.* Fix the outside records $o$, completing their trajectories with the common outside initial signs. Relative to the law of all clocks and counting measure on signs for the given counts, the full record density is the product of the conditional probabilities of the successive writes. This follows by conditioning on the clocks and applying the chain rule in chronological order. Ties have probability zero. Let $\xi$ be the single-site process at $i$ from $b\in\{-1,1\}$ driven by the fixed neighboring paths and its own independent rate-one clock and marks. Write $k_v(z\mid\eta)$ for the update probability at $v$ of sign $z$ given configuration $\eta$. Define
$$
 B_b(o,z)=\mathbb E_b^{\,o}\!\left[
 \mathbf1_{\{\xi(1)=z\}}
 \prod_{\substack{v\sim i\\s\text{ a ring of }v}}
 k_v\big(o_v(s)\mid(o(s-),\xi(s-))\big)\right].
\tag{6.4}
$$
This auxiliary process integrates the factors at $i$ against its clock law. The neighboring factors remain inside the expectation. All other outside factors are independent of the missing trajectory and are common to the two densities. The auxiliary law need not be the conditional law given $o$. Integrating out the missing record therefore gives, with $J_i$ the total number of neighboring rings,
$$
 R_i^x=\frac{B_{-x_i}(o,Y_i)}{B_{x_i}(o,Y_i)},\qquad
 (1-e^{-1})p^{1+J_i}\le B_b(o,z)\le1 .
\tag{6.5}
$$
For the lower bound require at least one ring at $i$. Given its clock times the last write has probability at least $p$ of being $z$, and each neighboring factor is at least $p$ on every trajectory. All common factors are positive too. This proves mutual absolute continuity and the stated locality, since a neighbor's update reads only sites at distance at most two from $i$. Independence extends the density ratio unchanged to the product with the entire second interval. Integration gives (6.2), including integrability of $S_i^xG$ by the two assumed first moments.

Under the original, unconditioned law $J_i$ is Poisson of mean $\deg i$. Since $0\le R_i^x\le[(1-e^{-1})p^{1+J_i}]^{-1}$ and this upper bound exceeds one, it also bounds $|S_i^x|$. Taking fourth moments proves (6.3). $\square$

In particular if $\operatorname{dist}(i,j)>2$, then $S_j^x$ can be read from $\mathcal O_i$ and agrees **as a function of the common records** with $S_j^{x^i}$. The distribution of these records may change.

### 6.2. Restricting the score to possible paths

Call a simple path $i=v_0,\ldots,v_r$ feasible if $v_r\in U$ and there are strictly increasing first-interval ring times at the arrival vertices $v_1,\ldots,v_r$. Allow length zero when $i\in U$. Let $H_{ir}$ indicate that the shortest feasible length is $r$, and let $\mathcal N_i$ be the event that no feasible path exists. Deciding $H_{ir}$ requires only second-interval randomness and first-interval clocks in $B_r(i)\setminus\{i\}$. In particular it reads neither the deleted clock nor any first-interval write. The same measurability holds for $\mathcal N_i$ using all outside clocks. Define
$$
 T_{ir}=S_i^x H_{ir},\qquad T_i=\sum_{r\ge0}T_{ir}.
$$
Only lengths at most $n-1$ occur.

**Lemma 6.3.** For every $i$,
$$
 P_t f(x^i)-P_t f(x)=\mathbb E_x[(Z-\mathbb E_x Z)T_i].
\tag{6.6}
$$

*Proof.* Without the path restriction, (6.6) with $T_i=S_i^x$ follows immediately from (6.2) for $G=Z$ and $G=1$. The restriction serves to reduce the norm. Two facts justify it.

First, (6.2) with $G=H_{ir}$ gives $\mathbb E_x[S_i^x H_{ir}]=0$ because the event has the same probability from both starts. This allows centering after restriction.

Second, couple the two starts with all clocks and marks shared. The event $\mathcal N_i$ is the same for both copies. If a site differs at time one, tracing the last write backwards gives either an initial difference or a neighbor that differed just before that write. Times strictly decrease, so the trace ends at the initial difference $i$. In forward order this gives a walk with increasing arrival times. Delete each loop between repeated vertices, retaining the first arrival and the times after the second visit. The remaining times still increase and the endpoint is unchanged. Thus on $\mathcal N_i$ the two intermediate states agree on $U$. The second map then gives exactly the same output on each such sample path. Taking the two marginals of this coupling proves $\mathbb E_{x^i}[Z\mathbf1_{\mathcal N_i}]=\mathbb E_x[Z\mathbf1_{\mathcal N_i}]$. Apply (6.2) to the common observable $Z\mathbf1_{\mathcal N_i}$ to obtain $\mathbb E_x[S_i^x Z\mathbf1_{\mathcal N_i}]=0$. Subtract this term from the unrestricted representation and use the first fact. $\square$

The actual disagreement event in the coupling need not be measurable in the reduced record. Only the event defined by possible paths enters the likelihood identity.

### 6.3. Orthogonality and summation

**Lemma 6.4.** For each $r\ge0$,
$$
 \mathbb E_x[T_{ir}T_{jr}]=0\quad\text{if }\operatorname{dist}(i,j)>\max(2,r),
 \qquad
 \mathbb E_x T_{ir}^2\le \sqrt{C_3}\,a(t-1)\frac{D^r}{\sqrt{r!}} .
\tag{6.7}
$$

*Proof.* Under the distance hypothesis $H=H_{ir}H_{jr}$ uses neither clock at $i,j$ and no first-interval writes. By locality in Lemma 6.2 we may first test (6.2) at $i$ with $H S_j^x$. This gives
$$
 \mathbb E_x[T_{ir}T_{jr}]
 =\mathbb E_{x^i}[H S_j^{x^i}]-\mathbb E_x[H S_j^x].
$$
Each term on the right vanishes by applying (6.2) at $j$ with test $H$ from the indicated start. The law of $H$ is independent of the start. The fourth-moment bound ensures integrability. No assertion of independence between distant trajectories is involved.

For the second bound, condition on **all** first-interval randomness. For a simple path $\eta$ of length $r$ starting at $i$ let $E_\eta$ denote existence of the ordered rings, without an endpoint restriction. By independence of the second interval and (5.1), its endpoint belongs to $U$ with conditional probability at most $a(t-1)$. A union bound, then integration, yields
$$
 \mathbb E_x T_{ir}^2\le a(t-1)\sum_\eta
 \mathbb E_x[(S_i^x)^2\mathbf1_{E_\eta}].
$$
There are at most $D^r$ paths. The expected number of ordered ring tuples on each is $1/r!$ by the simplex calculation in (5.3), so $\Pr(E_\eta)\le1/r!$. This includes the empty tuple for $r=0$. Apply Cauchy–Schwarz to each summand and use (6.3). In particular the factor $a(t-1)$ is outside the square root. $\square$

*Proof of Proposition 6.1.* For fixed $r$ the Gram matrix in (6.7) has at most $(D+1)^{\max(2,r)}$ potentially nonzero entries per row, including the diagonal. Each entry is bounded in absolute value by the second bound in (6.7) by Cauchy–Schwarz. For real coefficients $z_i$, summing $2|z_i z_j|\le z_i^2+z_j^2$ over this symmetric support gives
$$
 \left\|\sum_i z_i T_{ir}\right\|_{L^2(\mathbb P_x)}^2
 \le\sqrt{C_3}\,a(t-1)
 \frac{(D+1)^{\max(2,r)}D^r}{\sqrt{r!}}\|z\|_2^2 .
$$
Take square roots and apply the $L^2$ triangle inequality over $r$. No orthogonality for different lengths is needed. Thus
$$
 \left\|\sum_i z_i T_i\right\|_{L^2(\mathbb P_x)}^2
 \le 2C_2 a(t-1)\|z\|_2^2,\qquad
 C_2=\frac{\sqrt{C_3}}2
 \left(\sum_{r\ge0}\frac{(D+1)^{\max(2,r)/2}D^{r/2}}{(r!)^{1/4}}\right)^2 .
\tag{6.8}
$$
The series converges by the ratio test. Multiply (6.6) by $z_i$, sum and apply Cauchy–Schwarz, using $\operatorname{Var}_x Z=V_t f(x)$. Taking the supremum over unit vectors yields $\sum_i[P_t f(x^i)-P_t f(x)]^2\le2C_2a(t-1)V_t f(x)$. Equation (2.2) and $c_i\le1-p\le1$ give (6.1). $\square$

## 7. Absorption and local Poincaré inequalities

**Proposition 7.1.** In the bounded-degree class of §5, both inequalities in (1.2) hold uniformly over $x,t,f$.

*Proof.* On short intervals use Lemma 3.2 with $l=1$. Dropping the favorable term $-2\mathcal G$ in (3.3) gives the unweighted estimate $\mathcal G(P_s f)\le e^{Ks}P_s\mathcal G(f)$ with $K=2D+D/p$. The comparison of the two gradients costs one factor $p^{-1}$, so
$$
 \Gamma(P_s f)\le B_s P_s\Gamma f,\qquad B_s=p^{-1}e^{Ks}.
\tag{7.1}
$$
No sign condition on the curvature coefficient is needed. For $s\ge1$, Propositions 5.2 and 6.1 give
$$
 \Gamma(P_s f)\le k(s)V_s f,\qquad
 k(s)=C_2 C_1e^{-c_1(s-1)} .
\tag{7.2}
$$
Choose $T_{\rm cut}\ge1$ with $2\int_{T_{\rm cut}}^\infty k(s)\,ds\le1/2$, for instance $T_{\rm cut}=1+c_1^{-1}\max\{0,\log(4C_1C_2/c_1)\}$. In (2.4) apply (7.1) up to $t\wedge T_{\rm cut}$. For the remainder use (7.2) at every intermediate state and $P_{t-s}V_s f\le V_t f$. This gives
$$
 V_t f\le2\left(\int_0^{t\wedge T_{\rm cut}}B_s\,ds\right)P_t\Gamma f
       +\tfrac12 V_t f .
$$
For $t\le T_{\rm cut}$ the tail is empty and the last term can be omitted. On each finite space $V_t f(x)$ is finite, so it is legitimate to subtract half of it pointwise. We obtain the first assertion with
$$
 C_P=4\int_0^{T_{\rm cut}}B_s\,ds
     =\frac{4(e^{K T_{\rm cut}}-1)}{pK}.
\tag{7.3}
$$
Substituting this inequality into (7.2) proves the second assertion for $t\ge1$. On $[0,1]$ use (7.1). One may take $c=c_1$ and $C'=e^{c_1}\max\{C_1C_2 C_P,B_1\}$. $\square$

In particular (6.3) grows exponentially in $D(p^{-4}-1)$ even before the series in (6.8) and the exponential in (7.3) are used. The proof has no prior assumption on non-equilibrium Poincaré constants. Combining Proposition 7.1 with §3.4 establishes (1.2) on the full sequence, enlarging $C_P,C'$ as needed.

## 8. Cutoff and the two clocks

### 8.1. Divergence of the center

As $\Gamma S\le2n$, (1.2) bounds $\operatorname{Var}_x S(X_t)$ by $2C_Pn$ from every start. The same bound holds in equilibrium by letting $t\to\infty$ on each graph. The mean from all plus is at least $ne^{-t}$ by (2.5). Testing $S\ge ne^{-t}/2$ under these two laws and applying Chebyshev twice gives
$$
 1-16C_P e^{2t}/n\le d_*(t)\le nq_G(t)\le nC_0e^{-c_0t}.
\tag{8.1}
$$
Here $C_0,c_0$ are from Proposition 4.2, which needs only $\chi\le\bar\chi$ and $\beta d\le B$ and so holds for all degrees. For the upper bound draw an initial configuration from $\pi$ independently of the clocks and marks. Couple this stationary process and the process from any given start between the extreme chains, and sum the extreme disagreement probabilities over vertices. In particular for each fixed $0<a<1$,
$$
 \tfrac12\log n-O_a(1)\le t_*(a)\le O_a(\log n).
\tag{8.2}
$$
This proof of divergence applies equally to large degrees. It needs no precise estimate of the magnetization decay rate.

### 8.2. A constant continuous-time window

We use the finite-state form of [PS, Theorem 1, (4)–(7)]. To keep the argument independent of that preprint, the special case needed here is proved in Appendix B (Proposition B.1 and Corollary B.5). For a continuous-time Markov semigroup with invariant law $\pi$, initial law $\mu_0$, $\mu_t=\mu_0P_t\ll\pi$ for $t>0$ and convergence to $\pi$ in total variation, let
$$
 \gamma(\mu)=\sup\{\gamma\ge0:\ \gamma\operatorname{Var}_\mu f\le\mu\Gamma f
                          \text{ for all real }f\},\qquad
 \gamma_\star=\inf_{t>0}\gamma(\mu_t).
$$
The generator and $\Gamma$ use (2.2)'s normalization. For $0<\varepsilon\le1/2$ the difference of the two mixing quantiles for this initial law is at most $3\log(1/\varepsilon)/(2\gamma_\star)$ when $\gamma_\star>0$. The function algebra required there can be all functions on a finite space. It contains constants, is invariant, lies in the generator domain and is dense in $L^2(\pi)$.

Here $\pi$ has full support and the finite chain is irreducible, so absolute continuity and convergence hold. For each deterministic $x$, put $\mu_0=\delta_x$. Then $\operatorname{Var}_{\mu_t} f=V_t f(x)$ and $\mu_t\Gamma f=P_t\Gamma f(x)$. Thus $\gamma_\star\ge C_P^{-1}$ for every row. As in [PS, Remark 3], choose a state realizing the later worst quantile. This gives
$$
 t_*(\varepsilon)-t_*(1-\varepsilon)
 \le\max_x\{t_x(\varepsilon)-t_x(1-\varepsilon)\}
 \le\tfrac32 C_P\log(1/\varepsilon).
\tag{8.3}
$$
There is no need to identify a worst start. For any fixed $a$, choose $\varepsilon$ so that $a$ and $1/4$ belong to $[\varepsilon,1-\varepsilon]$. Equations (8.2) and (8.3) prove continuous cutoff about $m_n$ with window one in the sense of §2.

### 8.3. Returning to uniform random scan

Chen and Saloff-Coste [CSC, Definition 2.1 and Theorem 3.5] consider a family of irreducible positive recurrent kernels $K_n$ and fixed $0<\delta<1$. For $b_n\to\infty$ and $0<w_n=o(b_n)$, worst total-variation cutoff of $\delta I+(1-\delta)K_n$ at $(b_n,w_n)$ is equivalent to cutoff of $\exp[s(K_n-I)]$ at $((1-\delta)b_n,w_n)$. We use the convention (center, window). The condition $\sqrt{b_n}=O(w_n)$ checked below is not a hypothesis of the theorem; it records that the window is not below the Poisson/binomial fluctuation scale of the number of updates, so no information is lost in the clock change.

Fix $0<\delta<p$ uniformly. The inequality $c_i(x)\le1-p$ gives $T(x,x)=1-n^{-1}\sum_i c_i(x)\ge p$, so $K_n=(T-\delta I)/(1-\delta)$ is stochastic. It retains all single-flip edges, is finite, irreducible and positive recurrent, and preserves $\pi$. Now
$$
 \exp[s(K_n-I)]=P_{s/[n(1-\delta)]}.
\tag{8.4}
$$
This semigroup has center $(1-\delta)n m_n$ and window $n$ by §8.2, since a fixed factor in a window is immaterial. Take $b_n=n m_n$ and $w_n=n$. Then $b_n\to\infty$, $w_n=o(b_n)$ and also $\sqrt{b_n}=O(w_n)$ by (8.2). The theorem gives $t_{\rm d}(a)=n m_n+O_a(n)$ for every fixed $a$. This finishes the proof of Theorem 1.1. $\square$

## 9. Related results and limits of the argument

### 9.1. Relation to earlier work

Levin, Luczak and Peres [LLP, Theorem 1] treat the high-temperature Curie–Weiss model. Lubetzky and Sly [LS1, Theorem 1] give a general criterion using local logarithmic Sobolev constants and the size of metric balls. Their information-percolation result [LS2, Theorem 1] gives a bounded window on fixed-dimensional tori throughout $\beta<\beta_c$. Their universality theorem [LS3, Theorem 1] gives a bounded window on arbitrary graphs of maximum degree $d$, even varying with $n$, when $\beta<\kappa_0/d$ for a sufficiently small absolute constant $\kappa_0$. Those results also address locations in settings where (1.1) leaves the center implicit. Our use of transitivity permits a mixing-time hypothesis with no prescribed small constant in $\beta d$ and no subexponential volume-growth assumption.

Salez [Sa, Problem 2.8] lists cutoff throughout the rapidly mixing regime for bounded-degree Ising Gibbs samplers as an open problem. Theorem 1.1 addresses the transitive, uniform ferromagnetic, zero-field setting of that question. The general question includes nontransitive systems. Two uses of transitivity here are particularly visible in (4.4) and (5.1).

Pedrotti and Salez [PS, Proposition 1 and Remark 1] explain the connection between local Poincaré constants and integrated gradient estimates, including the possibility of an exponential estimate with a prefactor. Our bounded-degree proof obtains the needed integrability through (6.1) and absorption. There is also a comparison with Fathi, Guillin, Labbé and Salez [FGLS, Theorem 2.4]. For a finite chain generated by $T-I$ with symmetric support, positive off-diagonal entries at least $1/b$, modified log-Sobolev constant at least $\widehat\alpha>0$ and $\widehat\Gamma(\widehat P_s f)\le M\widehat P_s\widehat\Gamma f$ for all real functions and times, their deterministic-start window bound is of order
$$
 \frac{1+\log M+\log(1+\log b)+\log(1+\widehat\alpha\,\widehat t_{\rm mix}(\varepsilon))}
 {\widehat\alpha}
$$
at fixed precision. Here $\widehat P_s=P_{s/n}$, $\widehat\Gamma=\Gamma/n$, the flips are bidirectional, and one may use $b=n/p$, $\widehat\alpha=\alpha/n$ by the entropy dissipation in §4, and $M=\max(1,C')$ by (1.2). Each row's mixing time is at most $O_\varepsilon(n\log n)$ in this clock. Thus that estimate gives an $O_\varepsilon(1+\log\log n)$ window in per-site time, also after maximizing as in (8.3). The decaying coefficient in our argument yields the bounded window directly via [PS].

Völlering [V, Theorem 3.1] uses a single-site perturbation coupling to control variance under an invariant spin law. Chazottes, Collet and Redig [CCR, Theorem 5.2] propagate a variance inequality for evolving laws with a sum of squared coordinate oscillations, taking a supremum in each coordinate. In (1.2) the squared differences are averaged against the very row whose variance is estimated, uniformly in time. Kamtue, Liu, Münch and Peyerimhoff [KLMP, Theorem 5.2] derive a reverse Poincaré inequality under a curvature-dimension assumption. In §6 the small coefficient comes from the expected number of essential inputs and a sparse Gram matrix of likelihood ratios. This distinction allows the short-time exponent in (7.1) to be positive.

### 9.2. A simultaneous refresh

Add to independent rate-one fair single-site heat baths a clock of rate $\rho=1/\log n$ which redraws the entire configuration from the uniform equilibrium $\pi$. A shared full refresh coalesces all starts, so single-site forgetting is at least as fast as before. Yet the full carré du champ acquires the term $\rho\,\pi[(f-f(x))^2]/2$, equal to $\rho(n+n^2)/2$ at $f=S,x=+$. From all plus at time $t$ the means conditional on absence or presence of a full refresh are $ne^{-t}$ and zero. The variance is therefore at least
$$
 e^{-\rho t}(1-e^{-\rho t})n^2 e^{-2t}.
$$
For fixed $t>0$ this exceeds every constant multiple of $n$ eventually. The single-flip energy alone cannot give the variance identity (2.4) for this generator.

Indeed the distance is exactly $e^{-\rho t}$ times the independent-spin distance, since after a refresh the law is stationary. For $t=a\log n$ and $0<a<1/2$ the latter distance tends to one by the magnetization test, since both variances are at most $n$. Thus the limiting distance is $e^{-a}$ on this whole interval. Two distinct levels in $(e^{-1/2},1)$ have distinct limiting quantiles on the $\log n$ scale by monotonicity. This example has no cutoff.

### 9.3. A switch controlling many rates

Consider the following continuous-time switch example, with time scaled so the ordinary sites have rates of order one. There are $n$ ordinary fair spins of refresh rate $1/2$, $m=\lfloor\sqrt n\rfloor$ controlled fair spins, and a two-state switch. The switch jumps from slow to fast at rate $u=1/(16\log m)$ and back at rate $v=n^{1/4}$. Each controlled spin refreshes at rate $1/32$ in the slow state and $n/(4m)$ in the fast state. Conditional on the switch path all spin clocks are independent. The product of fair spins and the switch law with fast mass $u/(u+v)$ is reversible by detailed balance.

A change of the switch alone affects $m$ rates. For fixed $t>0$ from the slow state the probability of any switch by $t$ is $o(1)$. From the fast state, with probability $1-o(1)$ there is no exit during the first $\eta=m(\log n)^2/n=o(1)$ units, since $v\eta=o(1)$. On that event the expected number of controlled sites still untouched at $\eta$ is $m e^{-(\log n)^2/4}=o(1)$. From initially positive controlled spins the two expected controlled magnetizations at $t$ thus differ by $m(e^{-t/32}+o(1))$. Any coupling has expected Hamming distance at least half that difference. A single changed coordinate has no uniform finite-time influence bound of the kind proved in §5.

For completeness the worst distance at $t=a\log n$, $1<a<8$, tends to $e^{-a/8}$. Ordinary spins are then within $o(1)$ of stationarity uniformly, since their density relative to fair spins is $\prod_i(1+e^{-t/2}x_i y_i)$ from $x$ at output $y$, with squared $L^2$ distance $(1+e^{-t})^n-1=o(1)$. The switch marginal is within $e^{-(u+v)t}$ of stationarity by the two-state equation. If the switch starts fast or first enters fast by $t-\eta$, with probability $1-o(1)$ all controlled spins refresh during the next $\eta$ units by the preceding estimate. One may couple them with stationary fair spins using identical writes, starting the comparison spins independently and using the same switch path. Conditional on that path the comparison spins stay uniform. Failure has probability at most $e^{-u(t-\eta)}+o(1)$, giving the upper bound. From slow and all plus, no entry by $t$ has probability $e^{-ut}$. Conditional on this event the controlled sum has mean $me^{-t/32}\gg\sqrt m$ and variance at most $m$. Testing at half that mean gives the matching lower bound since the equilibrium variance is $m$. As $ut\to a/8$, the claimed profile follows. Again distinct levels in the range of the profile exclude cutoff. This chain has single-coordinate jumps but lacks the bounded local dependence of the heat bath in §§5–6.

### 9.4. Low temperature

If $\chi\to\infty$, (1.2) with uniform $C_P$ is impossible by taking $t\to\infty$ and testing $S$, since $\mathcal E(S,S)\le n$. This obstruction occurs even for a fixed degree and a fixed finite coupling. Here is an elementary construction. For each $R$ take the finite set of reduced words of length at most $R$ in two free generators and their inverses. Left multiplication by each generator, wherever the result stays in the ball, is a partial bijection. Extend each to a permutation by pairing the unused domain and range arbitrarily. Its inverse agrees with the corresponding inverse multiplication within the ball. Form the finite group generated by these permutations and its undirected Cayley graph with the two generators and their inverses. For $R\ge2$ it is simple, connected, four-regular and transitive. Distinct reduced words of length at most $R$ give distinct group elements, as their actions on the empty word follow their successive suffixes and end at the words themselves. There are $4\cdot3^{r-1}$ such elements represented at length $r$, each at distance at most $r$ from the identity. By (2.6),
$$
 \chi\ge1+\sum_{r=1}^R 4\cdot3^{r-1}(\tanh\beta)^r .
$$
This diverges for any fixed $3\tanh\beta>1$. In particular positivity of the heat-bath probabilities and bounded degree alone cannot ensure uniform forgetting as in §4. Indeed, uniform forgetting $q_G(t)\le C_0e^{-c_0t}$ would give $\tfrac12e^{-\lambda t}\le d_*(t)\le nq_G(t)\le nC_0e^{-c_0t}$ for the gap $\lambda$ of $-L$, hence $\lambda\ge c_0$ on letting $t\to\infty$ on each graph, while the Rayleigh quotient of $S$ gives $\lambda\le1/\chi\to0$.

## Contributions and acknowledgements

The research was directed by the human author, who chose the problem, set the research process and its acceptance standards, and made the strategic decisions. The mathematics was produced by AI systems, as follows.

- **GPT-6.3 Astra (OpenAI)** produced the main proof chain: single-site forgetting from the log-Sobolev inequality by the entropy variational argument (Section 4), the second-moment recursion for essential variables on finite graphs (Section 5), the local likelihood ratio and the reverse Poincaré inequality (Section 6), the absorption argument (Section 7) and the assembly of the cutoff argument (Section 8). It also wrote the first full draft of this manuscript and Appendix B.
- **GPT-6.2 Astra (OpenAI)** produced the high-degree case (Section 3).
- **Claude (Anthropic; Opus 5.5)** decomposed the problem, formulated the intermediate targets that steered the attack (bounded dynamic magnetization variance for all initial states, the fixed-time influence contraction on local limits, and the gradient-commutation target), coordinated the work, carried out two of the three independent reviews of the core argument and the reviews of Sections 3 and 5, ran the numerical checks, and prepared the release.
- **Gemini 4 Neon (Google)** carried out the third independent review of the core argument (Sections 6–7) and two whole-manuscript segment reviews (Sections 1–3 and 8; Appendix A).
- **Fresh GPT-6.3 Astra sessions**, without the authoring context, carried out the five segment reviews of the whole manuscript, the reference check and hypothesis audit, and the citation-tracking search.

Appendix A summarizes the companion preprint [A] by the same team, which is not peer reviewed. We thank the authors of [PS] and [BD], whose results are the external inputs of the argument.

## References

- **[A]** S. Zhang (with Claude, GPT and Gemini). *Relaxation time and mixing time of Ising Glauber dynamics on vertex-transitive graphs*. Companion preprint on LPW §26.1, Question 4, version 1.2, not peer reviewed. [Version 1.2 DOI 10.5281/zenodo.25063356](https://doi.org/10.5281/zenodo.25063356) (concept DOI [10.5281/zenodo.25030288](https://doi.org/10.5281/zenodo.25030288)). All section and result numbers refer to the version 1.2 manuscript.
- **[BD]** R. Bauerschmidt and B. Dagallier. [Log-Sobolev inequality for near critical Ising models](https://arxiv.org/pdf/2202.02301). arXiv:2202.02301.
- **[CCR]** J.-R. Chazottes, P. Collet and F. Redig. [Evolution of concentration under lattice spin-flip dynamics](https://arxiv.org/pdf/2103.08264). arXiv:2103.08264.
- **[CSC]** G.-Y. Chen and L. Saloff-Coste. [Comparison of cutoffs between lazy walks and Markovian semigroups](https://arxiv.org/pdf/1304.4587). arXiv:1304.4587.
- **[DSS]** J. Ding, J. Song and R. Sun. [A new correlation inequality for Ising models with external fields](https://arxiv.org/pdf/2107.09243). arXiv:2107.09243.
- **[FGLS]** M. Fathi, A. Guillin, C. Labbé and J. Salez. [Cutoff beyond non-negative curvature](https://arxiv.org/pdf/2610.26019). arXiv:2610.26019.
- **[KLMP]** S. Kamtue, S. Liu, F. Münch and N. Peyerimhoff. [Bakry–Émery calculus for entropic curvature, new diameter estimates, and spectral gaps](https://arxiv.org/pdf/2312.09686). arXiv:2312.09686.
- **[LLP]** D. A. Levin, M. J. Luczak and Y. Peres. [Glauber dynamics for the mean-field Ising model. Cut-off, critical power law, and metastability](https://arxiv.org/pdf/0712.0790). arXiv:0712.0790.
- **[LS1]** E. Lubetzky and A. Sly. [Cutoff for general spin systems with arbitrary boundary conditions](https://arxiv.org/pdf/1202.4246). arXiv:1202.4246.
- **[LS2]** E. Lubetzky and A. Sly. [Information percolation and cutoff for the stochastic Ising model](https://arxiv.org/pdf/1401.6065). arXiv:1401.6065.
- **[LS3]** E. Lubetzky and A. Sly. [Universality of cutoff for the Ising model](https://arxiv.org/pdf/1407.1761). arXiv:1407.1761.
- **[PS]** F. Pedrotti and J. Salez. [The local product condition implies cutoff](https://arxiv.org/pdf/2607.05345). arXiv:2607.05345.
- **[Sa]** J. Salez. [Modern aspects of Markov chains. Entropy, curvature and the cutoff phenomenon](https://arxiv.org/pdf/2508.21055). arXiv:2508.21055.
- **[V]** F. Völlering. [A variance inequality for Glauber dynamics applicable to high and low temperature regimes](https://arxiv.org/pdf/1208.2578). arXiv:1208.2578.

## Appendix A. From fast mixing to bounded susceptibility

We give a condensed proof of the direction of [A, Theorem 1.1] used in §3.1. The argument and quantitative estimates below are from the version 1.2 manuscript. We retain the notation of §2, in particular $S$ for total magnetization, and use $M_j$ for random sets of pinned sites. Throughout the appendix the graph is connected and vertex-transitive, $n\ge2$. No bound on $d$ or $\beta$ is assumed. We first show what must be proved, then derive the lower bound using random pinning.

### A.1. Preliminary reductions ([A, §§3, 5–8, 15])

Let $\lambda$ be the gap of $-L$. The magnetization quotient used in §3.1 gives $\lambda\le1/\chi$. A centered gap eigenfunction with supremum norm one, started at a point where it equals one, has expectation $e^{-\lambda t}$. The difference of its means is at most twice total variation, so $t_*(1/4)\ge\chi\log2$. The Poisson argument of Proposition 3.1 shows that either mixing hypothesis implies $t_*(1/4)=O(\log n)$ and therefore $\chi=O(\log n)$. This argument uses only the clocks.

When $\beta\le1$, (2.6) and concavity of $\tanh$ on $[0,1]$ give $\beta d\le(\chi-1)/\tanh1$. For $\beta>1$ the same bound holds for $d$. Connectivity gives $\chi\ge n(\tanh\beta)^n\ge n(1-2ne^{-2\beta})$ by (2.6) and Bernoulli's inequality. Hence $\beta\ge\log n$ would force $\chi\ge n-2$. Thus $1+\beta d=O((\log n)^2)$ under either mixing hypothesis. It will suffice to prove that for each integer $k\ge1$,
$$
 2^{19}81^k k^6(1+2\beta d)^4\chi^7\le n
 \quad\Longrightarrow\quad
 d_*\big(k\log(2\chi)\big)\ge3/8 .
\tag{A.1}
$$

### A.2. Influences and the cavity estimate ([A, §§9–10])

We use [DSS, Theorem 1.1]. On any finite graph with nonnegative edge couplings, write $\langle\cdot\rangle_g$ for the Gibbs expectation with added field $\sum_i g_i x_i$, infinite fields prescribing signs. For $g\in[-\infty,\infty]^V$ and $h\in[0,\infty]^V$ with $\min(|g_i|,h_i)<\infty$ at each site, the theorem gives
$$
 \langle x_y\rangle_{g+h}-\langle x_y\rangle_{g-h}
 \le\langle x_y\rangle_h-\langle x_y\rangle_{-h}.
$$
Our couplings are all $\beta\ge0$. To compare two prescriptions at $i$, take $g_i=0$, preserve every other pin and field in $g$, and take $h_i=+\infty$, $h_j=0$ for $j\ne i$. These choices satisfy the finiteness condition. The right side is $2\Sigma_{iy}$ by zero-field symmetry. The left side is nonnegative by ordered heat-bath coupling. Indeed for ordered fields one can update with common marks, treating infinite-field sites as forced writes, and take a limiting coupling of the equilibrium laws on the finite space. Each marginal converges because on the compatible configurations a full sweep has strictly positive probabilities. Thus a changed pin alters a plus probability by at most $\Sigma_{iy}$. Conditioning on the two signs of a free $x_i$ gives, under any such pinned law $\nu$,
$$
 0\le\operatorname{Cov}_\nu(x_i,x_j)
 =\tfrac12\operatorname{Var}_\nu(x_i)
  \big(\nu[x_j\mid x_i=1]-\nu[x_j\mid x_i=-1]\big)
 \le\operatorname{Var}_\nu(x_i)\Sigma_{ij}.
\tag{A.2}
$$
The same majorant works on any induced subgraph with arbitrary finite fields. Pin its complement to plus and subtract the induced boundary field from the desired fields.

For a free set $W$, finite field vector $K$ and $x\in W$ (here $x$ is a site), let $\Theta_x$ be half the log odds of plus and $q_x=(1+\tanh\Theta_x)/2$. Write $\partial_i=\partial/\partial K_i$. By differentiation and (A.2), $0\le\partial_i\Theta_x\le\Sigma_{xi}$, since the derivative of the mean is the covariance and the variance is positive. We need
$$
 |\partial_i\partial_j q_x|\le2\sum_z\Sigma_{xz}\Sigma_{zi}\Sigma_{zj}.
\tag{A.3}
$$
To see this, list the neighbors $w_1,\ldots,w_r$ in $W$. Removing $x$ gives two partition functions on $W'=W\setminus\{x\}$ differing by the signs of shifts $\beta$ at those neighbors. Change them from minus to plus one at a time. At step $l$ use the field $K|_{W'}$ shifted by $+\beta$ at earlier neighbors and $-\beta$ at later ones, with no shift at $w_l$. The ratio at that step is $(1+\tau m_l)/(1-\tau m_l)$, by averaging $e^{\pm\beta x_{w_l}}$ with mean spin $m_l$ at this intermediate field. Therefore
$$
 \Theta_x=K_x+\sum_l F(\Theta_{w_l}^{W'}),\qquad
 F(a)=\operatorname{artanh}(\tau\tanh a),
$$
where the child fields include the indicated constant shifts. For $u=\tanh a$, $F'=\tau(1-u^2)/(1-\tau^2u^2)\ge0$ and $|F''|\le2F'$ since $|u|(1-\tau^2)\le1-\tau^2u^2$.

Iterate until the current site has no remaining free neighbor (possibly $r=0$ before the vertex set is a singleton); each level strictly shrinks the vertex set, so this gives a finite tree of depth less than $|W|$. At a node $v$ let $z_v$ be its site and $w_v$ the product of $F'$ along the path from the root, evaluated at the child of each edge, with root weight one. Differentiating the recursion once gives $\partial_z\Theta_x=\sum_{v:z_v=z}w_v$. Differentiating twice gives a sum over nonroot nodes of $w_{\rm parent} F''(\Theta_v)\partial_i\Theta_v\partial_j\Theta_v$, because the direct field terms are affine. Derivatives at missing sites are zero. The absolute sum is at most $2\sum_z\Sigma_{zi}\Sigma_{zj}\partial_z\Theta_x$ by the first derivative bound in every subtree. Finally the first and second derivatives of $(1+\tanh a)/2$ are bounded in absolute value by $1/2$ and $1$. The extra product $\Sigma_{xi}\Sigma_{xj}$ is the $z=x$ term in the sum of (A.3). This proves (A.3), also when $i=j$.

### A.3. The pinning chain ([A, §11])

Let $\theta=1/(2\chi)$ and $s=\log(2\chi)$. Retain each site independently with probability $\theta$ in a set $M$. Let $\Pi_M$ denote conditional expectation given the spins in $M$ (this set subscript denotes **retained** spins), and put $Q=\mathbb E_M\Pi_M$. Thus $Q$ resamples all other spins jointly. It is a mixture of orthogonal projections, so is stationary, self-adjoint and positive semidefinite with spectrum in $[0,1]$. The ordered coupling in A.2 implies that it preserves increasing functions.

For every increasing $f$,
$$
 P_{ks}f(+)\ge Q^kf(+).
\tag{A.4}
$$
Indeed an increasing density $g$ relative to $\pi$ remains increasing after a single update, because its new density is $\Pi_i g$ by reversibility and the update is monotone. The expectation of $f$ drops by the average conditional covariance of $g,f$ given the other spins. This is nonnegative since both are increasing functions of the one remaining sign. Later updates preserve stochastic order, so insertion of updates from the initial increasing density $\mathbf1_{\{+\}}/\pi(+)$ can only lower the final expectation. Fix the clocks in each interval of length $s$. Append arbitrarily many sweeps through the vertices that rang in that interval. On each fiber of the untouched set the sweep is positive and stationary for the conditional Gibbs law, so its powers converge to that law. The preceding rings in the interval leave the untouched spins unchanged. In the limit each interval thus gives exactly $\Pi_{M_j}$ with $M_j$ the untouched set. These sets are independent with site retention $e^{-s}=\theta$. Averaging proves (A.4).

Put $\ell(f)=\frac12\max_i\|D_i f\|_\infty$. Changing a retained site changes the expected output of $f$ by at most $2\chi\ell(f)$, because under the ordered coupling the expected number of differences is at most $\sum_j\Sigma_{ij}=\chi$ by A.2. An unretained input has no effect. Hence $\ell(Qf)\le\theta\chi\ell(f)=\ell(f)/2$.

We detail the variance estimate. Increasing functions have nonnegative covariance under the pinned laws. This follows by induction on the number of free spins, conditioning on one spin. The conditional covariance is nonnegative by induction and both conditional means are increasing in the conditioned spin by the ordered coupling. The base case of no free spin is immediate. Apply this to $\ell(f)S\pm f$ to bound the conditional variance of $f$ by $\ell(f)^2\operatorname{Var}(S)\le n\chi\ell(f)^2$ using (A.2). For a fixed start, changing one inclusion bit of $M$ alters $\Pi_M f$ by at most $2\chi\ell(f)$, since the unpinned expectation is a convex combination of the two pinned values. Revealing the independent inclusion bits successively, each martingale increment has conditional variance at most $\theta(1-\theta)(2\chi\ell(f))^2$, as averaging over the remaining bits preserves the difference bound. Summing these variances gives at most $2n\chi\ell(f)^2$. Total variance now gives $\operatorname{Var}_{Q(x,\cdot)} f\le3n\chi\ell(f)^2$. For the chain $Y_j$ of kernel $Q$ from a deterministic start, sum the increment variances of the martingale $(Q^{k-j}S)(Y_j)$, using $\ell(S)=1$. We obtain
$$
 \operatorname{Var}_x S(Y_k)\le3n\chi\sum_{r=0}^{k-1}4^{-r}\le4n\chi .
\tag{A.5}
$$

For linear response let $Z_M=\sum_{i\in M}x_i$. Since $Z_M$ is measurable on the pins, $\mathbb E_M\pi[(\Pi_M S)Z_M]=\theta n\chi$. Expanding the square gives $\mathbb E_M\pi Z_M^2=n(\theta(1-\theta)+\theta^2\chi)$. Cauchy–Schwarz in the joint law and then Jensen's inequality for the spectral measure of $S$ give
$$
 \pi(SQS)=\mathbb E_M\pi[(\Pi_M S)^2]\ge
 n\chi\frac{\theta\chi}{1-\theta+\theta\chi}\ge n\chi/3,\qquad
 \pi(SQ^kS)\ge n\chi\,3^{-k}.
\tag{A.6}
$$
In the last step normalize the squared eigenfunction coefficients by $\pi S^2=n\chi$ and use convexity of $z^k$ on $[0,1]$.

### A.4. Controlling the second derivative ([A, §§12–13])

Write $\pi_h\propto e^{hS}\pi$ for a uniform field tilt. For each output site $y$ put $\Phi_y(h)=\pi_h(Q^k x_y)$. The estimate that keeps linear response useful for $k$ of order $\log n$ is
$$
 \sup_h|\Phi_y''(h)|\le L_k,\qquad
 L_k=32k^2(k+1)(1+2\beta d)^2\chi^5 .
\tag{A.7}
$$

**Sampling the retained spins.** Fix the independent sets $M_1,\ldots,M_k$ and a site order independent of them. Replace $h$ by $h+h_1+h_2$. In layer one draw the spins of $M_1$ in that order from the tilted marginal. In layer $t\ge2$ draw those of $M_t$ from $\pi$ conditional on the values in $M_{t-1}$. Copy any spin already pinned by $M_{t-1}$. Finally draw $y$ conditional on $M_k$, copying it if pinned. At each stage these are exactly the conditional marginals of the next retained spins in the $Q$-chain, since the preceding resampling uses only the preceding pins. The chain rule thus gives expected output $\Phi_y(h+h_1+h_2)$ after averaging the sets.

Represent each draw by a bit $b_v$ with spin $2b_v-1$, indexed by $v=(t,x)$ for $x\in M_t$, and the output by $o=(k+1,y)$. Its plus probability $q_v$ depends on earlier bits. For an ordinary draw use all preceding-layer pins and earlier sites of the same layer outside those pins, giving priority to the preceding layer on overlaps. A copy uses only its preceding-layer bit. The first layer also takes the two scalars $h_1,h_2$ as inputs. This prescription defines the kernels even at inconsistent input values, and never uses two actual bit inputs for the same pinned site.

For bounds independent of the sets, allow as potential inputs all previous-layer labels and earlier same-layer labels, with only layer $k$ allowed at $o$ and only earlier labels and the two scalars in layer one. Let $\Delta_a$ be the difference between bit values one and zero, or differentiation in a scalar. Write $\alpha_{va}=\sup|\Delta_a q_v|$ and $B_{v,ab}=\sup|\Delta_a\Delta_b q_v|$ for distinct inputs, taking zero for missing inputs. Suprema cover all assignments and scalar values. For a site $x$ at $v$, define
$$
 \bar a(v,(t',u))=\Sigma_{xu},\qquad \bar a(v,h_i)=\chi/2,\qquad
 d_{(t',u)}(w)=2\beta\mathbf1_{\{w\sim u\}},\quad d_{h_i}(w)=1 .
$$
By A.2, $\alpha_{va}\le\bar a(v,a)$, including copies because $\Sigma_{xx}=1$. The scalar derivative is half a covariance row sum. Put $\bar d_a(z)=\sum_w\Sigma_{zw}d_a(w)$. On the free graph changing a bit shifts the field by $d_a$ restricted to the free sites. Integrating (A.3) over each bit's unit interpolation interval, or differentiating directly for scalar inputs, gives
$$
 B_{v,ab}\le\bar B_v(a,b):=2\sum_z\Sigma_{xz}\bar d_a(z)\bar d_b(z),
 \qquad \sum_{a,b}\bar B_v(a,b)\le8(1+2\beta d)^2\chi^3 .
\tag{A.8}
$$
Indeed at most two layers of bit labels and two scalars give $\sum_a d_a(w)\le4\beta d+2$. Sum first over inputs and then over $z$. Copy kernels have zero mixed differences.

**Elimination and distinct labels.** Integrate out bits in reverse sampling order starting with $f=2b_o-1$. Eliminating $v$ replaces $f$ by $\tilde f=f^0+q_v(f^1-f^0)$, where the superscript fixes $b_v$. For remaining distinct labels $i,j$ let $D_i,D_{ij}$ here denote supremum norms of first and mixed differences or derivatives. Then
$$
\begin{aligned}
 D_i(\tilde f)&\le D_i(f)+\alpha_{vi}D_v(f),\\
 D_{ij}(\tilde f)&\le D_{ij}(f)+\alpha_{vi}D_{vj}(f)
             +\alpha_{vj}D_{vi}(f)+B_{v,ij}D_v(f).
\end{aligned}
\tag{A.9}
$$
For a bit use $\Delta_i(ab)=a|_{i=1}\Delta_i b+(\Delta_i a)b|_{i=0}$ and for a scalar the product rule. Applying the rule twice, the terms with no difference on $q_v$ combine into a convex combination of differences of $f^0,f^1$. Each single difference on $q_v$ multiplies a remaining difference of $f^1-f^0$, and the mixed difference multiplies that difference of the two values itself. This gives (A.9).

For clarity, expand the nonnegative bounds in (A.9) as follows. Initially the only nonzero bound is $D_o=2$. A first difference propagates along a descending path of inputs from $o$, each edge weighted by $\alpha$. A mixed difference is created by splitting such a path at its last bit $v$ into two ordered distinct inputs $i,j$ with weight $B_{v,ij}$. Thereafter either branch can extend along an input edge with weight $\alpha$ when its endpoint is eliminated. The terms of coefficient one simply retain a path or pair. Thus the final bound for $D_{h_1h_2}$ is twice the sum of products of weights on these paths with a single split and ordered endpoints $h_1,h_2$.

Here every label in the resulting path and its two branches occurs only once. To verify the assertion inductively, all labels except active endpoints have already been eliminated. An appended label is still active and differs from the other endpoint by the distinct-index rule in (A.9). At a split both new labels are distinct and still active. Nor are terms counted twice. At any elimination the removed label is either absent, the split, or the penultimate label on one specified branch, determining the preceding term uniquely. For a single path the same argument uses its penultimate label. This also proves the expansion by induction. After all bits have been eliminated, the mixed derivative in $h_1,h_2$ at zero is the ordinary second derivative with respect to $h$ for the fixed sets.

**Averaging.** A prescribed pattern with $m$ distinct bit labels other than $o$ requires their independent inclusions, of probability $\theta^m$. Bound its weights by the deterministic majorants in (A.8) and $\bar a$ before averaging. Thus one may charge a factor $\theta$ per bit other than $o$. Only now drop the charges on the two initial branch inputs if they are bits, and enlarge the sum to allow intersections, retaining a charge on every other arrival at a bit. This is an upper bound by nonnegativity.

From a bit in layer $t$, the sum over all descending bit paths including the empty path, with edge weights $\theta\bar a$, is at most $2t$. Indeed each step either stays within a layer or goes down one layer. Each specified type has total outgoing weight at most $\theta\chi=1/2$. For length $l$ with $j$ downward steps there are at most $\binom lj$ words of types, and $j\le t-1$. The identity $\sum_{l\ge j}\binom lj2^{-l}=2$ follows by differentiating the geometric series. Summing over $j$ proves the bound. Thus paths from $o$ to the split cost at most $2(k+1)$ in total. Each branch from its first input to its prescribed scalar costs at most $2k\cdot\chi/2=k\chi$, including the case of a scalar input since $k\chi\ge1$. By (A.8) the resulting bound is
$$
 2\cdot 2(k+1)\cdot 8(1+2\beta d)^2\chi^3\cdot(k\chi)^2=L_k .
$$
Averaging and differentiation commute since the family of sets is finite. This proves (A.7).

### A.5. Magnetization and the contradiction ([A, §§14–15])

Set $\Phi(h)=\sum_y\Phi_y(h)$. Stationarity gives $\Phi(0)=0$, and differentiating the initial tilt gives $\Phi'(0)=\pi(SQ^k S)\ge n s_k$ for $s_k=\chi3^{-k}$ by (A.6). Also $|\Phi''|\le n L_k$ by (A.7). Since $Q^kS$ is increasing, its value at plus dominates its mean under any tilt. Taylor's inequality at $h=s_k/L_k$ therefore yields
$$
 a_k:=(Q^kS)(+)\ge\frac{n s_k^2}{2 L_k}
 =\frac{n}{64\cdot9^k k^2(k+1)(1+2\beta d)^2\chi^3}.
\tag{A.10}
$$
Test the increasing event $S\ge a_k/2$. By (A.4) its probability at time $ks$ from all plus is at least that in the pinning chain. By (A.5), the equilibrium variance $n\chi$ and two applications of Chebyshev,
$$
 d_*(ks)\ge1-\frac{20n\chi}{a_k^2}
 \ge1-\frac{327680\cdot81^k k^6(1+2\beta d)^4\chi^7}{n},
$$
where $(k+1)^2\le4k^2$. This proves (A.1) since $327680/2^{19}=5/8$.

Under the preliminary bounds of A.1, choose any fixed $0<\eta<1$ and $k=\lfloor(1-\eta)\log n/\log81\rfloor$. The left side of the hypothesis of (A.1) is at most $n^{1-\eta}$ times a fixed power of $\log n$ times a constant, hence at most $n$ eventually. We get $t_*(1/4)\ge k\log(2\chi)$. For the discrete bound of [A, §15] put $r=\lfloor nks/2\rfloor$. A Poisson variable of mean $2r$ is below $r$ with probability at most $(2/e)^r$ by applying Markov's inequality to $2^{-\mathrm{Pois}(2r)}$. Thus
$$
 d_{\rm d}(r)\ge d_*(2r/n)-(2/e)^r\ge3/8-(2/e)^r>1/4
$$
eventually. In particular $t_{\rm d}(1/4)\ge n k\log(2\chi)/2$. Along any subsequence with $\chi\to\infty$ the continuous lower bound divided by $\log n$ and the discrete one divided by $n\log n$ both diverge. This contradicts either fast-mixing assumption and proves the required direction of Input A. $\square$

## Appendix B. A finite-state local window theorem

This appendix proves the special case of [PS, Theorem 1] used in §8.2, so that the argument does not depend on that preprint. The proof is self-contained and does not use reversibility.

Let $\Omega$ be finite and $L f(y)=\sum_{z}q(y,z)(f(z)-f(y))$ the generator of an irreducible continuous-time chain with stationary law $\pi$ of full support. Put $P_t=e^{tL}$ and $\Gamma f=\frac12L(f^2)-fLf=\frac12\sum_z q(\cdot,z)(f(z)-f(\cdot))^2$. For a probability measure $\mu$ let $\gamma(\mu)=\sup\{\gamma\ge0:\gamma\operatorname{Var}_\mu f\le\mu(\Gamma f)\text{ for all real }f\}$. Fix $x\in\Omega$ and write $\mu_t=\delta_xP_t$, $d_x(t)=\|\mu_t-\pi\|_{\rm TV}$, $t_x(a)=\inf\{t\ge0:d_x(t)\le a\}$ and $\gamma_\star=\inf_{t>0}\gamma(\mu_t)$.

**Proposition B.1.** If $\gamma_\star>0$, then for every $0<\varepsilon\le1/2$,
$$
 t_x(\varepsilon)-t_x(1-\varepsilon)\le\frac{3}{2\gamma_\star}\log\frac1\varepsilon .
$$

**Lemma B.2.** $\|\mu-\nu\|_{\rm TV}=\frac12\sum_y|\mu(y)-\nu(y)|=1-\sum_y\min\{\mu(y),\nu(y)\}$. The function $d_x$ is continuous, nonincreasing and tends to zero, so $t_x(a)<\infty$ and $d_x(t_x(a))\le a$ for $a\in(0,1)$.

*Proof.* The positive and negative parts of $\mu-\nu$ have equal mass, which gives the first two expressions, and $\min\{u,v\}=\frac12(u+v-|u-v|)$ gives the third. For a Markov kernel $K$, $\|\mu K-\nu K\|_{\rm TV}\le\|\mu-\nu\|_{\rm TV}$ by the triangle inequality, so $d_x(t+u)=\|\mu_tP_u-\pi P_u\|_{\rm TV}\le d_x(t)$. Continuity follows from continuity of $t\mapsto e^{tL}$, and $d_x(t)\to0$ is the convergence theorem for finite irreducible chains. Hence $\{t:d_x(t)\le a\}$ is a nonempty closed half-line. $\square$

**Lemma B.3.** If $\gamma(\mu_r)\ge g>0$ for all $r>0$, then for $0\le s\le t$ and real $f$,
$$
 \operatorname{Var}_{\mu_s}(P_{t-s}f)\le e^{-2g(t-s)}\operatorname{Var}_{\mu_t}f,
 \qquad
 \operatorname{Var}_\pi(P_{t-s}f)\le e^{-2g(t-s)}\operatorname{Var}_\pi f .
\tag{B.1}
$$

*Proof.* The set of admissible constants in the definition of $\gamma(\mu)$ is closed, so $\mu(\Gamma h)\ge g\operatorname{Var}_\mu h$ for all $h$ when $\gamma(\mu)\ge g$. Fix $t,f$ and put $h_r=P_{t-r}f$, $V(r)=\operatorname{Var}_{\mu_r}h_r$ for $0\le r\le t$. Since $\frac{d}{dr}\mu_r=\mu_rL$, $\frac{d}{dr}h_r=-Lh_r$ and $\mu_rh_r=\mu_tf$ is constant,
$$
 V'(r)=\mu_rL(h_r^2)-2\mu_r(h_rLh_r)=2\mu_r(\Gamma h_r)\ge2gV(r)\qquad(0<r<t).
$$
Thus $e^{-2gr}V(r)$ is nondecreasing on $(0,t]$, and by continuity on $[0,t]$; this is the first inequality. Applying it on $[r,r+u]$ and letting $r\to\infty$, using $\mu_r\to\pi$, gives the second. $\square$

**Lemma B.4.** If $d=\|\mu-\nu\|_{\rm TV}<1$, then for every real $h$,
$$
 |\mu h-\nu h|\le\sqrt{\frac{d}{1-d}}\Big(\sqrt{\operatorname{Var}_\mu h}+\sqrt{\operatorname{Var}_\nu h}\Big).
\tag{B.2}
$$

*Proof.* The case $d=0$ is trivial. Otherwise let $\alpha=1-d$ and $\rho=\min\{\mu,\nu\}/\alpha$, a probability measure by Lemma B.2. Then $\mu=\alpha\rho+d\mu'$ and $\nu=\alpha\rho+d\nu'$ for probability measures $\mu',\nu'$. Expanding, $\operatorname{Var}_\mu h=\alpha\operatorname{Var}_\rho h+d\operatorname{Var}_{\mu'}h+\alpha d(\rho h-\mu'h)^2\ge\alpha d(\rho h-\mu'h)^2$. Since $\mu h-\rho h=d(\mu'h-\rho h)$, we get $|\mu h-\rho h|\le\sqrt{d/\alpha}\,\sqrt{\operatorname{Var}_\mu h}$, and likewise for $\nu$. Add the two bounds. $\square$

*Proof of Proposition B.1.* If $|\Omega|=1$, then $d_x\equiv0$, all mixing times vanish and there is nothing to prove (with $1/\infty=0$). Otherwise $\gamma_\star<\infty$: for nonconstant $f$, $\operatorname{Var}_{\mu_r}f>0$ for large $r$, so $\gamma_\star\le\mu_r(\Gamma f)/\operatorname{Var}_{\mu_r}f$. Take $g=\gamma_\star$ in Lemma B.3. We first show that for $0\le s\le t$,
$$
 d_x(t)\le e^{-\gamma_\star(t-s)}\sqrt{\frac{d_x(s)}{1-d_x(s)}} .
\tag{B.3}
$$
Note $d_x(s)\le d_x(0)=1-\pi(x)<1$. For $A\subseteq\Omega$ put $h=P_{t-s}\mathbf 1_A$, so $\mu_sh=\mu_t(A)$ and $\pi h=\pi(A)$. Lemma B.4 for $\mu_s,\pi$ followed by (B.1) gives
$$
 |\mu_t(A)-\pi(A)|\le e^{-\gamma_\star(t-s)}\sqrt{\frac{d_x(s)}{1-d_x(s)}}\Big(\sqrt{\operatorname{Var}_{\mu_t}\mathbf 1_A}+\sqrt{\operatorname{Var}_\pi\mathbf 1_A}\Big),
$$
and each variance of an indicator is at most $1/4$. Maximizing over $A$ gives (B.3).

For $\varepsilon=1/2$ the claim is trivial. For $0<\varepsilon<1/2$ let $s=t_x(1-\varepsilon)$ and $u=\frac{3}{2\gamma_\star}\log\frac1\varepsilon$. By Lemma B.2, $d_x(s)\le1-\varepsilon$, including when $s=0$. By (B.3),
$$
 d_x(s+u)\le\varepsilon^{3/2}\sqrt{\frac{1-\varepsilon}{\varepsilon}}=\varepsilon\sqrt{1-\varepsilon}\le\varepsilon ,
$$
so $t_x(\varepsilon)\le s+u$. $\square$

**Corollary B.5.** If $0<C<\infty$ and $\gamma(\delta_xP_t)\ge1/C$ for all $x$ and $t>0$, then with $t_*(a)=\max_xt_x(a)$,
$$
 t_*(\varepsilon)-t_*(1-\varepsilon)\le\frac{3C}{2}\log\frac1\varepsilon\qquad(0<\varepsilon\le1/2).
$$

*Proof.* For each $x$, Proposition B.1 gives $t_x(\varepsilon)\le t_x(1-\varepsilon)+\frac{3C}2\log\frac1\varepsilon\le t_*(1-\varepsilon)+\frac{3C}2\log\frac1\varepsilon$. Maximize over $x$. $\square$

In §8.2, (1.2) gives $\gamma(\delta_xP_t)\ge C_P^{-1}$ for all $x,t$, and Corollary B.5 with $C=C_P$ is (8.3).
