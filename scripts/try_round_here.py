"""Try one collector round on the computer this runs on, publishing nothing (user 2026-12-25: could GitHub Actions
take over when the VPS is gone?). Run by .github/workflows/round-trial.yml, or by hand:

    cd pipeline && uv run python ../scripts/try_round_here.py --work DIR --report FILE

The round is the VPS's own job (cli `schedule`) with no publish remote and an empty database, so what it says is what
a takeover would see on a first round. Beside it, a few small requests to sources the round skips without a key or a
cache. Never asked: DXS and the hydrology centre, which answer computers in Thailand only (D31, D37).
Always exits 0: a failed run would email the owner; what failed is in the report.
"""

from __future__ import annotations

import argparse
import json
import time
import urllib.error
import urllib.request
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

PROBES = (
    ("GISTDA (no key sent)", "https://api-gateway.gistda.or.th/api/2.0/resources/features/flood/3days?limit=1"),
    ("Bangkok open data", "https://data.bangkok.go.th/api/3/action/package_show?id=frd_dds"),
    ("iTIC/Longdo yearly events", "https://event.longdo.com/feed/2026"),
)
KEY_ANSWERS = (400, 401, 403, 407)  # GISTDA's gateway refusing a request without a key: it was reached
PROBE_BYTES = 2_000


def probe(name: str, url: str, timeout: float = 40) -> dict[str, Any]:
    from fontokmai.sources.tmd_cap.fetch import USER_AGENT, make_ssl_context

    began = time.monotonic()
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=timeout, context=make_ssl_context()) as response:
            response.read(PROBE_BYTES)
            ok, said = response.status == 200, f"HTTP {response.status}"
    except urllib.error.HTTPError as exc:
        body = exc.read(200).decode("utf-8", "replace").strip().replace("\n", " ")
        ok, said = "gistda" in url and exc.code in KEY_ANSWERS, f"HTTP {exc.code} {body}"
    except OSError as exc:
        ok, said = False, f"{type(exc).__name__}: {exc}"
    return {"name": name, "ok": ok, "said": said, "seconds": round(time.monotonic() - began, 1)}


def one_round(work: Path) -> dict[str, Any]:
    from fontokmai import cli

    args = cli._parse_args(["schedule", "--db", str(work / "state" / "trial.db"), "--out", str(work / "out"),
                            "--writer", "trial", "--cache", str(work / "cache"), "--forecast"])
    if args.publish_remote:
        raise RuntimeError("a trial never publishes")
    began = time.monotonic()
    try:
        summary = cli._scheduled_job(args)(datetime.now(UTC))
    except Exception as exc:  # noqa: BLE001 - what stopped the round is the result
        summary = {"error": f"{type(exc).__name__}: {exc}"}
    manifest = work / "out" / "manifest.json"
    sources = json.loads(manifest.read_text(encoding="utf-8"))["source_status"] if manifest.is_file() else []
    return {"summary": summary, "sources": sources, "seconds": round(time.monotonic() - began, 1)}


def rows(result: dict[str, Any], probes: list[dict[str, Any]]) -> list[tuple[str, bool, str]]:
    """What each source did, one line each: name, reached or not, its own words."""
    summary = result["summary"]
    lines = [(s["source_id"], s["status"] == "ok", s["message"] or f"{s['items_seen']} items")
             for s in result["sources"]]
    if "error" in summary:
        lines.append(("round", False, summary["error"]))
    for part in ("forecast", "outlook", "rivers", "dams", "flows"):
        said = str(summary.get(part) or "said nothing")
        lines.append((part, said.startswith("built"), said))
    return lines + [(p["name"], p["ok"], f"{p['said']} ({p['seconds']} s)") for p in probes]


def report(result: dict[str, Any], probes: list[dict[str, Any]], now: datetime) -> str:
    table = rows(result, probes)
    head = [f"# One round tried here, {now:%Y-%m-%d %H:%M} UTC", "",
            f"{sum(ok for _, ok, _ in table)} of {len(table)} reached · the round took {result['seconds']} s · "
            "nothing published", "", "| source | reached | what it said |", "|---|---|---|"]

    def clean(text: str) -> str:
        return text.replace("|", "/").replace("\n", " ")[:300]

    return "\n".join(head + [f"| {n} | {'yes' if ok else '**NO**'} | {clean(said)} |" for n, ok, said in table]) + "\n"


def main(run: Callable[[Path], dict[str, Any]] = one_round) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, required=True, help="scratch directory")
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=len(PROBES)) as pool:
        waiting = [pool.submit(probe, name, url) for name, url in PROBES]
        result = run(args.work)
        probes = [w.result() for w in waiting]
    args.report.write_text(report(result, probes, datetime.now(UTC)), encoding="utf-8")
    print(json.dumps({**result, "probes": probes}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
