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

Not done: a whole-manuscript review of the final text, peer review, and formal verification.
