# Verification record

The reports are kept as written by the reviewers (in Chinese), with internal file paths removed; their verdicts are unchanged. Internal labels: **R23g** is the draft of Sections 4–8 (GPT-6.3 Astra), **R23c** the draft of the essential-variable recursion (Section 5, GPT-6.3 Astra), **T9** the draft of the high-degree case (Section 3, GPT-6.2 Astra).

Author of the core argument: OpenAI (GPT-6.3 Astra). Reviews: **two non-author vendors, three independent reviews** of the core argument, plus earlier single reviews of the supporting steps. Each of the three core reviews contained one planted false claim, and all three were caught; the supporting reviews also contained planted claims (see the table).

| File | Reviewer | Scope | Verdict | Planted claim |
|---|---|---|---|---|
| `review_core_gemini_neon.md` | Gemini 4 Neon (Google) | Sections 6–7 (likelihood ratio, orthogonality, Gram summation, absorption) | Holds; no substantive gap; 3 presentation fixes | Caught |
| `review_A_claude.md` | Claude Opus 5.5 (Anthropic) | Section 4 (single-site forgetting), Section 5 on finite graphs, Section 8 (external theorems), reduction to the conjecture | Holds; 5 fixes (incorporated) | Caught |
| `review_B_claude.md` | Claude Opus 5.5 (Anthropic) | Sections 6–7, with exact small-graph computations | Holds; 6 fixes (incorporated) | Caught |
| `review_essential_variables_claude.md` | Claude Opus 5.5 | Essential-variable recursion (Section 5) and its local-limit version | Holds after a counting fix | Its planted claim (uniform decay of the plus-chain magnetization on all such graphs) turned out to be true and is proved in Section 4; the reviewer's rejection of it was overruled by review A |
| `review_HD_claude.md` | Claude Opus 5.5 | High-degree case (Section 3) | Holds | Caught |
| `review_short_time_gradient_claude.md` | Claude Opus 5.5 | Short-time gradient bound used in Section 7 | Holds | Caught |
| `novelty_search.md`, `novelty_search_release_day.md` | GPT-6.3 Astra (web) | Prior work, two passes on 12 December 2026 | No earlier proof of the main theorem found | — |

## Whole-manuscript review and checklist (12 December 2026, version 1.1)

The final text was then reviewed segment by segment, with a planted false claim in each review ([list](planted_claims_whole_manuscript.md)). Under the project's rule for this stage, separate sessions of one vendor without the authoring context count as independent reviewers.

| File | Reviewer | Scope | Verdict | Planted claim |
|---|---|---|---|---|
| `review_whole_S1_gpt63.md` | fresh GPT-6.3 Astra session | Abstract, §§1–3 | Holds; 1 minor point (discrete window definition), fixed | Caught |
| `review_whole_S2_gpt63.md` | fresh GPT-6.3 Astra session | §§4–5 | Holds; nothing beyond the planted claim | Caught |
| `review_whole_S3_gpt63.md` | fresh GPT-6.3 Astra session | §§6–7 | Holds; nothing beyond the planted claim | Caught |
| `review_whole_S4_gpt63.md` | fresh GPT-6.3 Astra session | §§8–9, consistency of abstract and Theorem 1.1 | Holds; 2 minor points (§9.4 justification, a stray label), fixed | Caught |
| `review_whole_S5_gpt63.md` | fresh GPT-6.3 Astra session | Appendix A, against the companion preprint v1.2 | Holds and matches the companion; 1 minor point (termination of the computation tree), fixed | Caught |
| `review_whole_neonA_gemini.md` | Gemini 4 Neon | Abstract, §§1–3, §8 | Holds; 2 minor points (degree scope of Prop. 4.2 in §8.1, a remark on [CSC]), fixed | Caught |
| `review_whole_neonB_gemini.md` | Gemini 4 Neon | §3.1 and Appendix A | Holds; nothing beyond the planted claims | Caught (both) |
| `reference_check_and_hypothesis_audit.md` | fresh GPT-6.3 Astra session (web) | Every cited result against its source; every hypothesis against the original conjecture | No mismatched citations; the theorem covers Conjecture 1 as formulated; asked for a version DOI of [A], added | — |
| `novelty_search_citation_tracking.md` | fresh GPT-6.3 Astra session (web) | Citations of LLP, Lubetzky–Sly, Salez, Pedrotti–Salez, Bauerschmidt–Dagallier (Semantic Scholar, OpenAlex; ~460 records) | No earlier proof found | — |

## Appendix B (version 1.2)

To remove the dependence on the Pedrotti–Salez preprint, the special case of its Theorem 1 used in §8.2 was proved from first principles by a GPT-6.3 Astra session that was told not to consult the original proof (Appendix B). A separate fresh session reviewed it; its copy had the constant 3/2 replaced by 1 (with a false step √(ε(1−ε)) ≤ ε).

| File | Reviewer | Scope | Verdict | Planted claim |
|---|---|---|---|---|
| `review_appendix_B_gpt63.md` | fresh GPT-6.3 Astra session | Appendix B | Lemmas correct; the planted constant refuted by an explicit counterexample (seven independent spins) and the correct constant 3/2 recovered; 2 minor conventions, adopted | Caught |

Not done: peer review and formal (Lean) verification. The only unrefereed input is the companion preprint (DOI 10.5281/zenodo.25063356).
