## 1. Verdict

**Fixable gaps** (modulo the omitted §§4–7 and Appendix A / Input A, which are treated as given). There is one false inequality as stated (a reversed Rayleigh-quotient inequality in Proposition 3.1 that breaks the deduction of $\chi \le \bar\chi$ as written, but is repaired immediately by reversing the sign) and two minor expository/dependency points.

---

## 2. Numbered Findings

### Claims false as stated

1. **Reversed Rayleigh-quotient inequality**
   - **Location:** §3.1, Proof of Proposition 3.1, paragraph 3: *"Its Rayleigh quotient gives $\lambda \ge 1/\chi$. This proves the asserted susceptibility bound in all cases."*
   - **What is wrong:** False as stated. The spectral gap $\lambda$ is the *minimum* of $\mathcal{E}_{\rm comp}(f,f)/\operatorname{Var}_{\pi_{\rm comp}}(f)$ over nonconstant $f$. Testing at the component magnetization $S$ (variance $m\chi$, energy $\sum_i \pi_{\rm comp}(1-\tanh^2 h_i) \le m$) gives
     $$\lambda \le \frac{\mathcal{E}_{\rm comp}(S,S)}{\operatorname{Var}_{\pi_{\rm comp}}(S)} \le \frac{m}{m\chi} = \frac{1}{\chi},$$
     not $\lambda \ge 1/\chi$. Counterexample: on $K_2$ with any $\beta>0$, $\lambda = 1-\tanh\beta < (1+\tanh\beta)^{-1} = 1/\chi$. Moreover, the stated direction $\lambda \ge 1/\chi$ does not imply an upper bound on $\chi$ from the lower bound on $\lambda$ just derived from (3.1).
   - **Severity:** Minor (logic-breaking sign flip as written, trivial one-line fix).
   - **Fix:** Replace `$\lambda \ge 1/\chi$` with `$\lambda \le 1/\chi$` (equivalently, `$\chi \le 1/\lambda$`). Together with the uniform positive lower bound on $\lambda$, this yields $\chi \le \bar\chi$.

### Minor expository / dependency remarks (not false claims)

2. **Unspecified degree scope of $q_G(t) \le C_0 e^{-c_0 t}$**
   - **Location:** §8.1, eq. (8.1): *"$d_*(t) \le n q_G(t) \le n C_0 e^{-c_0 t}$."*
   - **What is wrong:** $C_0, c_0 > 0$ are not introduced in §§1–3 and must come from the omitted §4 uniformly over *all* degrees (including $d > D$, where §3.4 bypasses §§5–7).
   - **Severity:** Minor.
   - **Fix:** Confirm that §4 proves $q_G(t) \le C_0 e^{-c_0 t}$ for all degrees (or note for $d > D$ that Proposition 3.3 gives $1 - \beta d \ge (2\bar\chi)^{-1}$, whence Dobrushin contraction immediately gives $\frac{d}{dt}q_G(t) \le -(1-\beta d)q_G(t)$ and $q_G(t) \le e^{-t/(2\bar\chi)}$).

3. **Hypotheses stated vs. checked for [CSC, Theorem 3.5]**
   - **Location:** §8.3, paragraphs 1–2: *"For $b_n \to \infty$ and $0 < w_n = o(b_n)$..."* vs. *"...and also $\sqrt{b_n} = O(w_n)$ by (8.2)."*
   - **What is wrong:** Paragraph 2 checks $\sqrt{b_n} = O(w_n)$, which is not mentioned in the theorem summary in paragraph 1. (Mathematically the equivalence in paragraph 1 is still true as stated, since neither $\delta I + (1-\delta)K_n$ nor $\exp[s(K_n-I)]$ can have a TV cutoff with $w_n = o(\sqrt{b_n})$ along any subsequence: $\operatorname{TV}(\operatorname{Pois}(s_1),\operatorname{Pois}(s_2)) \le |s_2-s_1|/\sqrt{2\min(s_1,s_2)}$ and $\operatorname{TV}(\operatorname{Bin}(k_1,1-\delta),\operatorname{Bin}(k_2,1-\delta)) = O_\delta(|k_2-k_1|/\sqrt{\min(k_1,k_2)})$.)
   - **Severity:** Minor.
   - **Fix:** Align the two paragraphs by either including $\sqrt{b_n} = O(w_n)$ in the summary of [CSC, Theorem 3.5] or noting why it is mentioned in paragraph 2.

---

## 3. What Was Checked and Found Correct

- **§1 (Theorem 1.1 & logical structure):**
  - Reduction of Theorem 1.1 to the two uniform bounds $\chi \le \bar\chi$ and $\beta d \le B$, and the implication $\sup_j \chi_j < \infty \Rightarrow \sup_j \beta_j d_j < \infty$ for connected graphs with $n \to \infty$ (via §3.1, paragraph 4).
  - Equivalence of the two cutoff/window formulations in §2 (for $w_n = 1$ in continuous time and $w_n = n$ in discrete time) and derivation of (1.1) from (8.2), (8.3), and §8.3.
- **§2 (Setup, identities, and correlation inequalities):**
  - Formulae (2.1)–(2.3): conditional Gibbs probability $p_i = (1+\tanh h_i)/2$, generator $Lf = \sum_i(p_i-s_i)D_i f = \sum_i c_i(x)[f(x^i)-f(x)]$, carré du champ $\Gamma f = \frac12\sum_i c_i(x)(D_i f)^2$, Dirichlet form $\mathcal{E}(f,g) = -\pi(fLg)$, positive semidefiniteness of $T = n^{-1}\sum_i \Pi_i$, and uniform bounds $p = (1+e^{2B})^{-1} \le c_i, p_i \le 1-p$, $T(x,x) \ge p$.
  - Variance identities (2.4): $\frac{d}{ds} P_{t-s}[(P_s f)^2] = -2 P_{t-s}\Gamma(P_s f)$, giving both formulas.
  - Monotone coupling and (2.5): $q_G(t) = \mathbb{E}_+ X_t(o) \ge e^{-t}$, $\mathbb{E}_+ S(X_t) = n q_G(t)$.
  - Self-contained replica proof of GKS I & II ($x_i x_j + y_i y_j = 2(u_i u_j + v_i v_j)$, conditional independence of $u$ on $U$ and $v$ on $U^c$ with doubled couplings, odd-$v$ expansion of $x_A - y_A$), monotonicity in $\beta_e$, and (2.6) ($\Sigma_{ij} \ge \tau^{\operatorname{dist}(i,j)}$, $\chi \ge 1 + d\tau$).
- **§3.1 (Proposition 3.1, apart from Finding 1):**
  - Poissonization $P_t = \sum_r \Pr(N_{nt}=r) T^r$ with Chebyshev at $t = C\log n$ giving $d_*(t) \le 1/4 + o(1)$, Dobrushin contraction giving $d_*(2t) \le 2 d_*(t)^2$, hence $t_*(1/4) = O(\log n)$.
  - Decomposition into $k$ isomorphic vertex-transitive components of size $m = n/k$, product structure in continuous time, $\chi = \chi_{\rm comp}$, and projection onto one component for $m \ge \sqrt{n}$ invoking Input A.
  - For $m < \sqrt{n}$ ($k > \sqrt{n}$, including $m = 1$): gap eigenfunction test yielding (3.1) ($d_*(t) \ge 1 - 8 e^{2\lambda t}/k$) with exact constant $8$, forcing $2\lambda C'\log n \ge \log(3k/32)$ and a uniform positive lower bound on $\lambda$.
  - Component magnetization variance $m\chi$ and energy $\sum_i \pi_{\rm comp}(1-\tanh^2 h_i) \le m$ (the Rayleigh-quotient direction is Finding 1).
  - Boundedness of $\beta$ on graphs with edges: $m \to \infty$ case via bounded-size balls and geodesics of arbitrary length $R$ contradicting $\chi \le \bar\chi$; bounded-$m$ ($m \ge 2$, $k \asymp n$) case via $\mathbf{1}_{\{+\}}$, whose variance is $\pi_{\rm comp}(+)(1-\pi_{\rm comp}(+))$ and exact energy is $\pi_{\rm comp}(+) m/(1+e^{2\beta d})$, giving $\lambda \le 2m/(1+e^{2\beta d}) \to 0$, contradicting (3.1). Deduction of $\beta d \le B$ from continuity of $\beta/\tanh\beta$ on $[0,\bar\beta]$ and (2.6).
- **§3.2 (Lemma 3.2 and (3.4)):**
  - $l = \min(1,\beta)$ from $0 \le \tanh' \le 1$.
  - Commutators $D_i L_j g = L_j u_i + a_{ij} u_j(x^i)$ ($i \ne j$), $D_i L_i g = -u_i$, $L_i u_i = 0$, $u_j(x^i) = u_j(x) - x_i v_{ij}$, and exact evolution identity (3.3) (independently checked on nonlinear $g(x_1,x_2)=x_1 x_2$ on $K_2$).
  - Completing the square in $v_{ij}$ yielding $\kappa = 1 - dl - dl^2/(2p)$ and (3.2) without transitivity.
  - Comparison $p\mathcal{G}/2 \le \Gamma \le (1-p)\mathcal{G}/2$ and integration in (2.4) yielding both inequalities in (3.4) with exact constants.
- **§3.3–§3.4 (Proposition 3.3 & combining degrees):**
  - Identity $LS = -(1-\beta d)S - R$ and (3.6) ($(1-\beta d)\chi + n^{-1}\pi(SR) = \pi(\operatorname{sech}^2 h_o)$).
  - Bounds $\pi h_i^2 \le \beta^2 d\chi = O(d^{-1})$, $\pi(\operatorname{sech}^2 h_o) = 1 + O(d^{-1})$, $|h_i(x^v)^2 - h_i(x)^2| \le 4\beta(|h_i|+\beta)$, and (given equilibrium Poincaré Lemma 4.1) $\operatorname{Var}_\pi(h_i^2) = O(d^{-2})$, $\pi h_i^4 = O(d^{-2})$, $\pi b_i^2 = O(d^{-2})$.
  - Derivative $(h - \tanh h)' = \tanh^2 h \le \min\{1, h^2\}$, giving $|R(x^v)-R(x)| \le 2\beta\sum_{i\sim v} b_i$, $\pi[(R(x^v)-R(x))^2] = O(d^{-2})$, $\operatorname{Var}_\pi R = O(n/d^2)$, and $|\pi(SR)|/n = O(d^{-1})$ via Cauchy–Schwarz.
  - Division by $\chi \ge 1$ giving (3.5), $d\beta^2/(2p) \le B^2/(2pd) = O(d^{-1})$, $\kappa \ge 1/(2\bar\chi)$ for $d > D(B,\bar\chi)$, and uniformity across oscillating degrees in §3.4 (with $\beta \le B$ for $d \le D$ under the edgeless convention).
- **§8.1–§8.3 (Center divergence, continuous window, and discrete clock change):**
  - $\Gamma S \le 2n$, $\operatorname{Var}_x S(X_t) \le 2C_P n$, $\operatorname{Var}_\pi S \le 2C_P n$, and two-sided Chebyshev at $S \ge n e^{-t}/2$ giving the lower bound $1 - 16 C_P e^{2t}/n$ in (8.1) with exact constant $16$; monotone coupling giving $d_*(t) \le n q_G(t)$; hence (8.2).
  - Finite-state form of [PS, Theorem 1] with (2.2)'s normalization: independently verified from first principles ($\frac{d}{ds}\operatorname{Var}_{\mu_s}(P_{t-s}f) = 2\mu_s\Gamma(P_{t-s}f) \ge 2\gamma_\star\operatorname{Var}_{\mu_s}(P_{t-s}f)$ and $\frac{1-d_{\rm TV}(\mu,\nu)}{d_{\rm TV}(\mu,\nu)} \le \frac{2(\operatorname{Var}_\mu h + \operatorname{Var}_\nu h)}{(\mu h - \nu h)^2}$ yield $t_x(\varepsilon) - t_x(1-\varepsilon) \le \frac{3\log(1/\varepsilon)}{2\gamma_\star}$ for $0 < \varepsilon \le 1/2$).
  - Maximizing over $x$ in (8.3) by choosing $x$ attaining the *later* quantile $t_*(\varepsilon)$, giving $t_*(\varepsilon) - t_*(1-\varepsilon) \le \frac32 C_P \log(1/\varepsilon)$ and continuous-time cutoff about $m_n$ with window $1$.
  - Lazy decomposition $T = \delta I + (1-\delta)K_n$ for fixed $0 < \delta < p \le 1/2$, stochasticity/irreducibility/invariance of $K_n$, time-change identity (8.4) ($\exp[s(K_n-I)] = P_{s/[n(1-\delta)]}$), center/window scaling $((1-\delta)n m_n, n) \mapsto (n m_n, n)$, and deduction of $t_{\rm d}(a) = n m_n + O_a(n)$.
