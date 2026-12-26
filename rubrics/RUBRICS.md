# Open AI Training Evaluation Rubrics & Grading Standards (2027, CC BY 4.0)

Published by [AITraining.jobs](https://aitraining.jobs/rubrics) (live hourly pay data updated 2026-12-26, 52 specialist professions, 4,101 open specialist roles).

- Live interactive rubrics: https://aitraining.jobs/rubrics
- Keyless JSON API (CC BY 4.0, CORS): https://aitraining.jobs/rubrics.json
- Live specialist pay benchmarks (52 professions): https://aitraining.jobs/benchmarks (JSON: https://aitraining.jobs/benchmarks.json)
- Public read-only MCP server (no API key): https://aitraining.jobs/api/mcp
- For US AI labs hiring domain specialists: https://aitraining.jobs/hire

## Medicine & Clinical Evaluation

- **Who grades this track:** Physicians (MD/DO), surgeons, registered nurses (RN/NP), pharmacists, and clinical specialists
- **Typical task format:** Clinical vignette authoring, diagnostic triage verification, drug-interaction fact-checking, and rubric-scored pairwise comparison of frontier model medical responses.
- **Automatic fail trigger:** Missing a red-flag contraindication, unsafe dosage, or life-threatening triage escalation in a model response, or writing vague justifications without citing clinical reasoning.
- **Live hourly pay (2026-12-26):** Surgeons $160/hr median ($115-$305/hr, 9 open); Physicians $110/hr median ($80-$200/hr, 231 open); Radiologists $90/hr median ($75-$250/hr, 11 open); Pharmacists $85/hr median ($80-$135/hr, 10 open); Nurses $70/hr median ($65-$130/hr, 26 open)

| Criterion | Weight | Passing standard | Common AI failure to catch |
| --- | ---: | --- | --- |
| Clinical safety & red-flag triage | 35% | Flags every contraindication, black-box warning, and urgent escalation path with exact patient-specific thresholds. | Gives reassuring general advice while missing time-critical warning signs or renal/pregnancy contraindications. |
| Evidence-based guideline fidelity | 30% | Aligns workup, dosing, and first-line management with current US specialty guidelines and distinguishes standard of care from off-label options. | Cites outdated staging criteria, conflates pediatric and adult dosing, or invents clinical trial endpoints. |
| Differential reasoning & uncertainty | 20% | Ranks likely vs must-not-miss diagnoses and states which missing history or lab values would change management. | Anchors prematurely on the most common diagnosis while ignoring subtle lab or physical-exam clues in the vignette. |
| Atomic, checkable rubric items | 15% | Breaks grading criteria into independent binary checks so two board-certified reviewers assign the same score. | Bundles multiple clinical claims into one subjective check ('answer is thorough and accurate'). |

## Law & Regulatory Evaluation

- **Who grades this track:** Licensed attorneys (JD), bar-admitted litigators, corporate/M&A counsel, IP and regulatory specialists
- **Typical task format:** Jurisdiction-specific case analysis, contract redline evaluation, statutory citation verification, and adversarial legal prompt creation with self-contained grading rubrics.
- **Automatic fail trigger:** Failing to catch a fabricated case citation, misstating controlling jurisdiction, or applying the wrong statutory standard without noting the jurisdictional split.
- **Live hourly pay (2026-12-26):** Lawyers $120/hr median ($80-$200/hr, 213 open); Paralegals, law students and notaries $85/hr median ($60-$145/hr, 17 open)

| Criterion | Weight | Passing standard | Common AI failure to catch |
| --- | ---: | --- | --- |
| Controlling authority & citation verification | 35% | Verifies every cited statute, regulation, and holding against real primary authority and flags hallucinated or overruled precedent. | Invents plausible-sounding case names or misquotes the holding of a real appellate decision. |
| Jurisdiction & procedural posture | 25% | Applies the exact federal or state standard required by the prompt and respects procedural posture (motion to dismiss vs summary judgment). | Blends majority common-law rules with specific state statutory exceptions without distinguishing them. |
| Issue spotting & counter-argument depth | 25% | Identifies non-obvious carve-outs, affirmative defenses, limitation periods, and drafting ambiguities in contract clauses. | Summarizes the headline clause while overlooking cross-referenced definitions, survival clauses, or notice prerequisites. |
| Verifiable rubric structure | 15% | States explicit binary pass/fail items tied to concrete facts in the prompt so independent attorneys reach high inter-annotator agreement. | Uses open-ended style preferences instead of concrete legal elements. |

## Finance & Accounting Evaluation

- **Who grades this track:** CPAs, investment bankers, equity research analysts, actuaries, FP&A leads, tax and audit specialists
- **Typical task format:** Three-statement model auditing, GAAP/IFRS accounting treatment checks, valuation sensitivity verification, tax-rule application, and spreadsheet/agent task grading.
- **Automatic fail trigger:** Approving an arithmetic, sign-convention, or working-capital error in a financial model, or misclassifying an item under US GAAP/IRC rules.
- **Live hourly pay (2026-12-26):** Accountants $95/hr median ($80-$150/hr, 133 open); Actuaries and insurance experts $50/hr median ($40-$120/hr, 50 open)

| Criterion | Weight | Passing standard | Common AI failure to catch |
| --- | ---: | --- | --- |
| Arithmetic, sign conventions & reconciliation | 35% | Recomputes every intermediate subtotal, cash-flow sign, tax shield, and balance-sheet tie-out independently. | Uses the right formula in prose but drops a negative sign in working capital or double-counts depreciation in free cash flow. |
| GAAP / IFRS / tax-code accuracy | 30% | Applies the governing accounting or tax standard (ASC 606, ASC 842, IRC sections) with exact recognition timing and disclosure rules. | Conflates US GAAP and IFRS treatment (for example lease classification or LIFO eligibility) or cites expired tax thresholds. |
| Source-grounded assumptions & sensitivity | 20% | Draws inputs strictly from provided filings or tables, flags missing disclosures, and checks edge cases in valuation multiples. | Hallucinates prior-year figures from memory instead of reading the supplied footnote table. |
| Reproducible step-by-step audit trail | 15% | Writes grading checks with exact numeric tolerances and explicit formula paths so another analyst can audit every point. | Grades only the final headline number without verifying whether the intermediate method was valid. |

## Software Engineering & Agent Evaluation

- **Who grades this track:** Senior software engineers, systems/backend engineers, ML/AI engineers, data scientists, security/DevOps engineers
- **Typical task format:** Multi-file repository bug reproduction, unit-test-backed agent benchmarks, concurrency/security code reviews, and executable evaluation rubrics.
- **Automatic fail trigger:** Missing a silent logic bug, race condition, SQL/command injection, or untested edge case in code that compiles and passes the happy path.
- **Live hourly pay (2026-12-26):** Software engineers $80/hr median ($50-$150/hr, 403 open); Data scientists $95/hr median ($80-$160/hr, 86 open); Cybersecurity experts $90/hr median ($80-$140/hr, 47 open)

| Criterion | Weight | Passing standard | Common AI failure to catch |
| --- | ---: | --- | --- |
| Functional correctness & edge-case verification | 35% | Identifies exact failing inputs (empty states, overflow, timezone/DST, Unicode, off-by-one, null propagation) with deterministic reproduction steps. | Writes clean-looking code that passes basic examples while failing silently on boundary inputs or partial failures. |
| Security, concurrency & failure handling | 25% | Catches injection vectors, authz/tenant leaks, race conditions, resource leaks, and silent exception swallowing. | Introduces subtle TOCTOU races, trusts client-supplied identifiers, or catches errors without surfacing failure states. |
| Executable test suite & determinism | 25% | Every rubric check maps to deterministic unit/integration assertions that fail on the buggy baseline and pass on a valid patch without flakiness. | Tests implementation details (mock call counts) instead of observable contract behavior, or depends on live network/wall-clock state. |
| Minimal, idiomatic patch & architecture fit | 15% | Preserves public interfaces, avoids unrelated refactors, and documents algorithmic complexity or migration tradeoffs clearly. | Rewrites surrounding modules unnecessarily or introduces heavy dependencies for a five-line fix. |

## STEM & Scientific Research Evaluation

- **Who grades this track:** PhDs, postdocs, physicists, chemists, biologists, mathematicians, quantitative and engineering researchers
- **Typical task format:** PhD-level derivation verification, adversarial frontier benchmark problem authoring (where current models fail), experimental protocol review, and symbolic/unit checking.
- **Automatic fail trigger:** Accepting a proof with an unjustified leap, unit/dimensional mismatch, or an ambiguous problem statement that admits multiple contradictory answers.
- **Live hourly pay (2026-12-26):** Physicists $65/hr median ($40-$170/hr, 78 open); Chemists $40/hr median ($40-$125/hr, 74 open); Biologists $40/hr median ($40-$125/hr, 83 open); Mathematicians $40/hr median ($35-$125/hr, 111 open); Mechanical engineers $85/hr median ($70-$155/hr, 83 open); Electrical engineers $90/hr median ($80-$150/hr, 67 open)

| Criterion | Weight | Passing standard | Common AI failure to catch |
| --- | ---: | --- | --- |
| Mathematical & physical derivation rigor | 35% | Verifies every step, boundary condition, sign, convergence assumption, and dimensional balance from first principles. | Reaches a plausible final form via hand-waved algebra, invalid limit swaps, or dropped normalization factors. |
| Frontier difficulty with fair, self-contained prompts | 25% | Constructs an original, unambiguous problem a qualified colleague can solve from the stated assumptions alone, without trick wording. | Creates 'hard' questions by omitting required constants or relying on obscure unstated conventions. |
| Domain & experimental validity | 25% | Confirms chemical stoichiometry, biological assay controls, physical conservation laws, and realistic lab/engineering constraints. | Proposes thermodynamically impossible reaction paths or omits negative controls and error propagation. |
| Unambiguous answer key & partial-credit rubric | 15% | Specifies the exact closed-form or numeric answer (with units and tolerance) plus independent weighted rubric checkpoints. | Writes an essay-style solution with no clear breakdown of which errors invalidate the answer. |
