"""Command-line interface for live AITraining.jobs benchmarks, rubrics, and specialist contracts."""

from __future__ import annotations

import argparse
import json
import sys
from urllib.error import HTTPError
from typing import Any, Dict, List, Optional

from .client import (
    BASE_URL,
    get_benchmarks,
    get_developer_roles,
    get_domain_expert_roles,
    get_rubrics,
    mcp_config,
)


def _format_pay(row: Dict[str, Any]) -> str:
    lo = row.get("pay_hourly_low")
    hi = row.get("pay_hourly_high")
    if isinstance(lo, (int, float)) and isinstance(hi, (int, float)) and lo > 0 and hi > 0:
        if round(lo) == round(hi):
            return f"${round(lo)}/hr"
        return f"${round(lo)}-${round(hi)}/hr"
    if isinstance(lo, (int, float)) and lo > 0:
        return f"From ${round(lo)}/hr"
    if isinstance(hi, (int, float)) and hi > 0:
        return f"Up to ${round(hi)}/hr"
    comp = row.get("compensation_text")
    if isinstance(comp, str) and comp.strip():
        return comp.strip()
    return "Rate not stated"


def _cmd_benchmarks(args: argparse.Namespace) -> int:
    data = get_benchmarks()
    if args.json:
        print(json.dumps(data, indent=2))
        return 0
    rows = data.get("professions", [])
    if args.field:
        q = args.field.strip().lower()
        rows = [r for r in rows if q in str(r.get("label", "")).lower() or q in str(r.get("group", "")).lower()]
    rows = rows[: args.limit]
    print(f"AITraining.jobs Live Specialist Pay Benchmarks (updated {str(data.get('updated', 'today'))[:10]})")
    print(f"{'Profession':<34} {'Median/hr':>10} {'Typical':>14} {'Open':>6}")
    print("-" * 68)
    for r in rows:
        med = f"${round(float(r.get('median_usd_hr', 0)))}/hr"
        lo = round(float(r.get("typical_low_usd_hr", 0)))
        hi = round(float(r.get("typical_high_usd_hr", 0)))
        band = f"${lo}-${hi}/hr"
        print(f"{str(r.get('label', ''))[:33]:<34} {med:>10} {band:>14} {int(r.get('open_roles', 0)):>6}")
    print(f"\nFull table & screen prep: {BASE_URL}/benchmarks | {BASE_URL}/prep")
    return 0


def _cmd_rubrics(args: argparse.Namespace) -> int:
    data = get_rubrics(track=args.track)
    if args.json:
        print(json.dumps(data, indent=2))
        return 0
    tracks = data.get("tracks", [])
    if not tracks:
        print("No rubric tracks matched.", file=sys.stderr)
        return 1
    for t in tracks:
        print(f"=== {t.get('title')} ({t.get('id')}) ===")
        print(f"Audience: {t.get('audience')}")
        print(f"Automatic fail: {t.get('automatic_fail')}")
        for c in t.get("criteria", []):
            print(f"  - [{c.get('weight_pct')}%] {c.get('dimension')}: {c.get('passing_standard')}")
        print()
    print(f"Full CC BY 4.0 rubrics & graded practice: {BASE_URL}/rubrics | {BASE_URL}/prep")
    return 0


def _print_roles(heading: str, data: Dict[str, Any], limit: int) -> int:
    roles = data.get("roles", data.get("items", []))[:limit]
    print(heading)
    if not roles:
        print("No matching openings. Check the language, country, platform and track.")
        return 0
    for r in roles:
        title = r.get("title", "Role")
        plat = r.get("platform") or r.get("platform_name") or ""
        pay = _format_pay(r)
        url = r.get("url") or r.get("job_url") or f"{BASE_URL}/developers"
        print(f"- {title} ({plat}) | {pay}")
        if r.get("eligibility"):
            print(f"  {r['eligibility']}")
        if r.get("language_match") and r["language_match"] != title:
            print(f"  {r['language_match']}")
        print(f"  {url}")
    print("Some of the links are from our partners. We might earn a commission if you click one.")
    print(f"\nScreen prep & mock interviews: {BASE_URL}/prep")
    return 0


def _cmd_jobs(args: argparse.Namespace) -> int:
    data = get_developer_roles(track=args.track, country=args.country, language=args.language, direct=args.direct, platform=args.platform)
    if args.json:
        print(json.dumps(data, indent=2))
        return 0
    return _print_roles("AITraining.jobs Live Developer & ML Evaluation Contracts", data, args.limit)


def _cmd_experts(args: argparse.Namespace) -> int:
    data = get_domain_expert_roles(track=args.track, country=args.country, language=args.language, direct=args.direct, platform=args.platform)
    if args.json:
        print(json.dumps(data, indent=2))
        return 0
    return _print_roles("AITraining.jobs Live Non-Coding Domain Specialist Contracts", data, args.limit)


def _cmd_mcp(args: argparse.Namespace) -> int:
    print(json.dumps(mcp_config(), indent=2))
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="aitraining-jobs",
        description="Query live AI training hourly pay benchmarks, CC BY 4.0 evaluation rubrics, and specialist contracts from AITraining.jobs.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_b = sub.add_parser("benchmarks", help="Show live hourly pay benchmarks by specialist profession")
    p_b.add_argument("--field", help="Filter by profession or field substring")
    p_b.add_argument("--limit", type=int, default=15, help="Maximum rows to display")
    p_b.add_argument("--json", action="store_true", help="Output raw JSON")
    p_b.set_defaults(func=_cmd_benchmarks)

    p_r = sub.add_parser("rubrics", help="Show CC BY 4.0 AI evaluation rubrics")
    p_r.add_argument("track", nargs="?", help="Optional track filter (coding, medicine, law, finance, stem)")
    p_r.add_argument("--json", action="store_true", help="Output raw JSON")
    p_r.set_defaults(func=_cmd_rubrics)

    filters = argparse.ArgumentParser(add_help=False)
    filters.add_argument("--country", help="Two-letter country of residence, for example BR")
    filters.add_argument("--language", help="Working language, for example pt, Japanese or Mandarin")
    filters.add_argument("--platform", help="Platform slug, for example turing")
    filters.add_argument("--direct", action="store_true", help="Only active listings with a job-specific link")

    p_j = sub.add_parser("jobs", parents=[filters], help="List live developer, ML, data science, and security evaluation contracts")
    p_j.add_argument("--track", help="Track key (software-swe, agent-rl, ml-gpu, security-devops, data-quant)")
    p_j.add_argument("--limit", type=int, default=10, help="Maximum roles to display")
    p_j.add_argument("--json", action="store_true", help="Output raw JSON")
    p_j.set_defaults(func=_cmd_jobs)

    p_e = sub.add_parser("experts", parents=[filters], help="List live non-coding domain specialist contracts")
    p_e.add_argument("--track", help="Track key (medicine-clinical, law-legal, finance-accounting, stem-phd, bilingual-tier1)")
    p_e.add_argument("--limit", type=int, default=10, help="Maximum roles to display")
    p_e.add_argument("--json", action="store_true", help="Output raw JSON")
    p_e.set_defaults(func=_cmd_experts)

    p_m = sub.add_parser("mcp", help="Print zero-auth Remote MCP Server JSON config")
    p_m.set_defaults(func=_cmd_mcp)

    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except HTTPError as exc:
        if exc.code != 400:
            raise
        parser.error("Check the track, country, working language and platform selected for this feed.")
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
