#!/usr/bin/env python3
"""Render a Pinwright pitch report from JSON into self-contained HTML (and Markdown).

Usage:
    python3 render_report.py DATA.json OUT.html [--md]
    python3 render_report.py DATA.json OUT.md

Standard library only. Field shapes: ../references/report-data.md
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

RTL_LANGS = {"ar", "fa", "he", "ps", "sd", "ug", "ur"}
STATUSES = ("pass", "fix", "missing", "blocker", "not_verified")
DEFAULT_COLOR = "#1a73e8"
HEX_COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")
LANG_CODE = re.compile(r"^[A-Za-z]{2,3}(-[A-Za-z0-9]{2,8})*$")

DEFAULT_LABELS = {
    "summary": "In short",
    "card": "What customers see on Google",
    "scores": "Scores",
    "findings": "What we found",
    "found": "What we saw",
    "impact": "Why it matters",
    "fix": "What we will do",
    "evidence": "Source",
    "competitors": "How you compare",
    "opportunity": "The opportunity",
    "plan": "Recommended plan",
    "core": "Core",
    "upsell": "Recommended add-on",
    "next_30_days": "Next 30 days",
    "needs": "What we need from you",
    "score_label": "Profile score",
    "prepared_by": "Prepared by",
    "status_pass": "Good",
    "status_fix": "Needs work",
    "status_missing": "Missing",
    "status_blocker": "Blocking calls",
    "status_not_verified": "Not checked",
    "business": "Business",
    "rating": "Rating",
    "reviews": "Reviews",
    "category": "Main category",
    "you": "you",
}


class ReportError(ValueError):
    """Raised when the report data is unusable."""


def grade_for(score: int) -> str:
    if score >= 85:
        return "A"
    if score >= 70:
        return "B"
    if score >= 55:
        return "C"
    if score >= 40:
        return "D"
    return "F"


def safe_url(value, allow=("https://",)) -> str:
    if not isinstance(value, str):
        return ""
    value = value.strip()
    return value if value.lower().startswith(tuple(allow)) else ""


def safe_color(value) -> str:
    return value if isinstance(value, str) and HEX_COLOR.match(value) else DEFAULT_COLOR


def safe_status(value) -> str:
    return value if value in STATUSES else "not_verified"


def as_text(value) -> str:
    return "" if value is None else str(value)


def esc(value) -> str:
    return html.escape(as_text(value), quote=True)


def md_cell(value) -> str:
    return as_text(value).replace("|", "\\|").replace("\n", " ")


def normalise(data) -> dict:
    """Validate the input and return a cleaned copy with defaults filled in."""
    if not isinstance(data, dict):
        raise ReportError("report data must be a JSON object")
    business = data.get("business")
    if not isinstance(business, dict) or not as_text(business.get("name")).strip():
        raise ReportError("business.name is required")
    if not as_text(data.get("date")).strip():
        raise ReportError("date is required")
    checks = data.get("checks")
    if not isinstance(checks, list) or not checks:
        raise ReportError("checks must be a non-empty list")

    clean_checks = []
    for i, check in enumerate(checks):
        if not isinstance(check, dict) or not as_text(check.get("title")).strip():
            raise ReportError(f"checks[{i}] needs a title")
        max_score = check.get("max", 20)
        score = check.get("score")
        if score is not None and not isinstance(score, (int, float)):
            raise ReportError(f"checks[{i}].score must be a number")
        if not isinstance(max_score, (int, float)) or max_score <= 0:
            raise ReportError(f"checks[{i}].max must be a positive number")
        evidence = []
        for item in check.get("evidence") or []:
            if isinstance(item, dict):
                evidence.append(
                    {
                        "text": as_text(item.get("text")),
                        "source": safe_url(item.get("source")),
                        "date": as_text(item.get("date")),
                    }
                )
        clean_checks.append(
            {
                "title": as_text(check["title"]),
                "score": score,
                "max": max_score,
                "status": safe_status(check.get("status")),
                "found": as_text(check.get("found")),
                "impact": as_text(check.get("impact")),
                "fix": as_text(check.get("fix")),
                "evidence": evidence,
            }
        )

    score = data.get("score")
    if score is None:
        scored = [c for c in clean_checks if c["score"] is not None]
        if scored:
            score = round(
                100 * sum(c["score"] for c in scored) / sum(c["max"] for c in scored)
            )
    if score is not None:
        if not isinstance(score, (int, float)) or not 0 <= score <= 100:
            raise ReportError("score must be a number from 0 to 100")
        score = round(score)
    grade = as_text(data.get("grade")).strip().upper()[:1] or (
        grade_for(score) if score is not None else ""
    )

    lang = as_text(data.get("lang")).strip() or "en"
    if not LANG_CODE.match(lang):
        lang = "en"
    labels = dict(DEFAULT_LABELS)
    for key, value in (data.get("labels") or {}).items():
        if key in labels and isinstance(value, str) and value.strip():
            labels[key] = value

    agency = data.get("agency") if isinstance(data.get("agency"), dict) else {}
    competitors = (
        data.get("competitors") if isinstance(data.get("competitors"), dict) else {}
    )

    return {
        "lang": lang,
        "dir": "rtl" if lang.split("-")[0].lower() in RTL_LANGS else "ltr",
        "title": as_text(data.get("title")) or "Google Business Profile check",
        "date": as_text(data["date"]),
        "business": {
            "name": as_text(business.get("name")),
            "city": as_text(business.get("city")),
            "category": as_text(business.get("category")),
            "gbp_url": safe_url(business.get("gbp_url")),
        },
        "agency": {
            "name": as_text(agency.get("name")),
            "contact": as_text(agency.get("contact")),
            "website": safe_url(agency.get("website")),
            "brand_color": safe_color(agency.get("brand_color")),
            "logo_url": safe_url(agency.get("logo_url")),
            "cta_text": as_text(agency.get("cta_text")),
            "cta_url": safe_url(agency.get("cta_url"), ("https://", "mailto:", "tel:")),
        },
        "score": score,
        "grade": grade,
        "summary": as_text(data.get("summary")),
        "health_card": [
            {
                "label": as_text(b.get("label")),
                "value": as_text(b.get("value")),
                "status": safe_status(b.get("status")),
            }
            for b in (data.get("health_card") or [])
            if isinstance(b, dict)
        ],
        "checks": clean_checks,
        "competitors": {
            "keyword": as_text(competitors.get("keyword")),
            "note": as_text(competitors.get("note")),
            "rows": [r for r in (competitors.get("rows") or []) if isinstance(r, dict)],
        },
        "opportunity": as_text(data.get("opportunity")),
        "plan": [
            {
                "service": as_text(p.get("service")),
                "why": as_text(p.get("why")),
                "type": "core" if p.get("type") == "core" else "upsell",
                "price": as_text(p.get("price")),
            }
            for p in (data.get("plan") or [])
            if isinstance(p, dict) and as_text(p.get("service")).strip()
        ],
        "next_30_days": [
            as_text(x) for x in (data.get("next_30_days") or []) if as_text(x).strip()
        ],
        "needs_from_client": [
            as_text(x)
            for x in (data.get("needs_from_client") or [])
            if as_text(x).strip()
        ],
        "disclaimer": as_text(data.get("disclaimer")),
        "labels": labels,
    }


CSS = """
:root{--brand:%(color)s;--ink:#1f2933;--muted:#5f6b7a;--line:#e3e7ec;--pass:#1e8e3e;--fix:#e37400;--missing:#c5221f;--blocker:#c5221f;--not_verified:#80868b}
*{box-sizing:border-box}body{margin:0;font:15px/1.55 -apple-system,"Segoe UI",Roboto,"Noto Sans","Noto Nastaliq Urdu",Arial,sans-serif;color:var(--ink);background:#f6f8fa}
main{max-width:860px;margin:24px auto;background:#fff;padding:40px;border-radius:12px;box-shadow:0 1px 4px rgba(0,0,0,.08)}
header{display:flex;justify-content:space-between;align-items:center;gap:16px;border-bottom:4px solid var(--brand);padding-bottom:16px}
header img{max-height:48px;max-width:180px}h1{font-size:26px;margin:0}h2{font-size:19px;margin:32px 0 12px;color:var(--brand)}
.sub{color:var(--muted);margin:4px 0 0}.hero{display:flex;gap:28px;align-items:center;margin-top:24px}
.ring{width:132px;height:132px;border-radius:50%%;flex:none;display:grid;place-items:center;background:conic-gradient(var(--brand) calc(var(--p)*1%%),var(--line) 0)}
.ring div{width:104px;height:104px;border-radius:50%%;background:#fff;display:grid;place-items:center;text-align:center}
.ring b{font-size:30px;display:block}.ring span{font-size:12px;color:var(--muted)}
.card{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:10px}
.badge{border:1px solid var(--line);border-radius:10px;padding:10px 12px;border-inline-start:5px solid var(--s)}
.badge small{color:var(--muted);display:block}.chip{display:inline-block;font-size:12px;font-weight:600;padding:1px 8px;border-radius:10px;color:#fff;background:var(--s)}
.check{border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:10px 0}.check h3{margin:0 0 6px;font-size:16px;display:flex;justify-content:space-between;gap:8px}
.check p{margin:4px 0}.check .k{font-weight:600}.ev{font-size:12px;color:var(--muted)}
table{width:100%%;border-collapse:collapse;font-size:14px}th,td{padding:8px;border-bottom:1px solid var(--line);text-align:start}th{color:var(--muted);font-weight:600}
tr.you td{background:#f1f6fe;font-weight:600}.plan li{margin:6px 0}.tag{font-size:12px;color:var(--brand);font-weight:600}
.cta{display:inline-block;margin-top:16px;background:var(--brand);color:#fff;padding:12px 20px;border-radius:8px;text-decoration:none;font-weight:600}
.note{font-size:12px;color:var(--muted)}footer{margin-top:32px;border-top:1px solid var(--line);padding-top:12px;font-size:12px;color:var(--muted)}
a{color:var(--brand)}
@media print{body{background:#fff}main{box-shadow:none;margin:0;max-width:none;padding:0}.check,.badge,tr{break-inside:avoid}.cta{border:1px solid var(--brand)}}
"""


def status_chip(status: str, labels: dict) -> str:
    return f'<span class="chip" style="--s:var(--{status})">{esc(labels["status_" + status])}</span>'


def render_html(r: dict) -> str:
    L = r["labels"]
    a, b = r["agency"], r["business"]
    out = [
        f'<!DOCTYPE html><html lang="{esc(r["lang"])}" dir="{r["dir"]}"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width,initial-scale=1">',
        f"<title>{esc(b['name'])} — {esc(r['title'])}</title>",
        f"<style>{CSS % {'color': a['brand_color']}}</style></head><body><main>",
    ]

    logo = (
        f'<img src="{esc(a["logo_url"])}" alt="{esc(a["name"])}">'
        if a["logo_url"]
        else ""
    )
    agency_line = (
        f'<p class="sub">{esc(L["prepared_by"])} {esc(a["name"])}</p>'
        if a["name"]
        else ""
    )
    place = " · ".join(x for x in (b["category"], b["city"]) if x)
    out.append(
        f'<header><div><h1>{esc(b["name"])}</h1><p class="sub">{esc(r["title"])} · {esc(r["date"])}</p>'
        f"{f'<p class=sub>{esc(place)}</p>' if place else ''}</div><div>{logo}{agency_line}</div></header>"
    )

    hero = []
    if r["score"] is not None:
        hero.append(
            f'<div class="ring" style="--p:{r["score"]}" role="img" aria-label="{esc(L["score_label"])} {r["score"]}/100">'
            f"<div><div><b>{r['score']}</b><span>/100 · {esc(r['grade'])}</span></div></div></div>"
        )
    if r["summary"]:
        hero.append(
            f'<div><h2 style="margin-top:0">{esc(L["summary"])}</h2><p>{esc(r["summary"])}</p></div>'
        )
    if hero:
        out.append(f'<section class="hero">{"".join(hero)}</section>')

    if r["health_card"]:
        out.append(f'<h2>{esc(L["card"])}</h2><div class="card">')
        for badge in r["health_card"]:
            out.append(
                f'<div class="badge" style="--s:var(--{badge["status"]})"><small>{esc(badge["label"])}</small>'
                f"{esc(badge['value'])} {status_chip(badge['status'], L)}</div>"
            )
        out.append("</div>")

    out.append(f"<h2>{esc(L['findings'])}</h2>")
    for c in r["checks"]:
        score = f"{c['score']:g}/{c['max']:g}" if c["score"] is not None else ""
        out.append(
            f'<div class="check"><h3><span>{esc(c["title"])}</span><span>{esc(score)} {status_chip(c["status"], L)}</span></h3>'
        )
        for key in ("found", "impact", "fix"):
            if c[key]:
                out.append(
                    f'<p><span class="k">{esc(L[key])}:</span> {esc(c[key])}</p>'
                )
        for ev in c["evidence"]:
            link = (
                f' <a href="{esc(ev["source"])}" rel="noopener">{esc(ev["source"])}</a>'
                if ev["source"]
                else ""
            )
            out.append(
                f'<p class="ev">{esc(L["evidence"])}: {esc(ev["text"])}{link} {esc(ev["date"])}</p>'
            )
        out.append("</div>")

    comp = r["competitors"]
    if comp["rows"]:
        title = L["competitors"] + (
            f" — “{comp['keyword']}”" if comp["keyword"] else ""
        )
        out.append(
            f"<h2>{esc(title)}</h2><table><tr><th>{esc(L['business'])}</th><th>{esc(L['rating'])}</th>"
            f"<th>{esc(L['reviews'])}</th><th>{esc(L['category'])}</th></tr>"
        )
        for row in comp["rows"]:
            you = row.get("is_client") is True
            name = esc(row.get("name")) + (f" ({esc(L['you'])})" if you else "")
            out.append(
                f"<tr{' class=you' if you else ''}><td>{name}</td><td>{esc(row.get('rating'))}</td>"
                f"<td>{esc(row.get('reviews'))}</td><td>{esc(row.get('primary_category'))}</td></tr>"
            )
        out.append("</table>")
        if comp["note"]:
            out.append(f'<p class="note">{esc(comp["note"])}</p>')

    if r["opportunity"]:
        out.append(f"<h2>{esc(L['opportunity'])}</h2><p>{esc(r['opportunity'])}</p>")

    if r["plan"]:
        out.append(f'<h2>{esc(L["plan"])}</h2><ol class="plan">')
        for p in sorted(r["plan"], key=lambda p: p["type"] != "core"):
            price = f" — {esc(p['price'])}" if p["price"] else ""
            why = f"<br>{esc(p['why'])}" if p["why"] else ""
            out.append(
                f'<li><span class="tag">{esc(L[p["type"]])}</span> <b>{esc(p["service"])}</b>{price}{why}</li>'
            )
        out.append("</ol>")

    for key, items in (
        ("next_30_days", r["next_30_days"]),
        ("needs", r["needs_from_client"]),
    ):
        if items:
            out.append(
                f"<h2>{esc(L[key])}</h2><ul>"
                + "".join(f"<li>{esc(i)}</li>" for i in items)
                + "</ul>"
            )

    if a["cta_text"] and a["cta_url"]:
        out.append(
            f'<p><a class="cta" href="{esc(a["cta_url"])}">{esc(a["cta_text"])}</a></p>'
        )

    foot = [x for x in (a["name"], a["contact"]) if x]
    if a["website"]:
        foot.append(f'<a href="{esc(a["website"])}">{esc(a["website"])}</a>')
    out.append(
        "<footer>"
        + (f"<p>{esc(r['disclaimer'])}</p>" if r["disclaimer"] else "")
        + (
            "<p>"
            + " · ".join(f if f.startswith("<a ") else esc(f) for f in foot)
            + "</p>"
            if foot
            else ""
        )
        + "</footer></main></body></html>"
    )
    return "\n".join(out)


def render_md(r: dict) -> str:
    L = r["labels"]
    a, b = r["agency"], r["business"]
    lines = [
        f"# {b['name']} — {r['title']}",
        f"{r['date']}" + (f" · {L['prepared_by']} {a['name']}" if a["name"] else ""),
        "",
    ]
    if r["score"] is not None:
        lines += [f"**{L['score_label']}: {r['score']}/100 ({r['grade']})**", ""]
    if r["summary"]:
        lines += [f"## {L['summary']}", r["summary"], ""]
    if r["health_card"]:
        lines += [f"## {L['card']}", "", "| | | |", "|---|---|---|"]
        lines += [
            f"| {md_cell(x['label'])} | {md_cell(x['value'])} | {L['status_' + x['status']]} |"
            for x in r["health_card"]
        ]
        lines.append("")
    lines += [f"## {L['findings']}", ""]
    for c in r["checks"]:
        score = f" — {c['score']:g}/{c['max']:g}" if c["score"] is not None else ""
        lines.append(f"### {c['title']}{score} ({L['status_' + c['status']]})")
        for key in ("found", "impact", "fix"):
            if c[key]:
                lines.append(f"- **{L[key]}:** {c[key]}")
        for ev in c["evidence"]:
            lines.append(
                f"- {L['evidence']}: {ev['text']} {ev['source']} {ev['date']}".rstrip()
            )
        lines.append("")
    comp = r["competitors"]
    if comp["rows"]:
        lines += [
            f"## {L['competitors']}"
            + (f' — "{comp["keyword"]}"' if comp["keyword"] else ""),
            "",
            f"| {L['business']} | {L['rating']} | {L['reviews']} | {L['category']} |",
            "|---|---|---|---|",
        ]
        for row in comp["rows"]:
            name = md_cell(row.get("name")) + (
                f" ({L['you']})" if row.get("is_client") is True else ""
            )
            lines.append(
                f"| {name} | {md_cell(row.get('rating'))} | {md_cell(row.get('reviews'))} | {md_cell(row.get('primary_category'))} |"
            )
        if comp["note"]:
            lines += ["", f"_{comp['note']}_"]
        lines.append("")
    if r["opportunity"]:
        lines += [f"## {L['opportunity']}", r["opportunity"], ""]
    if r["plan"]:
        lines += [f"## {L['plan']}", ""]
        for i, p in enumerate(sorted(r["plan"], key=lambda p: p["type"] != "core"), 1):
            price = f" — {p['price']}" if p["price"] else ""
            why = f": {p['why']}" if p["why"] else ""
            lines.append(f"{i}. **{p['service']}** ({L[p['type']]}){price}{why}")
        lines.append("")
    for key, items in (
        ("next_30_days", r["next_30_days"]),
        ("needs", r["needs_from_client"]),
    ):
        if items:
            lines += [f"## {L[key]}", *[f"- {i}" for i in items], ""]
    if a["cta_text"] and a["cta_url"]:
        lines += [f"[{a['cta_text']}]({a['cta_url']})", ""]
    if r["disclaimer"]:
        lines += ["---", f"_{r['disclaimer']}_"]
    foot = " · ".join(x for x in (a["name"], a["contact"], a["website"]) if x)
    if foot:
        lines.append(foot)
    return "\n".join(lines).rstrip() + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Render a Pinwright pitch report.")
    parser.add_argument("data", type=Path, help="report data JSON")
    parser.add_argument("output", type=Path, help="output .html or .md file")
    parser.add_argument(
        "--md",
        action="store_true",
        help="also write a Markdown copy next to the HTML file",
    )
    args = parser.parse_args(argv)
    try:
        report = normalise(json.loads(args.data.read_text(encoding="utf-8")))
    except (OSError, json.JSONDecodeError, ReportError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    written = []
    try:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        if args.output.suffix.lower() == ".md":
            args.output.write_text(render_md(report), encoding="utf-8")
            written.append(args.output)
        else:
            args.output.write_text(render_html(report), encoding="utf-8")
            written.append(args.output)
            if args.md:
                md_path = args.output.with_suffix(".md")
                md_path.write_text(render_md(report), encoding="utf-8")
                written.append(md_path)
    except OSError as exc:
        print(f"error: cannot write {args.output}: {exc}", file=sys.stderr)
        return 1
    for path in written:
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
