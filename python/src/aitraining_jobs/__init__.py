"""Zero-dependency client for live AITraining.jobs benchmarks, rubrics, and specialist feeds."""

from .client import (
    BASE_URL,
    MCP_URL,
    get_benchmarks,
    get_developer_roles,
    get_domain_expert_roles,
    get_rubrics,
    mcp_config,
)

__version__ = "0.1.0"
__all__ = [
    "BASE_URL",
    "MCP_URL",
    "__version__",
    "get_benchmarks",
    "get_developer_roles",
    "get_domain_expert_roles",
    "get_rubrics",
    "mcp_config",
]
