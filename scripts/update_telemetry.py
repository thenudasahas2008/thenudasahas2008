"""Fetch live GitHub telemetry for thenudasahas2008 and generate
Stealth Carbon & Tactical Crimson DFIR telemetry SVGs:
  - assets/forensic-telemetry.svg  (5-Metric Ribbon + 12-Month Pulse + Stack Footprint)
  - assets/evidence-timeline.svg   (Vertical Chain-of-Custody Public Event Timeline)

Uses Python standard library only (zero external dependencies).
"""

from __future__ import annotations

import json
import os
import urllib.request
from collections import OrderedDict
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path
from typing import Any

USERNAME = os.environ.get("GH_USERNAME", "thenudasahas2008")
TOKEN = os.environ.get("GH_STATS_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

TZ_SL = timezone(timedelta(hours=5, minutes=30))

# Stealth Carbon & Tactical Crimson Palette
CARBON_VOID = "#07080A"
CARBON_BASE = "#0B0C10"
CARBON_PANEL = "#101217"
CARBON_ELEV = "#151820"
RULE = "#22252E"
RULE_LIGHT = "#2E323F"
RULE_DIM = "#181B22"

TXT_WHITE = "#FAFAFA"
TXT_SILVER = "#D4D4D8"
TXT_MUTED = "#71717A"
TXT_DIM = "#52525B"

CRIMSON = "#E11D48"
CRIMSON_BRIGHT = "#F43F5E"
CRIMSON_DIM = "#260B13"
CRIMSON_BORDER = "#5C1628"

SECURITY_REPOS = {
    "sentinel-log",
    "promptsentry",
    "packet-sentry-ids",
    "mal-triage-sandbox",
    "api-shield-waf",
    "recon-nexus",
    "vault-guard-secrets",
    "canary-vault",
    "cloud-posture-audit",
    "threat-lens-cve",
    "password-strength-checker",
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace"


def _request_json(url: str, payload: dict[str, Any] | None = None) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-dfir-telemetry",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"

    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_graphql_profile() -> dict[str, Any]:
    query = """
    query($login: String!) {
      user(login: $login) {
        followers { totalCount }
        repositories(first: 40, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, orderBy: {field: PUSHED_AT, direction: DESC}) {
          totalCount
          nodes {
            name
            stargazerCount
            forkCount
            primaryLanguage { name }
            defaultBranchRef {
              target {
                ... on Commit {
                  history(first: 40) {
                    totalCount
                    nodes { committedDate }
                  }
                }
              }
            }
          }
        }
        contributionsCollection {
          totalCommitContributions
          restrictedContributionsCount
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                contributionCount
                date
              }
            }
          }
        }
      }
    }
    """
    res = _request_json(
        "https://api.github.com/graphql",
        {"query": query, "variables": {"login": USERNAME}},
    )
    if "errors" in res:
        raise RuntimeError(f"GraphQL error: {res['errors']}")
    return res["data"]["user"]


def fetch_public_events() -> list[dict[str, Any]]:
    try:
        return _request_json(
            f"https://api.github.com/users/{USERNAME}/events/public?per_page=40"
        )
    except Exception:
        return []


def compute_stats(days: list[dict[str, Any]]) -> dict[str, Any]:
    active_days = sum(1 for d in days if d["contributionCount"] > 0)
    peak_day = max((d["contributionCount"] for d in days), default=0)

    best_len = 0
    run_len = 0
    for d in days:
        if d["contributionCount"] > 0:
            run_len += 1
            best_len = max(best_len, run_len)
        else:
            run_len = 0

    cur_len = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx]["contributionCount"] == 0:
        idx -= 1
    while idx >= 0 and days[idx]["contributionCount"] > 0:
        cur_len += 1
        idx -= 1

    # Aggregate last 12 months cleanly in chronological order
    monthly: OrderedDict[str, int] = OrderedDict()
    for d in days:
        ym = d["date"][:7]  # YYYY-MM
        monthly[ym] = monthly.get(ym, 0) + d["contributionCount"]
    last_12 = list(monthly.items())[-12:]

    return {
        "active_days": active_days,
        "peak_day": peak_day,
        "current_streak": cur_len,
        "longest_streak": best_len,
        "monthly": last_12,
    }


def build_forensic_telemetry(
    user: dict[str, Any],
    stats: dict[str, Any],
    now: datetime,
) -> str:
    cc = user["contributionsCollection"]
    cal_total = cc["contributionCalendar"]["totalContributions"]
    repos = user["repositories"]["nodes"]
    pub_count = user["repositories"]["totalCount"]
    sec_count = sum(1 for r in repos if r["name"].lower() in SECURITY_REPOS)

    hourly = [0] * 24
    lang_repo_counts: dict[str, int] = {}
    total_commits_sampled = 0

    for r in repos:
        if r["name"].lower() == USERNAME.lower():
            continue
        pl = r.get("primaryLanguage")
        if pl and pl.get("name"):
            ln = pl["name"]
            lang_repo_counts[ln] = lang_repo_counts.get(ln, 0) + 1
        ref = r.get("defaultBranchRef")
        if ref and ref.get("target") and ref["target"].get("history"):
            nodes = ref["target"]["history"].get("nodes") or []
            for c in nodes:
                dt = datetime.strptime(c["committedDate"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
                hourly[dt.astimezone(TZ_SL).hour] += 1
                total_commits_sampled += 1

    best_win = max(range(19), key=lambda s: sum(hourly[s : s + 6]))
    peak_window_str = f"{best_win:02d}:00 - {best_win + 5:02d}:59 IST"

    # Top 5-column Editorial Metric Ribbon
    ribbon = [
        ("ANNUAL ACTIVITY", f"{cal_total:,}", "12-month contributions", True),
        ("PUBLIC REPOS", f"{pub_count}", f"{sec_count} security tools", False),
        ("CURRENT STREAK", f"{stats['current_streak']}d", f"best: {stats['longest_streak']}d", False),
        ("COMMIT VELOCITY", f"{total_commits_sampled}+", "recent commits tracked", False),
        ("PEAK OUTPUT", f"{stats['peak_day']}", f"{stats['active_days']} active days", False),
    ]

    ribbon_svg = []
    col_w = 182.4  # 5 * 182.4 = 912 (from x=24 to x=936)
    for i, (lbl, val, sub, is_hi) in enumerate(ribbon):
        rx = 24 + i * col_w
        if i > 0:
            ribbon_svg.append(
                f'  <line x1="{rx:.1f}" y1="54" x2="{rx:.1f}" y2="112" stroke="{RULE}" stroke-width="1" />'
            )
        ribbon_svg.append(
            f'  <text x="{rx + 14:.1f}" y="66" class="mono" font-size="9" fill="{TXT_DIM}" letter-spacing="1">{escape(lbl)}</text>\n'
            f'  <text x="{rx + 14:.1f}" y="94" class="sans" font-size="25" font-weight="800" fill="{CRIMSON_BRIGHT if is_hi else TXT_WHITE}">{escape(val)}</text>\n'
            f'  <text x="{rx + 14:.1f}" y="110" class="mono" font-size="9.5" fill="{TXT_MUTED}">{escape(sub)}</text>'
        )

    # Left Bottom: 12-Month Contribution Pulse Histogram (x=24..582, y=132..314)
    monthly = stats["monthly"]
    max_m = max((cnt for _, cnt in monthly), default=1) or 1
    bar_area_x = 50.0
    bar_area_w = 512.0
    bar_base_y = 284.0
    bar_max_h = 104.0
    slot_w = bar_area_w / max(len(monthly), 1)
    bar_w = min(28.0, slot_w * 0.56)

    bars_svg = []
    for i, (ym, cnt) in enumerate(monthly):
        dt = datetime.strptime(ym + "-01", "%Y-%m-%d")
        mlbl = dt.strftime("%b")
        cx = bar_area_x + (i + 0.5) * slot_w
        bx = cx - bar_w / 2.0
        bh = max(4.0, (cnt / max_m) * bar_max_h) if cnt > 0 else 4.0
        by = bar_base_y - bh
        is_peak = cnt == max_m and cnt > 0

        if is_peak:
            fill = "url(#crimBar)"
            stroke = CRIMSON_BRIGHT
            flt = ' filter="url(#cGlow)"'
        elif cnt > 0:
            fill = "#2C303A"
            stroke = "#3F4452"
            flt = ""
        else:
            fill = "#14161D"
            stroke = "#1D202A"
            flt = ""

        bars_svg.append(
            f'  <rect x="{bx:.1f}" y="{by:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="0.9"{flt} />\n'
            f'  <text x="{cx:.1f}" y="299" text-anchor="middle" class="mono" font-size="9.5" fill="{TXT_WHITE if is_peak else TXT_MUTED}">{mlbl}</text>'
        )
        if cnt > 0:
            bars_svg.append(
                f'  <text x="{cx:.1f}" y="{by - 6:.1f}" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{CRIMSON_BRIGHT if is_peak else TXT_SILVER}">{cnt}</text>'
            )

    # Right Bottom: Stack Footprint & Operational Window (x=598..936, y=132..314)
    tot_lang_repos = sum(lang_repo_counts.values()) or 1
    ranked_langs = sorted(lang_repo_counts.items(), key=lambda kv: kv[1], reverse=True)[:4]
    lang_colors = [CRIMSON_BRIGHT, "#A1A1AA", "#52525B", "#3F3F46"]

    stack_svg = []
    sy = 176
    for i, (lname, count) in enumerate(ranked_langs):
        pct = (count / tot_lang_repos) * 100.0
        bar_len = max(6.0, (pct / 100.0) * 194.0)
        col = lang_colors[i % len(lang_colors)]
        stack_svg.append(
            f'  <text x="614" y="{sy}" class="mono" font-size="11" fill="{TXT_WHITE if i == 0 else TXT_SILVER}">{escape(lname)}</text>\n'
            f'  <rect x="698" y="{sy - 8}" width="194" height="6" rx="3" fill="{RULE_DIM}" />\n'
            f'  <rect x="698" y="{sy - 8}" width="{bar_len:.1f}" height="6" rx="3" fill="{col}" />\n'
            f'  <text x="920" y="{sy}" text-anchor="end" class="mono" font-size="10" fill="{CRIMSON_BRIGHT if i == 0 else TXT_MUTED}">{pct:.0f}%</text>'
        )
        sy += 24

    synced = now.astimezone(TZ_SL).strftime("%Y-%m-%d %H:%M IST")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 334" width="960" height="334" role="img" aria-label="Forensic GitHub Telemetry Ledger">
  <defs>
    <linearGradient id="tBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0D0F14" />
      <stop offset="100%" stop-color="#08090C" />
    </linearGradient>
    <linearGradient id="crimBar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{CRIMSON_BRIGHT}" />
      <stop offset="100%" stop-color="#9F1239" />
    </linearGradient>
    <filter id="cGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.4" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .pulse {{ animation: p 2.4s ease-in-out infinite; }}
      @keyframes p {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.3; }}
      }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="333" rx="12" fill="url(#tBg)" stroke="{RULE}" stroke-width="1" />

  <!-- Header -->
  <rect x="24" y="16" width="4" height="14" rx="1" fill="{CRIMSON}" />
  <text x="36" y="27" class="mono" font-size="11" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.2">FORENSIC TELEMETRY LEDGER  //  LIVE GITHUB METRICS</text>
  <circle class="pulse" cx="772" cy="23" r="3" fill="{CRIMSON_BRIGHT}" />
  <text x="936" y="27" text-anchor="end" class="mono" font-size="10" fill="{TXT_MUTED}">SYNC {synced}</text>

  <!-- 5-Metric Editorial Ribbon -->
  <rect x="24" y="44" width="912" height="76" rx="8" fill="{CARBON_PANEL}" stroke="{RULE}" stroke-width="1" />
{chr(10).join(ribbon_svg)}

  <!-- Left Panel: 12-Month Contribution Pulse Histogram -->
  <rect x="24" y="134" width="558" height="180" rx="8" fill="{CARBON_PANEL}" stroke="{RULE}" stroke-width="1" />
  <text x="40" y="154" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT}" letter-spacing="0.9">MONTHLY CONTRIBUTION PULSE (12M)</text>
  <text x="566" y="154" text-anchor="end" class="mono" font-size="9.5" fill="{TXT_MUTED}">PEAK MONTH: {max_m}</text>

  <line x1="40" y1="180" x2="566" y2="180" stroke="{RULE_DIM}" stroke-width="1" stroke-dasharray="3 4" />
  <line x1="40" y1="232" x2="566" y2="232" stroke="{RULE_DIM}" stroke-width="1" stroke-dasharray="3 4" />
  <line x1="40" y1="284" x2="566" y2="284" stroke="{RULE}" stroke-width="1" />
{chr(10).join(bars_svg)}

  <!-- Right Panel: Repository Stack Footprint & Peak Window -->
  <rect x="598" y="134" width="338" height="180" rx="8" fill="{CARBON_PANEL}" stroke="{RULE}" stroke-width="1" />
  <text x="614" y="154" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT}" letter-spacing="0.9">PRIMARY REPO FOOTPRINT</text>
  <text x="920" y="154" text-anchor="end" class="mono" font-size="9.5" fill="{TXT_MUTED}">{tot_lang_repos} CODED REPOS</text>
{chr(10).join(stack_svg)}

  <!-- Operational Peak Window Footer Strip -->
  <line x1="614" y1="258" x2="920" y2="258" stroke="{RULE}" stroke-width="1" />
  <text x="614" y="278" class="mono" font-size="9" fill="{TXT_DIM}" letter-spacing="1">PEAK CODING WINDOW</text>
  <text x="614" y="297" class="mono" font-size="12" font-weight="700" fill="{TXT_WHITE}">{escape(peak_window_str)}</text>
  <text x="920" y="297" text-anchor="end" class="mono" font-size="10" fill="{CRIMSON_BRIGHT}">VERIFIED</text>
</svg>
'''


def truncate(text: str, limit: int) -> str:
    text = text.replace("\u2014", "-").replace("\u2013", "-")
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    return text[: limit - 3].rstrip() + "..."


def format_relative_time(iso_str: str, now: datetime) -> str:
    dt = datetime.strptime(iso_str, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    delta = max(0, int((now - dt).total_seconds()))
    if delta < 60:
        return f"{delta}s ago"
    if delta < 3600:
        return f"{delta // 60}m ago"
    if delta < 86400:
        return f"{delta // 3600}h ago"
    days = delta // 86400
    if days < 30:
        return f"{days}d ago"
    return dt.strftime("%Y-%m-%d")


def _summarize_event(ev: dict[str, Any]) -> tuple[str, str, str] | None:
    etype = ev.get("type", "")
    repo_full = ev.get("repo", {}).get("name", "")
    repo = repo_full.split("/")[-1] if "/" in repo_full else repo_full
    payload = ev.get("payload") or {}

    if etype == "PushEvent":
        commits = payload.get("commits") or []
        branch = (payload.get("ref") or "").replace("refs/heads/", "") or "main"
        if commits:
            msg = commits[-1].get("message", "").splitlines()[0]
            if "auto-update live github telemetry" in msg.lower():
                return None
            detail = f"[{branch}] {msg}"
        else:
            size = payload.get("size") or 1
            detail = f"Pushed {size} commit(s) to {branch}"
        return "PUSH", repo, detail

    if etype == "ReleaseEvent":
        rel = payload.get("release") or {}
        name = rel.get("name") or rel.get("tag_name") or "release"
        return "RELEASE", repo, f"Published release {name}"

    if etype == "CreateEvent":
        ref_type = payload.get("ref_type") or "ref"
        ref = payload.get("ref") or repo
        return "CREATE", repo, f"Created {ref_type} {ref}"

    if etype == "PullRequestEvent":
        action = payload.get("action") or "updated"
        pr = payload.get("pull_request") or {}
        title = pr.get("title") or "pull request"
        return "PR", repo, f"{action.capitalize()} PR: {title}"

    if etype == "IssuesEvent":
        action = payload.get("action") or "updated"
        issue = payload.get("issue") or {}
        title = issue.get("title") or "issue"
        return "ISSUE", repo, f"{action.capitalize()} issue: {title}"

    if etype == "WatchEvent":
        return "STAR", repo_full, "Starred repository"

    if etype == "ForkEvent":
        return "FORK", repo_full, "Forked repository"

    return None


def build_evidence_timeline(events: list[dict[str, Any]], now: datetime) -> str:
    rows: list[tuple[str, str, str, str]] = []
    seen: set[tuple[str, str, str]] = set()

    for ev in sorted(events, key=lambda e: e.get("created_at", ""), reverse=True):
        parsed = _summarize_event(ev)
        if not parsed:
            continue
        tag, repo, detail = parsed
        key = (tag, repo, detail)
        if key in seen:
            continue
        seen.add(key)
        rows.append((format_relative_time(ev["created_at"], now), tag, repo, detail))
        if len(rows) >= 6:
            break

    if not rows:
        rows = [("live", "SYSTEM", USERNAME, "Chain-of-custody feed online - awaiting next public event")]

    items_svg = []
    y = 74
    for idx, (when, tag, repo, detail) in enumerate(rows):
        is_latest = idx == 0
        node_fill = CRIMSON_BRIGHT if is_latest else CARBON_ELEV
        node_stroke = CRIMSON_BRIGHT if is_latest else RULE_LIGHT
        flt = ' filter="url(#tGlow)"' if is_latest else ""

        pill_bg = CRIMSON_DIM if is_latest or tag == "RELEASE" else CARBON_VOID
        pill_brd = CRIMSON_BORDER if is_latest or tag == "RELEASE" else RULE
        pill_fg = CRIMSON_BRIGHT if is_latest or tag == "RELEASE" else TXT_SILVER

        items_svg.append(
            f'  <text x="98" y="{y + 3}" text-anchor="end" class="mono" font-size="10.5" fill="{TXT_SILVER if is_latest else TXT_MUTED}">{escape(when)}</text>\n'
            f'  <circle cx="118" cy="{y}" r="{4.5 if is_latest else 3.5}" fill="{node_fill}" stroke="{node_stroke}" stroke-width="1.5"{flt} />\n'
            f'  <rect x="138" y="{y - 13}" width="798" height="27" rx="6" fill="{CARBON_PANEL if idx % 2 == 0 else CARBON_VOID}" stroke="{RULE_DIM}" stroke-width="1" />\n'
            f'  <rect x="148" y="{y - 8.5}" width="64" height="18" rx="4" fill="{pill_bg}" stroke="{pill_brd}" stroke-width="1" />\n'
            f'  <text x="180" y="{y + 3.5}" text-anchor="middle" class="mono" font-size="9" font-weight="700" fill="{pill_fg}">{escape(tag)}</text>\n'
            f'  <text x="224" y="{y + 4}" class="mono" font-size="11.5" font-weight="700" fill="{TXT_WHITE}">{escape(truncate(repo, 25))}</text>\n'
            f'  <text x="424" y="{y + 4}" class="mono" font-size="11" fill="{TXT_SILVER}">{escape(truncate(detail, 64))}</text>'
        )
        y += 33

    spine_end = 74 + (len(rows) - 1) * 33
    height = max(268, spine_end + 32)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {height}" width="960" height="{height}" role="img" aria-label="Chain of Custody Live GitHub Event Timeline">
  <defs>
    <linearGradient id="evBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0D0F14" />
      <stop offset="100%" stop-color="#08090C" />
    </linearGradient>
    <filter id="tGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2.4" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .pulse {{ animation: p 2.2s ease-in-out infinite; }}
      @keyframes p {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.3; }}
      }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="{height - 1}" rx="12" fill="url(#evBg)" stroke="{RULE}" stroke-width="1" />

  <!-- Header -->
  <rect x="24" y="16" width="4" height="14" rx="1" fill="{CRIMSON}" />
  <text x="36" y="27" class="mono" font-size="11" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.2">CHAIN-OF-CUSTODY TIMELINE  //  RECENT PUBLIC ACTIVITY</text>
  <circle class="pulse" cx="876" cy="23" r="3" fill="{CRIMSON_BRIGHT}" filter="url(#tGlow)" />
  <text x="936" y="27" text-anchor="end" class="mono" font-size="10" font-weight="600" fill="{CRIMSON_BRIGHT}">LIVE LOG</text>

  <line x1="24" y1="42" x2="936" y2="42" stroke="{RULE_DIM}" stroke-width="1" />

  <!-- Vertical Timeline Spine -->
  <line x1="118" y1="68" x2="118" y2="{spine_end}" stroke="{RULE_LIGHT}" stroke-width="1.4" />

{chr(10).join(items_svg)}
</svg>
'''


def main() -> None:
    now = datetime.now(timezone.utc)
    user = fetch_graphql_profile()
    events = fetch_public_events()

    cal = user["contributionsCollection"]["contributionCalendar"]
    all_days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    stats = compute_stats(all_days)

    outputs = {
        "forensic-telemetry.svg": build_forensic_telemetry(user, stats, now),
        "evidence-timeline.svg": build_evidence_timeline(events, now),
    }

    for fname, content in outputs.items():
        (ASSETS_DIR / fname).write_text(content, encoding="utf-8")
        print(f"Generated assets/{fname} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
