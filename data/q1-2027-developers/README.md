# Q1 2027 LLM Coding-Evaluation & Agent-Benchmarking Contract Pay Dataset

Measured on **25 December 2026** from the public live job feeds of **44 AI-training and evaluation platforms** tracked hourly by [AITraining.jobs](https://aitraining.jobs/developers).

## Key Live Figures (25 Dec 2026)

- **Open technical evaluation contracts:** 1,067 roles across 44 hiring platforms
- **Advertised hourly pay (857 priced technical listings):** median **$85/hr**, 25th-75th percentile **$40-$120/hr**, top advertised rates up to **$300/hr**
- **Five covered engineering tracks:**
  - **Software Engineering & SWE-Bench** (`software-swe`): 731 open roles (median $80/hr, up to $300/hr)
  - **ML Systems, AI Engineering & GPU Kernels** (`ml-gpu`): 62 open roles (median $120/hr, up to $179/hr)
  - **Agentic Benchmarks & RL Environments** (`agent-rl`): 166 open roles (median $80/hr, up to $250/hr)
  - **Security, Cryptography, Cloud & DevOps** (`security-devops`): 82 open roles (median $100/hr, up to $184/hr)
  - **Data Science, Analytics & Quant Modeling** (`data-quant`): 26 open roles (median $125/hr, up to $294/hr)

## Live Programmatic Access (Zero Auth, CC BY 4.0)

- **Interactive Developer Hub (filter by track & country):** https://aitraining.jobs/developers
- **Live JSON Feed:** https://aitraining.jobs/feeds/developers.json (`?track=software-swe&country=US`)
- **Live RSS 2.0 Feed:** https://aitraining.jobs/feeds/developers.xml
- **Zero-Auth MCP Server (Claude Code, Cursor, ChatGPT):** https://aitraining.jobs/api/mcp

## Files Included

1. `llm_coding_eval_agent_benchmarking_q1_2027.csv`: All 1,067 open technical contracts with platform, title, work type, remote location, geo eligibility mode, advertised compensation text, and hourly low/high bounds.
2. `platform_summary_q1_2027.csv`: Per-platform open technical role counts and hourly pay distributions across all 44 platforms (including AfterQuery, Anyone AI, micro1, Fleet AI, Terac, SuperAnnotate, Turing, Sovrano AI, Braintrust, and more).
3. `track_summary_q1_2027.json`: Aggregate counts and pay statistics across all five engineering tracks.

*Disclosure: Some links on AITraining.jobs are from our partners. We might earn a commission if you click one. Pay figures are extracted directly from each platform's public job board.*
