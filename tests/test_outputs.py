import json
from pathlib import Path

import pytest

REPORT = Path("/app/report.json")

# Expected values computed from /app/access.log (6 requests):
#   192.168.0.1 -> /index.html
#   192.168.0.2 -> /about.html
#   192.168.0.1 -> /index.html
#   10.0.0.5    -> /api/login
#   192.168.0.2 -> /index.html
#   10.0.0.5    -> /about.html
# => 6 total requests, 3 unique IPs, /index.html is the top path (3 hits).
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT.exists(), "no report.json found"
    try:
        return json.loads(REPORT.read_text())
    except json.JSONDecodeError as exc:
        pytest.fail(f"report.json is not valid JSON: {exc}")


def test_report_exists_and_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    _load_report()


def test_total_requests():
    """Criterion 2: total_requests equals the number of requests in the log."""
    report = _load_report()
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP addresses."""
    report = _load_report()
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS


def test_top_path():
    """Criterion 4: top_path is the single most-requested path."""
    report = _load_report()
    assert report.get("top_path") == EXPECTED_TOP_PATH
