import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

_REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def _expected():
    """Recompute ground truth from /app/access.log with the documented rules."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = _REQUEST_RE.search(line)
        if m:
            paths[m.group(1)] += 1
    max_count = max(paths.values())
    top_path = min(p for p, c in paths.items() if c == max_count)
    return total, len(ips), top_path


def _load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_is_json_object_with_required_keys():
    """Criterion 1: /app/report.json exists and is a JSON object with exactly the
    keys total_requests, unique_ips, and top_path."""
    assert REPORT_PATH.exists(), "no /app/report.json found"
    data = _load_report()
    assert isinstance(data, dict), "report.json must be a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty log entries."""
    total, _, _ = _expected()
    data = _load_report()
    assert data["total_requests"] == total


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP addresses."""
    _, unique_ips, _ = _expected()
    data = _load_report()
    assert data["unique_ips"] == unique_ips


def test_top_path():
    """Criterion 4: top_path is the most-requested path (ties broken by the
    lexicographically smallest path)."""
    _, _, top_path = _expected()
    data = _load_report()
    assert data["top_path"] == top_path
