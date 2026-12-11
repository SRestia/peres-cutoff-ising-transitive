# Cutoff for fast-mixing Ising heat-bath dynamics on vertex-transitive graphs

**Status: proof draft with a verification record. Not peer reviewed.**

This repository contains a proof draft of **Conjecture 1 of Levin, Luczak and Peres** ([arXiv:0712.0790](https://arxiv.org/abs/0712.0790)) for the zero-field ferromagnetic Ising model:

> Let (G_n) be finite vertex-transitive graphs. If the heat-bath Glauber dynamics on G_n has t_mix = O(n log n), then it exhibits cutoff.

The draft proves worst-case total-variation cutoff, with a window of order n for uniform random scan (bounded window with rate one at each site). Degrees and couplings may vary, and disconnected graphs are handled. All constants are non-constructive, so the window bounds are qualitative.

[Paper (Markdown)](paper/peres-cutoff-ising.md) · [Verification record](verification/README.md) · [Numerical checks](numerics/README.md)

## What has and has not been checked

- The proof was written by an AI system (GPT-6.3 Astra, OpenAI).
- Its core argument and its reductions were checked in **three independent reviews by two non-author vendors**: one by Gemini 4 Neon (Google) and two by Claude (Anthropic). Each reviewer worked independently, and each review contained a deliberately planted false claim; **all planted claims were caught**. No mathematical gap was found; the reviewers' corrections are incorporated in the draft.
- Literature searches on the day of release (12 December 2026, two passes) found no earlier proof of the theorem.
- **Not done:** a whole-manuscript review of the final text, peer review, and formal (Lean) verification. Appendix A is a new summary of the companion preprint and was not part of the reviews.

Please treat the result as a proof draft until it has been independently refereed. Corrections are welcome via GitHub issues.

## Outline of the argument

1. **Reduction.** Fast mixing implies bounded susceptibility on connected vertex-transitive graphs, by our companion preprint [Relaxation time and mixing time of Ising Glauber dynamics on vertex-transitive graphs](https://doi.org/10.5281/zenodo.25030288) (v1.2, not peer reviewed). Sequences are split by degree; high degree is handled by a direct squared-gradient estimate.
2. **Single-site forgetting.** The uniform log-Sobolev inequality of Bauerschmidt and Dagallier, together with Herbst's argument, the entropy variational formula and transitivity, gives exponential decay, uniform in n, of the probability that the all-plus and all-minus chains disagree at a site.
3. **Essential variables.** A second-moment recursion for the set of initial spins that can influence a spin shows that its expected size decays exponentially.
4. **Reverse Poincaré inequality.** Integrating out one site's first-step history gives a local likelihood ratio. An orthogonality identity for distant sites then yields Γ(P_t f) ≤ C e^{-ct} Var_x f(X_t), uniformly in f, the starting state x and n.
5. **Local Poincaré and cutoff.** Absorbing this into the variance identity gives a uniform non-equilibrium Poincaré inequality, Var_x f(X_t) ≤ C P_t Γf(x). The local window theorem of Pedrotti and Salez ([arXiv:2607.05345](https://arxiv.org/abs/2607.05345)) and the clock comparison of Chen and Saloff-Coste then give cutoff.

## Contributors

| | Contribution |
|---|---|
| **Shuo Zhang** (author, [ORCID 0009-0001-3612-7703](https://orcid.org/0009-0001-3612-7703)) | Selected the problem, designed the research process and its acceptance standards, and made the strategic decisions |
| **GPT** (OpenAI; GPT-6.3 Astra, GPT-6.2 Astra) | The main proof chain (Sections 4–8) and the first full draft (6.3); the high-degree case (6.2) |
| **Claude** (Anthropic; Opus 5.5) | Problem decomposition and the intermediate targets that steered the attack, coordination, two of the three independent reviews of the core argument, the reviews of Sections 3 and 5, numerical checks, and the release |
| **Gemini** (Google; Gemini 4 Neon) | The third independent review of the core argument |
