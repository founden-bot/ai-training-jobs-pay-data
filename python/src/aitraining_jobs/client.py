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


def get_developer_roles(
    track: Optional[str] = None,
    country: Optional[str] = None,
    timeout: float = 20.0,
) -> Dict[str, Any]:
    """Return live coding-evaluation and agent-benchmarking contracts (/feeds/developers.json)."""
    params: Dict[str, str] = {}
    if track:
        params["track"] = track.strip()
    if country:
        params["country"] = country.strip().upper()
    return _fetch_json("/feeds/developers.json", params=params, timeout=timeout)


def get_domain_expert_roles(
    track: Optional[str] = None,
    country: Optional[str] = None,
    timeout: float = 20.0,
) -> Dict[str, Any]:
    """Return live non-coding domain specialist contracts (/feeds/domain-experts.json)."""
    params: Dict[str, str] = {}
    if track:
        params["track"] = track.strip()
    if country:
        params["country"] = country.strip().upper()
    return _fetch_json("/feeds/domain-experts.json", params=params, timeout=timeout)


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
