#!/usr/bin/env python3
"""Validate evidence coverage and age; optionally check public source availability.

A link check never advances checked_at or invents a provider change.
"""

from __future__ import annotations
import argparse
import json
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "docs/tools/search_matrix"


def validate_research(audit, today=None, max_age=45, allow_stale=False):
    today = today or date.today()
    errors = []
    for slug, row in audit["providers"].items():
        try:
            age = (today - date.fromisoformat(row["checked_at"])).days
        except (KeyError, ValueError):
            errors.append(f"{slug}: invalid checked_at")
            continue
        if age < 0 or (age > max_age and not allow_stale):
            errors.append(f"{slug}: review is {age} days old (limit {max_age})")
        for key in ["pricing", "free", "limits", "overview", "category", "status"]:
            if not row.get(key):
                errors.append(f"{slug}: missing {key}")
        if not row.get("source_url", "").startswith("https://"):
            errors.append(f"{slug}: missing HTTPS source")
        primary = row.get("primary_price", {})
        amount = primary.get("amount_usd_per_1k")
        if not primary or not primary.get("billing_unit") or not primary.get("basis"):
            errors.append(f"{slug}: primary pricing basis missing")
        if amount is not None and (
            isinstance(amount, bool)
            or not isinstance(amount, (int, float))
            or amount < 0
        ):
            errors.append(f"{slug}: invalid primary price")
        lowest = row.get("lowest_price", {})
        lowest_amount = lowest.get("amount_usd_per_1k")
        if not lowest or not lowest.get("billing_unit") or not lowest.get("basis"):
            errors.append(f"{slug}: lowest pricing basis missing")
        if lowest_amount is not None and (
            isinstance(lowest_amount, bool)
            or not isinstance(lowest_amount, (int, float))
            or lowest_amount < 0
        ):
            errors.append(f"{slug}: invalid lowest price")
        if (
            isinstance(lowest_amount, (int, float))
            and not isinstance(lowest_amount, bool)
            and isinstance(amount, (int, float))
            and not isinstance(amount, bool)
            and lowest_amount > amount
        ):
            errors.append(f"{slug}: lowest price exceeds primary price")
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-links", action="store_true")
    parser.add_argument("--allow-stale", action="store_true", help="Warn about stale reviews without blocking unrelated updates")
    args = parser.parse_args()
    audit = json.loads((MATRIX / "research.json").read_text())
    errors = validate_research(audit, allow_stale=args.allow_stale)
    if args.allow_stale:
        stale = [e for e in validate_research(audit) if "days old" in e and not e.split("review is ")[1].startswith("-")]
        for warning in stale:
            print("STALE: " + warning)
    for path in (MATRIX / "data").glob("*.json"):
        row = json.loads(path.read_text())
        slug = row["links"]["slug"]
        base = "serpapi" if slug.startswith("serpapi_") else slug
        if base not in audit["providers"]:
            errors.append(f"{slug}: missing source review")
        if row.get("checked_at", {}).get("value") != audit["providers"].get(
            base, {}
        ).get("checked_at"):
            errors.append(f"{slug}: generated review date mismatch")
    report = []
    if args.check_links:
        urls = sorted(
            {
                u
                for r in audit["providers"].values()
                for u in [r["source_url"]] + r.get("sources", [])
            }
        )
        for url in urls:
            try:
                with urlopen(
                    Request(url, headers={"User-Agent": "Anysearch-source-audit/1.0"}),
                    timeout=15,
                ) as response:
                    report.append({"url": url, "status": response.status})
            except HTTPError as exc:
                report.append({"url": url, "status": exc.code, "review_needed": True})
            except (URLError, TimeoutError):
                report.append(
                    {"url": url, "status": "unreachable", "review_needed": True}
                )
        Path("source-check-report.json").write_text(
            json.dumps(
                {
                    "checked_on": date.today().isoformat(),
                    "links": report,
                    "note": "Availability only; no claim verification or checked_at changes.",
                },
                indent=2,
            )
            + "\n"
        )
    if errors:
        raise SystemExit("\n".join(errors))
    print(
        f"research evidence: {len(audit['providers'])} families covered; no paid calls"
    )


if __name__ == "__main__":
    main()
