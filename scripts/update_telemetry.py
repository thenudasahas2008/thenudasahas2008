"""Fetch live GitHub telemetry for thenudasahas2008 and generate
monochrome obsidian-and-emerald cybersecurity SVG panels:
  - assets/telemetry-overview.svg
  - assets/contrib-heatmap.svg
  - assets/live-audit-log.svg

Uses Python standard library only (no external packages required).
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from typing import Any

USERNAME = os.environ.get("GH_USERNAME", "thenudasahas2008")
TOKEN = os.environ.get("GH_STATS_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# Unified Obsidian & Tactical Emerald palette
BG_BASE = "#090D12"
BG_PANEL = "#0E141C"
BG_ELEVATED = "#121A24"
BORDER = "#1D2836"
BORDER_SUBTLE = "#16202C"
TEXT_PRIMARY = "#E6EDF3"
TEXT_SECONDARY = "#94A3B8"
TEXT_MUTED = "#64748B"
ACCENT = "#10B981"
ACCENT_BRIGHT = "#34D399"
ACCENT_DIM = "#0B2E24"
ACCENT_BORDER = "#164E3D"

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace"

# Monochrome emerald-to-slate tonal scale for language breakdown
LANG_TONES = ["#10B981", "#34D399", "#64748B", "#475569", "#334155"]


def _request_json(url: str, payload: dict[str, Any] | None = None) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-telemetry",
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
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
          totalCount
          nodes {
            name
            stargazerCount
            forkCount
            languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
              edges {
                size
                node { name }
              }
            }
          }
        }
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
          totalRepositoryContributions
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


def compute_streaks(days: list[dict[str, Any]]) -> tuple[int, int, int, int]:
    """Return (current_streak, longest_streak, active_days, peak_day)."""
    active_days = sum(1 for d in days if d["contributionCount"] > 0)
    peak_day = max((d["contributionCount"] for d in days), default=0)

    longest = 0
    running = 0
    for d in days:
        if d["contributionCount"] > 0:
            running += 1
            if running > longest:
                longest = running
        else:
            running = 0

    # Current streak: allow today to have 0 commits if yesterday had > 0
    current = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx]["contributionCount"] == 0:
        idx -= 1
    while idx >= 0 and days[idx]["contributionCount"] > 0:
        current += 1
        idx -= 1

    return current, longest, active_days, peak_day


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


def build_telemetry_overview(
    user: dict[str, Any],
    current_streak: int,
    longest_streak: int,
    active_days: int,
    now: datetime,
) -> str:
    cc = user["contributionsCollection"]
    cal_total = cc["contributionCalendar"]["totalContributions"]
    repos = user["repositories"]["nodes"]
    public_repo_count = user["repositories"]["totalCount"]
    total_stars = sum(r["stargazerCount"] for r in repos)
    total_forks = sum(r["forkCount"] for r in repos)
    followers = user["followers"]["totalCount"]
    commits = cc["totalCommitContributions"] + cc["restrictedContributionsCount"]

    # Aggregate language bytes across public non-fork repos (excluding profile meta repo)
    lang_bytes: dict[str, int] = {}
    for r in repos:
        if r["name"].lower() == USERNAME.lower():
            continue
        for edge in r["languages"]["edges"]:
            lname = edge["node"]["name"]
            lang_bytes[lname] = lang_bytes.get(lname, 0) + edge["size"]

    total_bytes = sum(lang_bytes.values()) or 1
    top_langs = sorted(lang_bytes.items(), key=lambda x: x[1], reverse=True)[:5]

    kpis = [
        ("CONTRIBUTIONS (1Y)", f"{cal_total:,}", f"{active_days} active days"),
        ("PUBLIC REPOSITORIES", f"{public_repo_count}", f"{total_stars} stars  •  {total_forks} forks"),
        ("COMMIT STREAK", f"{current_streak}d", f"best streak: {longest_streak}d"),
        ("COMMITS & NETWORK", f"{commits:,}", f"{followers} followers"),
    ]

    kpi_svg = []
    kx = 24
    kw = 218
    for idx, (label, value, sub) in enumerate(kpis):
        accent_val = ACCENT_BRIGHT if idx == 0 else TEXT_PRIMARY
        kpi_svg.append(
            f'''  <rect x="{kx}" y="46" width="{kw}" height="82" rx="8" fill="{BG_PANEL}" stroke="{BORDER}" stroke-width="1" />
  <rect x="{kx}" y="58" width="3" height="24" rx="1.5" fill="{ACCENT}" />
  <text x="{kx + 14}" y="66" class="mono" font-size="10" fill="{TEXT_MUTED}" letter-spacing="0.9">{escape(label)}</text>
  <text x="{kx + 14}" y="97" class="sans" font-size="26" font-weight="700" fill="{accent_val}">{escape(value)}</text>
  <text x="{kx + 14}" y="117" class="mono" font-size="10.5" fill="{TEXT_SECONDARY}">{escape(sub)}</text>'''
        )
        kx += kw + 14

    # Language bar geometry (width 912 from x=24 to x=936)
    bar_x = 24.0
    bar_w = 912.0
    bar_segments = []
    legend_items = []
    top_total = sum(sz for _, sz in top_langs) or 1

    lx = 24.0
    for idx, (lname, sz) in enumerate(top_langs):
        pct = (sz / total_bytes) * 100.0
        seg_w = (sz / top_total) * bar_w
        color = LANG_TONES[idx % len(LANG_TONES)]
        bar_segments.append(
            f'    <rect x="{bar_x:.2f}" y="160" width="{max(seg_w, 2.0):.2f}" height="10" fill="{color}" />'
        )
        bar_x += seg_w

        legend_items.append(
            f'  <rect x="{lx:.0f}" y="182" width="9" height="9" rx="2" fill="{color}" />'
            f'<text x="{lx + 15:.0f}" y="190" class="mono" font-size="11" fill="{TEXT_PRIMARY}">{escape(lname)}</text>'
            f'<text x="{lx + 15 + len(lname) * 6.9 + 6:.0f}" y="190" class="mono" font-size="11" fill="{TEXT_MUTED}">{pct:.1f}%</text>'
        )
        lx += len(lname) * 6.9 + 76

    synced = now.strftime("%Y-%m-%d %H:%M UTC")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 214" width="960" height="214" role="img" aria-label="GitHub Telemetry Overview">
  <defs>
    <clipPath id="langBarClip">
      <rect x="24" y="160" width="912" height="10" rx="5" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="213" rx="12" fill="{BG_BASE}" stroke="{BORDER}" stroke-width="1" />

  <text x="24" y="29" class="mono" font-size="11" fill="{TEXT_MUTED}" letter-spacing="1.2">TELEMETRY OVERVIEW  //  {escape(USERNAME.upper())}</text>
  <text x="936" y="29" text-anchor="end" class="mono" font-size="10.5" fill="{ACCENT}">SYNCED: {synced}</text>

{chr(10).join(kpi_svg)}

  <!-- Language Distribution Header -->
  <text x="24" y="151" class="mono" font-size="10" fill="{TEXT_MUTED}" letter-spacing="1">PUBLIC REPOSITORY LANGUAGE DISTRIBUTION (TOP 5)</text>
  <g clip-path="url(#langBarClip)">
    <rect x="24" y="160" width="912" height="10" fill="{BG_ELEVATED}" />
{chr(10).join(bar_segments)}
  </g>

  <!-- Language Legend -->
{chr(10).join(legend_items)}
</svg>
'''


def build_contrib_heatmap(
    weeks: list[dict[str, Any]],
    total_contribs: int,
    active_days: int,
    peak_day: int,
    current_streak: int,
    longest_streak: int,
) -> str:
    # Keep last 52 weeks cleanly centered
    weeks = weeks[-52:]
    cell = 13
    gap = 3.5
    step = cell + gap  # 16.5
    grid_x = 56.0
    grid_y = 62.0

    # Dynamic quartile thresholds for clean emerald intensity scaling
    non_zero = sorted(
        d["contributionCount"]
        for w in weeks
        for d in w["contributionDays"]
        if d["contributionCount"] > 0
    )
    if non_zero:
        q1 = max(1, non_zero[len(non_zero) // 4])
        q2 = max(q1 + 1, non_zero[len(non_zero) // 2])
        q3 = max(q2 + 1, non_zero[(3 * len(non_zero)) // 4])
    else:
        q1, q2, q3 = 1, 3, 6

    def heat_fill(c: int) -> tuple[str, str]:
        if c <= 0:
            return "#111822", "#182330"
        if c <= q1:
            return "#0B3D2E", "#0F513D"
        if c <= q2:
            return "#0F6D50", "#148260"
        if c <= q3:
            return "#10B981", "#10B981"
        return "#34D399", "#34D399"

    cells_svg = []
    months_svg = []
    last_month = ""

    for w_idx, week in enumerate(weeks):
        x = grid_x + w_idx * step
        days = week["contributionDays"]
        if days:
            dt = datetime.strptime(days[0]["date"], "%Y-%m-%d")
            m_label = dt.strftime("%b")
            if m_label != last_month and (w_idx == 0 or w_idx < len(weeks) - 1):
                months_svg.append(
                    f'  <text x="{x:.1f}" y="52" class="mono" font-size="10" fill="{TEXT_MUTED}">{m_label}</text>'
                )
                last_month = m_label

        for d_idx, day in enumerate(days):
            y = grid_y + d_idx * step
            fill, stroke = heat_fill(day["contributionCount"])
            cells_svg.append(
                f'  <rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{fill}" stroke="{stroke}" stroke-width="0.7" />'
            )

    day_labels = [(1, "Mon"), (3, "Wed"), (5, "Fri")]
    day_svg = [
        f'  <text x="24" y="{grid_y + idx * step + 10.5:.1f}" class="mono" font-size="10" fill="{TEXT_MUTED}">{lbl}</text>'
        for idx, lbl in day_labels
    ]

    legend_colors = ["#111822", "#0B3D2E", "#0F6D50", "#10B981", "#34D399"]
    legend_svg = [
        f'  <text x="794" y="201" class="mono" font-size="10" fill="{TEXT_MUTED}">LESS</text>'
    ]
    for i, col in enumerate(legend_colors):
        legend_svg.append(
            f'  <rect x="{826 + i * 15}" y="191" width="11" height="11" rx="2" fill="{col}" stroke="#1C2736" stroke-width="0.6" />'
        )
    legend_svg.append(
        f'  <text x="907" y="201" class="mono" font-size="10" fill="{TEXT_MUTED}">MORE</text>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 218" width="960" height="218" role="img" aria-label="52-Week Contribution Activity Matrix">
  <defs>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="217" rx="12" fill="{BG_BASE}" stroke="{BORDER}" stroke-width="1" />

  <text x="24" y="29" class="mono" font-size="11" fill="{TEXT_MUTED}" letter-spacing="1.2">52-WEEK ACTIVITY MATRIX  //  CONTRIBUTION HEATMAP</text>
  <text x="936" y="29" text-anchor="end" class="mono" font-size="11" fill="{ACCENT_BRIGHT}">{total_contribs:,} CONTRIBUTIONS</text>

  <!-- Month & Weekday Labels -->
{chr(10).join(months_svg)}
{chr(10).join(day_svg)}

  <!-- Heatmap Matrix -->
{chr(10).join(cells_svg)}

  <!-- Footer Metrics & Legend -->
  <line x1="24" y1="181" x2="936" y2="181" stroke="{BORDER_SUBTLE}" stroke-width="1" />
  <text x="24" y="201" class="mono" font-size="10.5" fill="{TEXT_SECONDARY}">ACTIVE DAYS: <tspan fill="{TEXT_PRIMARY}">{active_days}</tspan>   •   PEAK DAY: <tspan fill="{TEXT_PRIMARY}">{peak_day}</tspan>   •   STREAK: <tspan fill="{ACCENT_BRIGHT}">{current_streak}d</tspan> (BEST {longest_streak}d)</text>
{chr(10).join(legend_svg)}
</svg>
'''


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
            # Skip automated stats bot commits to keep the audit feed clean
            if "auto-update live github telemetry" in msg.lower():
                return None
            detail = f"[{branch}] {msg}"
        else:
            size = payload.get("size") or 1
            detail = f"Pushed {size} commit(s) to {branch}"
        return "PUSH", repo, detail

    if etype == "ReleaseEvent":
        rel = payload.get("release") or {}
        tag = rel.get("tag_name") or "release"
        name = rel.get("name") or tag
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


def build_live_audit_log(events: list[dict[str, Any]], now: datetime) -> str:
    rows: list[tuple[str, str, str, str]] = []
    seen: set[tuple[str, str, str]] = set()

    events_sorted = sorted(
        events,
        key=lambda e: e.get("created_at", ""),
        reverse=True,
    )
    for ev in events_sorted:
        parsed = _summarize_event(ev)
        if not parsed:
            continue
        tag, repo, detail = parsed
        # Skip automated self-repo noise if redundant
        key = (tag, repo, detail)
        if key in seen:
            continue
        seen.add(key)
        when = format_relative_time(ev["created_at"], now)
        rows.append((when, tag, repo, detail))
        if len(rows) >= 6:
            break

    if not rows:
        rows = [
            ("live", "SYSTEM", USERNAME, "Telemetry pipeline online - awaiting next public event"),
        ]

    row_svg = []
    y = 76
    for idx, (when, tag, repo, detail) in enumerate(rows):
        row_bg = BG_PANEL if idx % 2 == 0 else BG_BASE
        is_primary = tag in ("PUSH", "RELEASE", "CREATE")
        pill_bg = ACCENT_DIM if is_primary else BG_ELEVATED
        pill_brd = ACCENT_BORDER if is_primary else BORDER
        pill_fg = ACCENT_BRIGHT if is_primary else TEXT_SECONDARY

        row_svg.append(
            f'''  <rect x="20" y="{y - 16}" width="920" height="27" rx="5" fill="{row_bg}" />
  <text x="32" y="{y + 1}" class="mono" font-size="11" fill="{TEXT_MUTED}">{escape(when):<10}</text>
  <rect x="116" y="{y - 12}" width="66" height="18" rx="4" fill="{pill_bg}" stroke="{pill_brd}" stroke-width="1" />
  <text x="149" y="{y + 0.5}" text-anchor="middle" class="mono" font-size="9.5" font-weight="600" fill="{pill_fg}">{escape(tag)}</text>
  <text x="198" y="{y + 1}" class="mono" font-size="11.5" font-weight="600" fill="{TEXT_PRIMARY}">{escape(truncate(repo, 26))}</text>
  <text x="414" y="{y + 1}" class="mono" font-size="11" fill="{TEXT_SECONDARY}">{escape(truncate(detail, 64))}</text>'''
        )
        y += 30

    height = max(254, 72 + len(rows) * 30 + 14)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {height}" width="960" height="{height}" role="img" aria-label="Live GitHub Audit Log">
  <defs>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .pulse {{ animation: p 2.2s ease-in-out infinite; }}
      @keyframes p {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="{height - 1}" rx="12" fill="{BG_BASE}" stroke="{BORDER}" stroke-width="1" />

  <circle class="pulse" cx="30" cy="25" r="3.5" fill="{ACCENT}" />
  <text x="43" y="29" class="mono" font-size="11" fill="{TEXT_MUTED}" letter-spacing="1.2">SOC AUDIT FEED  //  RECENT PUBLIC GITHUB EVENTS</text>
  <text x="936" y="29" text-anchor="end" class="mono" font-size="10.5" fill="{ACCENT}">AUTO-SYNCED</text>

  <!-- Column Headers -->
  <line x1="20" y1="42" x2="940" y2="42" stroke="{BORDER_SUBTLE}" stroke-width="1" />
  <text x="32" y="54" class="mono" font-size="9.5" fill="{TEXT_MUTED}" letter-spacing="1">TIME</text>
  <text x="116" y="54" class="mono" font-size="9.5" fill="{TEXT_MUTED}" letter-spacing="1">EVENT</text>
  <text x="198" y="54" class="mono" font-size="9.5" fill="{TEXT_MUTED}" letter-spacing="1">REPOSITORY</text>
  <text x="414" y="54" class="mono" font-size="9.5" fill="{TEXT_MUTED}" letter-spacing="1">ACTIVITY DETAIL</text>

{chr(10).join(row_svg)}
</svg>
'''


def main() -> None:
    now = datetime.now(timezone.utc)
    user = fetch_graphql_profile()
    events = fetch_public_events()

    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    all_days = [d for w in weeks for d in w["contributionDays"]]
    current_streak, longest_streak, active_days, peak_day = compute_streaks(all_days)

    outputs = {
        "telemetry-overview.svg": build_telemetry_overview(
            user, current_streak, longest_streak, active_days, now
        ),
        "contrib-heatmap.svg": build_contrib_heatmap(
            weeks,
            cal["totalContributions"],
            active_days,
            peak_day,
            current_streak,
            longest_streak,
        ),
        "live-audit-log.svg": build_live_audit_log(events, now),
    }

    for fname, content in outputs.items():
        (ASSETS_DIR / fname).write_text(content, encoding="utf-8")
        print(f"Generated assets/{fname} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
