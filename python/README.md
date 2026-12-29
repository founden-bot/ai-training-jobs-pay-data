# aitraining-jobs

Zero-dependency Python CLI and client for live AI training market data from [AITraining.jobs](https://aitraining.jobs/developers):

- **Live hourly pay benchmarks** across 50+ specialist professions (`https://aitraining.jobs/benchmarks.json`, CC BY 4.0)
- **Open AI training evaluation rubrics** for software engineering, medicine, law, finance, and STEM (`https://aitraining.jobs/rubrics.json`, CC BY 4.0)
- **Live coding-evaluation and agent-benchmarking contracts** for software, ML/GPU, data science, and security engineers (`https://aitraining.jobs/feeds/developers.json`)
- **Non-coding domain specialist contracts** for physicians, nurses, attorneys, CPAs, finance leads, and STEM PhDs (`https://aitraining.jobs/feeds/domain-experts.json`)
- **Zero-auth Remote MCP Server** configuration (`https://aitraining.jobs/api/mcp`) for Claude Desktop, Cursor, VS Code, Windsurf, and OpenAI Agents

## Install

From the repository root in a virtual environment, install this checkout.

```bash
python3 -m pip install ./python
```

## Find work in a language you use professionally

A language and a country answer different questions. A Portuguese speaker in Brazil can look for listings that mention Portuguese and explicitly accept applicants living in Brazil. A doctor who reviews Japanese answers can check the clinical track instead of limiting the search to translation jobs.

```bash
aitraining-jobs experts --language pt --country BR --direct
aitraining-jobs experts --track medicine-clinical --language ja --country JP --direct
aitraining-jobs jobs --language de --country DE --direct --json
```

Try `de`, `fr`, `es`, `ja`, `ko`, `nl`, `pt`, `ar` or `zh`. Use `mandarin` if you need an explicit mention of Mandarin. The returned `language_match` quotes the title or requirement that mentions the language. Read the full requirements to check the language pair, credentials and hours. For a certified interpreter, also try a search without a language since some listings ask for a credential without naming a pair.

With `--direct`, a result links to the specific opening and omits waitlists. A search can return zero jobs. Use `--platform` to check a single platform.

Some of the links are from our partners. We might earn a commission if you click one.

## CLI Usage

```bash
# Live hourly pay benchmarks by specialist profession
aitraining-jobs benchmarks
aitraining-jobs benchmarks --limit 15

# CC BY 4.0 AI evaluation rubrics (coding, medicine, law, finance, stem)
aitraining-jobs rubrics
aitraining-jobs rubrics coding

# Live remote developer & ML evaluation contracts
aitraining-jobs jobs --track software-swe --country US --limit 10
aitraining-jobs jobs --track ml-gpu --country GB --limit 10

# Live non-coding specialist contracts (healthcare, legal, finance, stem, bilingual)
aitraining-jobs experts --track medicine-clinical --country US --limit 10

# Print ready-to-paste zero-auth MCP server configuration
aitraining-jobs mcp
```

## Python API

```python
from aitraining_jobs import (
    get_benchmarks,
    get_rubrics,
    get_developer_roles,
    get_domain_expert_roles,
)

benchmarks = get_benchmarks()
for row in benchmarks["professions"][:5]:
    print(row["label"], f"${round(row['median_usd_hr'])}/hr median", row["open_roles"], "open")

rubrics = get_rubrics(track="coding")
roles = get_developer_roles(track="software-swe", country="US")
matches = get_domain_expert_roles(language="pt", country="BR", direct=True)
for job in matches["roles"]:
    print(job["title"], job["language_match"], job["eligibility"], job["url"])
```

## Screen Preparation & Employer Access

- **Applying to AI training screens?** Practise realistic written rubric tasks and spoken AI mock interviews with question-by-question scorecards at [aitraining.jobs/prep](https://aitraining.jobs/prep) or run the free 3-question check at [aitraining.jobs/tools/ai-screen-simulator](https://aitraining.jobs/tools/ai-screen-simulator).
- **Hiring US domain specialists for an AI lab or evaluation team?** Browse anonymized opted-in US cohorts and subscribe monthly or annually on Stripe at [aitraining.jobs/hire](https://aitraining.jobs/hire).

## License

Code is MIT licensed. Market benchmark and rubric datasets served by AITraining.jobs are published under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) with attribution to AITraining.jobs.
