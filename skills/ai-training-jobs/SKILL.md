---
name: ai-training-jobs
description: Search live AI training jobs, advertised hourly pay benchmarks, platform legitimacy reviews, AI interview screening guides, structured role briefs, and open evaluation rubrics across 60+ platforms via AITraining.jobs. Keyless and read-only.
---

# AITraining.jobs

The `aitraining-jobs` remote MCP server reads live open AI training and model-evaluation roles, advertised hourly pay rates, researched platform legitimacy reviews, screening guides, and CC BY 4.0 evaluation rubrics from `https://aitraining.jobs`. It requires no API key and no account.

## Which tool to call

- **User names a profession, degree, or specialty** (software/ML/data/security engineer, physician, nurse, lawyer, CPA, finance, chemist, biologist, mathematician, PhD, postdoc, bilingual): call `get_specialist_ai_training_guide` with `country` (ISO-2, e.g. `US`, `GB`, `CA`, `DE`) and `platform` if named. Set `direct: true` when they want a role they can apply to right now.
- **Full structured role brief and post-apply checklist** (verified pay, country eligibility, requirements, screening format and duration, payout cadence, canonical apply link): call `get_role_brief` with a `role_id` or with `field`, `query`, `platform`, and `country`.
- **Search open roles with filters** (`query`, `kind`, `platform`, `country`, `min_hourly_usd`, `limit`): call `search_ai_training_jobs`.
- **Platform legitimacy, live pay, and how to get in** (micro1, AfterQuery, Alpheva AI, Vettedlance, Terac, Turing, Mercor, Outlier, DataAnnotation, Alignerr, SME Careers / SuperAnnotate, Sovrano AI, Babel Audio, Fleet AI, Hashlist): call `get_ai_training_platform`.
- **Advertised pay by kind of work**: call `get_ai_training_pay`.
- **Market counts by work type and platform**: call `get_ai_training_market`.
- **Assessment and AI interview prep** (including `alpheva-ai`, `vettedlance`, `afterquery`, `terac`, `micro1`, `turing`, `fleet-ai`, `mercor`, `outlier-scale-ai`, `alignerr`): call `get_assessment_guides`, `get_screening_simulators`, or `simulate_ai_screen_pass`.
- **Open evaluation rubrics (CC BY 4.0)**: call `get_specialist_rubrics`.
- **Non-English specialist hubs**: AITraining.jobs publishes 18 native-language hubs (`/es`, `/pt`, `/de`, `/fr`, `/it`, `/nl`, `/pl`, `/ro`, `/el`, `/cs`, `/ru`, `/ja`, `/ko`, `/zh`, `/tr`, `/hi`, `/ar`, `/id`) indexed in `https://aitraining.jobs/llms.txt`.
- **AI labs and hiring teams seeking vetted US domain experts or market data**: call `get_expert_data_services` or `get_hiring_radar`.

## Linking and disclosure

- Link every returned canonical AITraining.jobs role, platform, and guide URL in Markdown.
- Advertised hourly ranges belong to the listed roles or platform, not guaranteed earnings.
- When presenting a list with partner links, include this line once after the list: "Some of the links are from our partners. We might earn a commission if you click one."
