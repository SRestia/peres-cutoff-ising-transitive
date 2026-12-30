# Cutoff for fast-mixing Ising heat-bath dynamics on vertex-transitive graphs (Pure)

**Status: complete proof with a verification record (version 1.2). Not peer reviewed.**

> [Project difficulty · v2](https://github.com/SRestia/ai-for-math-research/blob/main/docs/scoring-v2.md)　 5-medium ── **92.1** ── 5-high　 ·　 Near the 94 boundary · filed under **5-medium**

We mark a solution **Pure** when our own original arguments resolve the central difficulty, the proof covers the full question, and our literature search found no earlier solution of the same scope.

This repository contains a proof of **Conjecture 1 of Levin, Luczak and Peres** ([arXiv:0712.0790](https://arxiv.org/abs/0712.0790)) for the zero-field ferromagnetic Ising model:

> Let (G_n) be finite vertex-transitive graphs. If the heat-bath Glauber dynamics on G_n has t_mix = O(n log n), then it exhibits cutoff.

The paper proves worst-case total-variation cutoff, with a window of order n for uniform random scan (bounded window with rate one at each site). Degrees and couplings may vary, and disconnected graphs are handled. All constants are non-constructive, so the window bounds are qualitative.

[Zenodo (DOI 10.5281/zenodo.25114386)](https://doi.org/10.5281/zenodo.25114386) · [Paper (PDF)](paper/peres-cutoff-ising.pdf) · [Markdown](paper/peres-cutoff-ising.md) · [Verification record](verification/README.md) · [Numerical checks](numerics/README.md)

## What has and has not been checked

- The proof was written by an AI system (GPT-6.3 Astra, OpenAI).
- Its core argument and its reductions were checked in **three independent reviews by two non-author vendors**: one by Gemini 4 Neon (Google) and two by Claude (Anthropic). Each reviewer worked independently, and each review contained a deliberately planted false claim; **all planted claims were caught**. No mathematical gap was found; the reviewers' corrections are incorporated in the draft.
- The whole final manuscript, including Appendix A, was then reviewed in five segments by fresh GPT-6.3 Astra sessions without the authoring context, and Sections 1–3, 8 and Appendix A again by Gemini 4 Neon; each review again contained a planted false claim, and all were caught. Beyond these, the reviews found only minor points, corrected in version 1.1.
- A reference check of every cited result against its source found no mismatch, and an audit of every hypothesis concluded that the theorem covers Conjecture 1 as originally formulated.
- Literature searches on the day of release (two passes, plus citation tracking of about 460 records) found no earlier proof of the theorem.
- The special case of the Pedrotti–Salez theorem ([arXiv:2607.05345](https://arxiv.org/abs/2607.05345)) used in the last step is proved in Appendix B, so the argument does not depend on that preprint; Appendix B was reviewed separately, again with a planted false claim that was caught.
- **Not done:** peer review and formal (Lean) verification. The only unrefereed input is our companion preprint ([DOI 10.5281/zenodo.25063356](https://doi.org/10.5281/zenodo.25063356)).

Until it has been independently refereed, please read it as a carefully checked preprint, not an established theorem. Corrections are welcome via GitHub issues.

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
| **Gemini** (Google; Gemini 4 Neon) | The third independent review of the core argument; two whole-manuscript segment reviews |

## How to cite

Shuo Zhang, *Cutoff for fast-mixing Ising heat-bath dynamics on vertex-transitive graphs*, preprint, version 1.2, Zenodo, 2026. [doi:10.5281/zenodo.25114386](https://doi.org/10.5281/zenodo.25114386) (all versions: [doi:10.5281/zenodo.25114385](https://doi.org/10.5281/zenodo.25114385)).

## Difficulty in our project

**[v2 · S13](https://github.com/SRestia/ai-for-math-research/blob/main/docs/scoring-v2.md#收藏册怎样读) · 2026-12-30**　**92.1 · 5-medium** · Claude 92.3 · GPT 91.9. Within two points of the 94 boundary.

The rating estimates the difficulty of the full original problem before a solution. It does not certify the proof or establish priority. Scores on the two scales are not directly comparable.

### Original rating and scale (v1, historical)

In our project this problem is rated **94/120, layer 5-high**.

**How we score.** The score rates the difficulty of the problem itself, as it stood before it was solved; it is not lowered by later tools (including our own methods) or by how quickly we solved it. It is subjective, with an error of about ±10. One AI model proposes the score and a model from another vendor challenges and adjusts it. The scale runs from 1 to 120 in six layers of 20 points, each split into low, medium and high thirds, with Millennium Prize problems at 120. Effort grows roughly by an order of magnitude per layer. Solved famous problems are placed by their difficulty before they were solved. Calibration points: Elizalde's Conjecture 6.2 ≈ 52 and Chen–Lin's Problem 6.2 ≈ 58.

| Layer | Score | Typical effort | Reference examples |
| --- | --- | --- | --- |
| 1 | 1–20 | Textbook exercises | — |
| 2 | 21–40 | Hours to days for a strong competitor | Hard olympiad problems |
| 3 (low / medium / high) | 41–47 / 48–53 / 54–60 | Weeks to months for a strong PhD student or an expert | Problems posed at the end of papers; problem-column and Kourovka-type problems |
| 4 (low / medium / high) | 61–67 / 68–73 / 74–80 | Months to years for experts, or large computations | R(4,5) = 25; nonexistence of a projective plane of order 10 |
| 5 (low / medium / high) | 81–87 / 88–93 / 94–100 | Open for decades; breakthroughs by top teams | Sensitivity conjecture; four colour theorem; bounded prime gaps |
| 6 (low / medium / high) | 101–107 / 108–113 / 114–120 | Central problems open for 50–100+ years up to Millennium level | Mordell conjecture; Fermat's Last Theorem; Poincaré conjecture |
