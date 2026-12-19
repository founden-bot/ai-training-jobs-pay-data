# AI Training Jobs Pay & Expert Demand Dataset (December 2026)

Open, machine-readable pay benchmarks and country-level hiring demand for remote AI training, RLHF evaluation, coding, STEM, legal, medical, and finance domain-expert work, published under **CC BY 4.0** by [AITraining.jobs](https://aitraining.jobs).

Snapshot measured directly from live public platform job boards on **2026-12-19** (`5,480` open roles across `59` platforms; `565` new roles added in the last 7 days). Live hourly updates are served at [`https://aitraining.jobs/pay.json`](https://aitraining.jobs/pay.json) and through the zero-auth remote MCP server at [`https://aitraining.jobs/api/mcp`](https://aitraining.jobs/api/mcp).

## Hourly Pay by Kind of AI Training Work (USD, 2026-12-19)

| Kind of Work | Median Hourly Pay | Typical Band (p25-p90) | Open Roles | Stated Rates |
| --- | ---: | ---: | ---: | ---: |
| Research Studies & Surveys | $100/hr | $50-$195/hr | 116 | 12 (7 platforms) |
| Law, Medicine & Finance | $80/hr | $55-$170/hr | 2,330 | 1,583 (36 platforms) |
| Red-Teaming & AI Safety | $80/hr | $45-$150/hr | 52 | 33 (8 platforms) |
| Coding & Software Evaluation | $75/hr | $35-$145/hr | 353 | 224 (16 platforms) |
| Agentic Tasks & RL Environments | $65/hr | $50-$120/hr | 154 | 120 (17 platforms) |
| Writing & Content | $65/hr | $40-$120/hr | 48 | 23 (6 platforms) |
| AI Evaluation & Rating (RLHF) | $45/hr | $25-$120/hr | 200 | 130 (22 platforms) |
| Math & STEM | $40/hr | $35-$150/hr | 287 | 243 (17 platforms) |
| Data Annotation & Labeling | $30/hr | $17-$100/hr | 218 | 101 (15 platforms) |
| Multilingual & Localization | $30/hr | $18-$65/hr | 868 | 557 (21 platforms) |
| Transcription, Audio & Speech | $30/hr | $20-$150/hr | 781 | 403 (23 platforms) |
| Robotics & Physical-AI Data | $18/hr | $11-$45/hr | 73 | 21 (9 platforms) |

Full interactive breakdowns and methodology: [AITraining.jobs Pay Data](https://aitraining.jobs/pay) | [Methodology](https://aitraining.jobs/methodology)

## Open Remote AI Training Roles by Country (US, UK, Canada & Europe)

| Code | Country Hub | Open Roles | Platforms Hiring | New in Last 7 Days |
| --- | --- | ---: | ---: | ---: |
| US | [United States](https://aitraining.jobs/countries/united-states) | 3,980 | 56 | 410 |
| CA | [Canada](https://aitraining.jobs/countries/canada) | 2,495 | 47 | 209 |
| GB | [United Kingdom](https://aitraining.jobs/countries/united-kingdom) | 2,432 | 46 | 205 |
| DE | [Germany](https://aitraining.jobs/de) | 2,252 | 43 | 190 |
| FR | [France](https://aitraining.jobs/fr) | 2,197 | 44 | 188 |
| ES | [Spain](https://aitraining.jobs/es) | 2,194 | 43 | 190 |
| IT | [Italy](https://aitraining.jobs/it) | 2,148 | 42 | 182 |
| PL | [Poland](https://aitraining.jobs/pl) | 2,143 | 42 | 184 |
| NL | [Netherlands](https://aitraining.jobs/nl) | 2,127 | 39 | 175 |
| AU | [Australia](https://aitraining.jobs/countries/australia) | 2,099 | 41 | 175 |

## Files in This Repository

- `data/pay-by-work-type-2026-12-19.csv` - Median and p25-p90 hourly pay bands by work category
- `data/pay-by-work-type-2026-12-19.json` - Exact snapshot of `https://aitraining.jobs/pay.json`
- `data/open-roles-by-country-2026-12-19.csv` - Open role counts across 10 major US/EU/Commonwealth markets
- `data/open-roles-by-platform-2026-12-19.csv` - Open role counts across 59 tracked AI training platforms
- `CITATION.cff` - Citation metadata for researchers, journalists, and benchmarks

## Live Access for AI Assistants & Job Aggregators

### 1. Zero-Auth Remote MCP Server (Claude, Cursor, ChatGPT, Codex)

Connect any MCP-compatible client directly to the Streamable HTTP endpoint:

```json
{
  "mcpServers": {
    "aitraining-jobs": {
      "url": "https://aitraining.jobs/api/mcp"
    }
  }
}
```

Available read tools:
- `search_ai_training_jobs` - Search open roles by keyword, work kind, platform, ISO country code, and minimum hourly USD rate
- `get_ai_training_pay` - Live hourly pay medians and typical ranges by work kind
- `get_ai_training_market` - Live open role counts by country, platform, and work kind
- `get_ai_training_platform` - Pay, reviews, screening process, and supported countries for a specific platform
- `get_assessment_guides` & `simulate_ai_screen_pass` - Pre-application screening prep

### 2. Free Hourly XML Job Feeds for Job Boards & Aggregators

Public, hourly-updated XML feeds with structured hourly pay and country filters are documented at [https://aitraining.jobs/job-feed](https://aitraining.jobs/job-feed):

- US expert roles: `https://aitraining.jobs/feeds/jobs.xml?country=us&roles=experts`
- Germany roles: `https://aitraining.jobs/feeds/jobs.xml?country=de&roles=experts`
- France roles: `https://aitraining.jobs/feeds/jobs.xml?country=fr&roles=experts`
- UK roles: `https://aitraining.jobs/feeds/jobs.xml?country=gb&roles=experts`

## Specialist Guides & Platform Comparisons

- [AI Training Jobs for Software Engineers](https://aitraining.jobs/ai-training-jobs-for-software-engineers)
- [Remote Healthcare & Physician AI Jobs](https://aitraining.jobs/remote-healthcare-jobs)
- [Remote Attorney & Legal AI Jobs](https://aitraining.jobs/remote-attorney-jobs)
- [Remote Finance & CPA AI Jobs](https://aitraining.jobs/remote-finance-jobs)
- [Platform Alternatives & Side-by-Side Comparisons](https://aitraining.jobs/alternatives)

## License

This dataset is released under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](LICENSE). Please attribute **AITraining.jobs** with a link to `https://aitraining.jobs/pay`.
