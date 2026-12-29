"""Stdlib-only HTTP client for AITraining.jobs public CC BY 4.0 JSON endpoints."""

from __future__ import annotations

import json
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

BASE_URL = "https://aitraining.jobs"
MCP_URL = f"{BASE_URL}/api/mcp"
USER_AGENT = "aitraining-jobs-python/0.1.0 (+https://aitraining.jobs/developers)"


def _fetch_json(path: str, params: Optional[Dict[str, str]] = None, timeout: float = 20.0) -> Dict[str, Any]:
    url = f"{BASE_URL}{path}"
    if params:
        clean = {k: v for k, v in params.items() if v}
        if clean:
            url = f"{url}?{urllib.parse.urlencode(clean)}"
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8")
    return json.loads(raw)


def get_benchmarks(timeout: float = 20.0) -> Dict[str, Any]:
    """Return live specialist hourly pay benchmarks across tracked professions (/benchmarks.json)."""
    return _fetch_json("/benchmarks.json", timeout=timeout)


def get_rubrics(track: Optional[str] = None, timeout: float = 20.0) -> Dict[str, Any]:
    """Return CC BY 4.0 specialist AI evaluation rubrics (/rubrics.json), optionally filtered by track id."""
    data = _fetch_json("/rubrics.json", timeout=timeout)
    if track:
        wanted = track.strip().lower()
        tracks = [t for t in data.get("tracks", []) if wanted in str(t.get("id", "")).lower() or wanted in str(t.get("title", "")).lower()]
        return {**data, "tracks": tracks}
    return data


def _specialist_roles(
    path: str,
    track: Optional[str],
    country: Optional[str],
    timeout: float,
    language: Optional[str],
    direct: bool,
    platform: Optional[str],
) -> Dict[str, Any]:
    params = {name: value.strip() for name, value in (
        ("track", track), ("platform", platform), ("language", language),
    ) if value and value.strip()}
    if country:
        params["country"] = country.strip().upper()
    if direct:
        params["direct"] = "true"
    if "language" in params:
        params["source"] = "github-languages"
    data = _fetch_json(path, params=params, timeout=timeout)
    filters = data.get("filters", {})
    if direct and not filters.get("direct"):
        raise ValueError("This feed did not confirm job-specific links.")
    if "language" in params and params["language"].lower() != "all":
        if filters.get("language") in (None, "all") or any(not row.get("language_match") for row in data["roles"]):
            raise ValueError("This feed did not confirm the requested language.")
    return data


def get_developer_roles(
    track: Optional[str] = None,
    country: Optional[str] = None,
    timeout: float = 20.0,
    *,
    language: Optional[str] = None,
    direct: bool = False,
    platform: Optional[str] = None,
) -> Dict[str, Any]:
    """Find coding and ML jobs by working language and country of residence."""
    return _specialist_roles("/feeds/developers.json", track, country, timeout, language, direct, platform)


def get_domain_expert_roles(
    track: Optional[str] = None,
    country: Optional[str] = None,
    timeout: float = 20.0,
    *,
    language: Optional[str] = None,
    direct: bool = False,
    platform: Optional[str] = None,
) -> Dict[str, Any]:
    """Find domain specialist jobs by working language and country of residence."""
    return _specialist_roles("/feeds/domain-experts.json", track, country, timeout, language, direct, platform)


def mcp_config() -> Dict[str, Any]:
    """Return ready-to-paste zero-auth remote MCP configuration for AI coding assistants."""
    return {
        "mcpServers": {
            "aitraining-jobs": {
                "type": "streamable-http",
                "url": MCP_URL,
            }
        }
    }
