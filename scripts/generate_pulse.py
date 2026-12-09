#!/usr/bin/env python3
"""Generate profile pulse SVG + README block from live Salda health."""

from __future__ import annotations

import datetime as dt
import pathlib
import random
import re
import urllib.error
import urllib.request
import zoneinfo

ROOT = pathlib.Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
SVG = ROOT / "assets" / "pulse.svg"
HEALTH_URL = "https://salda.edggdev.cloud/health"
TZ = zoneinfo.ZoneInfo("America/Mexico_City")

NOTES = [
    "Prefer boring reliability over clever failure modes.",
    "Ports and adapters keep payment rails replaceable.",
    "A green healthcheck is a contract, not a decoration.",
    "Ship the demo path first; polish rides along.",
    "Edge error pages are product, not afterthoughts.",
    "CoDi clears; your logs should too.",
    "Small surfaces. Explicit boundaries. Measurable deploys.",
    "Latency budgets beat feature checklists under pressure.",
]


def probe() -> tuple[str, str]:
    try:
        with urllib.request.urlopen(HEALTH_URL, timeout=8) as res:
            code = res.status
            body = res.read(120).decode("utf-8", "replace").strip().replace("\n", " ")
            if 200 <= code < 300:
                return "online", body or "ok"
            return "degraded", f"HTTP {code}"
    except urllib.error.HTTPError as err:
        return "degraded", f"HTTP {err.code}"
    except Exception as err:  # noqa: BLE001
        return "offline", type(err).__name__


def svg_markup(status: str, detail: str, when: str, note: str) -> str:
    color = {"online": "#22c55e", "degraded": "#eab308", "offline": "#ef4444"}.get(status, "#a89888")
    detail_short = (detail[:54] + "...") if len(detail) > 55 else detail
    note_short = (note[:62] + "...") if len(note) > 63 else note
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="680" height="160" viewBox="0 0 680 160"'
        ' role="img" aria-label="Profile pulse">\n'
        "  <defs>\n"
        '    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">\n'
        '      <stop offset="0%" stop-color="#0c0a09"/>\n'
        '      <stop offset="100%" stop-color="#1c1410"/>\n'
        "    </linearGradient>\n"
        "  </defs>\n"
        '  <rect width="680" height="160" rx="12" fill="url(#bg)" stroke="#3f2e24"/>\n'
        '  <text x="28" y="36" fill="#f54900" font-family="ui-monospace, SFMono-Regular, Menlo, monospace"'
        ' font-size="13" font-weight="600">SALDA / PROFILE PULSE</text>\n'
        f'  <circle cx="640" cy="30" r="7" fill="{color}"/>\n'
        f'  <text x="28" y="68" fill="#f4eee8" font-family="ui-monospace, SFMono-Regular, Menlo, monospace"'
        f' font-size="20">{status.upper()}</text>\n'
        f'  <text x="28" y="96" fill="#d6c4b4" font-family="ui-monospace, SFMono-Regular, Menlo, monospace"'
        f' font-size="13">{when} - {detail_short}</text>\n'
        f'  <text x="28" y="124" fill="#a89888" font-family="ui-monospace, SFMono-Regular, Menlo, monospace"'
        f' font-size="12">{note_short}</text>\n'
        "</svg>\n"
    )


def readme_block(status: str, detail: str, when: str, note: str) -> str:
    bar = {"online": "##########", "degraded": "#####.....", "offline": "##........"}.get(status, "..........")
    d = detail[:42]
    w = when[:42]
    n = note[:42]
    return (
        "```text\n"
        "┌─ profile pulse ──────────────────────────────────────┐\n"
        "│  target   salda.edggdev.cloud                         │\n"
        f"│  status   {status:<8}  signal {bar:<10}              │\n"
        f"│  detail   {d:<42} │\n"
        f"│  clock    {w:<42} │\n"
        f"│  note     {n:<42} │\n"
        "└──────────────────────────────────────────────────────┘\n"
        "```\n\n"
        "![Profile pulse](./assets/pulse.svg)\n"
    )


def main() -> None:
    status, detail = probe()
    when = dt.datetime.now(TZ).strftime("%Y-%m-%d %H:%M %Z")
    note = random.choice(NOTES)
    SVG.parent.mkdir(parents=True, exist_ok=True)
    SVG.write_text(svg_markup(status, detail, when, note), encoding="utf-8")
    text = README.read_text(encoding="utf-8")
    block = readme_block(status, detail, when, note)
    updated, n = re.subn(
        r"<!-- pulse:start -->.*?<!-- pulse:end -->",
        f"<!-- pulse:start -->\n{block}<!-- pulse:end -->",
        text,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit("pulse markers missing in README.md")
    README.write_text(updated, encoding="utf-8")
    print(f"pulse status={status} detail={detail!r}")


if __name__ == "__main__":
    main()
