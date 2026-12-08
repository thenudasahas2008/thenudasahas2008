"""Fetch live GitHub telemetry for thenudasahas2008 and generate
luminous Midnight Obsidian + Ice-Cyan & Crimson SVGs:
  - assets/cyber-interceptor-grid.svg  (Animated Cyber-Sentinel Drone 52W Matrix)
  - assets/telemetry-command.svg       (4-Module Red/Blue Telemetry Command Deck)

Uses Python standard library only (zero external dependencies).
"""

from __future__ import annotations

import json
import os
import urllib.request
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path
from typing import Any

USERNAME = os.environ.get("GH_USERNAME", "thenudasahas2008")
TOKEN = os.environ.get("GH_STATS_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

TZ_SL = timezone(timedelta(hours=5, minutes=30))

# Midnight Obsidian + Blue-Team Ice-Cyan & Red-Team Crimson
BG_ABYSS = "#050811"
BG_DARK = "#080D1A"
BG_CARD = "#0B1222"
BORDER = "#1A2640"
BORDER_DIM = "#131C31"

TXT_WHITE = "#FFFFFF"
TXT_ICE = "#E2E8F0"
TXT_SLATE = "#94A3B8"
TXT_MUTED = "#64748B"

CYAN = "#38BDF8"
CYAN_BRIGHT = "#7DD3FC"
CYAN_DEEP = "#0284C7"
CYAN_DIM = "#08253A"
CYAN_BRD = "#144C73"

CRIMSON = "#F43F5E"
CRIMSON_DEEP = "#E11D48"
CRIMSON_DIM = "#2C0B17"
CRIMSON_BRD = "#6B1732"

LANG_COLORS = [CYAN, CRIMSON, "#64748B", "#475569"]

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace"


def _request_json(url: str, payload: dict[str, Any] | None = None) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-sentinel-telemetry",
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
        createdAt
        followers { totalCount }
        repositories(first: 40, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, orderBy: {field: PUSHED_AT, direction: DESC}) {
          totalCount
          nodes {
            name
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


def fmt_short_date(date_str: str) -> str:
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    return dt.strftime("%b %d").replace(" 0", " ")


def compute_streaks(days: list[dict[str, Any]]) -> dict[str, Any]:
    active_days = sum(1 for d in days if d["contributionCount"] > 0)
    peak_day = max((d["contributionCount"] for d in days), default=0)

    best_len = 0
    best_s = ""
    best_e = ""
    run_len = 0
    run_s = ""
    for d in days:
        if d["contributionCount"] > 0:
            if run_len == 0:
                run_s = d["date"]
            run_len += 1
            if run_len >= best_len:
                best_len = run_len
                best_s = run_s
                best_e = d["date"]
        else:
            run_len = 0

    cur_len = 0
    cur_s = ""
    cur_e = ""
    idx = len(days) - 1
    if idx >= 0 and days[idx]["contributionCount"] == 0:
        idx -= 1
    if idx >= 0 and days[idx]["contributionCount"] > 0:
        cur_e = days[idx]["date"]
        while idx >= 0 and days[idx]["contributionCount"] > 0:
            cur_s = days[idx]["date"]
            cur_len += 1
            idx -= 1

    return {
        "active_days": active_days,
        "peak_day": peak_day,
        "current_len": cur_len,
        "current_range": f"{fmt_short_date(cur_s)} to {fmt_short_date(cur_e)}" if cur_len else "No active streak",
        "longest_len": best_len,
        "longest_range": f"{fmt_short_date(best_s)} to {fmt_short_date(best_e)}" if best_len else "N/A",
    }


def smooth_bezier_path(points: list[tuple[float, float]]) -> str:
    if not points:
        return ""
    y_min = min(p[1] for p in points)
    y_max = max(p[1] for p in points)
    cmds = [f"M {points[0][0]:.2f} {points[0][1]:.2f}"]
    n = len(points)
    for i in range(n - 1):
        p0 = points[i - 1] if i > 0 else points[i]
        p1 = points[i]
        p2 = points[i + 1]
        p3 = points[i + 2] if i + 2 < n else p2
        c1x = p1[0] + (p2[0] - p0[0]) / 6.0
        c1y = max(y_min, min(y_max, p1[1] + (p2[1] - p0[1]) / 6.0))
        c2x = p2[0] - (p3[0] - p1[0]) / 6.0
        c2y = max(y_min, min(y_max, p2[1] - (p3[1] - p1[1]) / 6.0))
        cmds.append(f"C {c1x:.2f} {c1y:.2f}, {c2x:.2f} {c2y:.2f}, {p2[0]:.2f} {p2[1]:.2f}")
    return " ".join(cmds)


def truncate(text: str, limit: int) -> str:
    text = text.replace("\u2014", "-").replace("\u2013", "-")
    text = " ".join(text.split())
    return text if len(text) <= limit else text[: limit - 3].rstrip() + "..."


def format_rel(iso_str: str, now: datetime) -> str:
    dt = datetime.strptime(iso_str, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    sec = max(0, int((now - dt).total_seconds()))
    if sec < 60:
        return f"{sec}s"
    if sec < 3600:
        return f"{sec // 60}m"
    if sec < 86400:
        return f"{sec // 3600}h"
    return f"{sec // 86400}d"


def summarize_events(events: list[dict[str, Any]], now: datetime) -> list[tuple[str, str, str, str]]:
    out: list[tuple[str, str, str, str]] = []
    seen: set[tuple[str, str, str]] = set()
    for ev in sorted(events, key=lambda e: e.get("created_at", ""), reverse=True):
        et = ev.get("type", "")
        repo_full = ev.get("repo", {}).get("name", "")
        repo = repo_full.split("/")[-1] if "/" in repo_full else repo_full
        pl = ev.get("payload") or {}
        parsed = None
        if et == "PushEvent":
            commits = pl.get("commits") or []
            br = (pl.get("ref") or "").replace("refs/heads/", "") or "main"
            if commits:
                msg = commits[-1].get("message", "").splitlines()[0]
                if "auto-update live github telemetry" in msg.lower():
                    continue
                parsed = ("PUSH", repo, msg)
            else:
                parsed = ("PUSH", repo, f"Pushed to {br}")
        elif et == "ReleaseEvent":
            rel = pl.get("release") or {}
            parsed = ("REL", repo, rel.get("name") or rel.get("tag_name") or "New release")
        elif et == "CreateEvent":
            parsed = ("NEW", repo, f"Created {pl.get('ref_type') or 'ref'} {pl.get('ref') or repo}")
        elif et == "PullRequestEvent":
            pr = pl.get("pull_request") or {}
            parsed = ("PR", repo, pr.get("title") or "Pull request")
        if not parsed:
            continue
        if parsed in seen:
            continue
        seen.add(parsed)
        out.append((format_rel(ev["created_at"], now), parsed[0], parsed[1], parsed[2]))
        if len(out) >= 4:
            break
    return out


def build_drone_matrix(weeks: list[dict[str, Any]], total: int, streak: dict[str, Any]) -> str:
    weeks = weeks[-52:]
    cell = 13
    gap = 3.5
    step = cell + gap
    grid_x = 58.0
    grid_y = 74.0
    grid_w = len(weeks) * step
    grid_h = 7 * step - gap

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

    def style_for(c: int) -> tuple[str, str, bool]:
        if c <= 0:
            return "#0C1324", "#15213B", False
        if c <= q1:
            return "#0B3654", "#124E78", False
        if c <= q2:
            return "#0284C7", "#38BDF8", False
        if c <= q3:
            return "#38BDF8", "#7DD3FC", True
        return "#F43F5E", "#FDA4AF", True  # Peak bursts glow in Red-Team Crimson!

    cells_svg = []
    months_svg = []
    last_m = ""
    for wi, week in enumerate(weeks):
        x = grid_x + wi * step
        days = week["contributionDays"]
        if days:
            ml = datetime.strptime(days[0]["date"], "%Y-%m-%d").strftime("%b")
            if ml != last_m and (wi == 0 or wi < len(weeks) - 1):
                months_svg.append(f'  <text x="{x:.1f}" y="62" class="mono" font-size="10" fill="{TXT_MUTED}">{ml}</text>')
                last_m = ml
        for di, day in enumerate(days):
            y = grid_y + di * step
            fill, brd, gl = style_for(day["contributionCount"])
            flt = ' filter="url(#cGlow)"' if gl else ""
            cells_svg.append(
                f'  <rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.8" fill="{fill}" stroke="{brd}" stroke-width="0.7"{flt} />'
            )

    day_svg = [
        f'  <text x="24" y="{grid_y + idx * step + 10.5:.1f}" class="mono" font-size="10" fill="{TXT_MUTED}">{lbl}</text>'
        for idx, lbl in [(1, "Mon"), (3, "Wed"), (5, "Fri")]
    ]

    leg_cols = ["#0C1324", "#0B3654", "#0284C7", "#38BDF8", "#F43F5E"]
    leg_svg = [f'  <text x="774" y="222" class="mono" font-size="9.5" fill="{TXT_MUTED}">IDLE</text>']
    for i, col in enumerate(leg_cols):
        leg_svg.append(f'  <rect x="{806 + i * 15}" y="212" width="11" height="11" rx="2.3" fill="{col}" stroke="#1E2C4A" stroke-width="0.7" />')
    leg_svg.append(f'  <text x="888" y="222" class="mono" font-size="9.5" font-weight="700" fill="{CRIMSON}">PEAK</text>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 242" width="960" height="242" role="img" aria-label="Sentinel Drone 52-Week Activity Matrix">
  <defs>
    <linearGradient id="dmBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#091122" />
      <stop offset="100%" stop-color="#050811" />
    </linearGradient>
    <linearGradient id="coneGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0.34" />
      <stop offset="70%" stop-color="{CYAN}" stop-opacity="0.10" />
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0" />
    </linearGradient>
    <filter id="cGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.1" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <clipPath id="dmClip">
      <rect x="48" y="44" width="880" height="154" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .patrol {{ animation: dronePatrol 14s ease-in-out infinite; }}
      @keyframes dronePatrol {{
        0% {{ transform: translateX(0px); }}
        50% {{ transform: translateX(780px); }}
        100% {{ transform: translateX(0px); }}
      }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="241" rx="14" fill="url(#dmBg)" stroke="{BORDER}" stroke-width="1" />

  <rect x="24" y="18" width="4" height="15" rx="2" fill="{CYAN}" />
  <text x="36" y="30" class="mono" font-size="11.5" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.2">SENTINEL-01  //  52-WEEK LIVE CONTRIBUTION MATRIX</text>
  <text x="936" y="30" text-anchor="end" class="mono" font-size="10.5" font-weight="600" fill="{CYAN_BRIGHT}" letter-spacing="0.8">AUTONOMOUS SCANNER [52W GRID]</text>

{chr(10).join(months_svg)}
{chr(10).join(day_svg)}
{chr(10).join(cells_svg)}

  <!-- Autonomous Cyber-Sentinel Stealth Drone Patrolling Grid -->
  <g clip-path="url(#dmClip)">
    <g class="patrol">
      <!-- Downward Volumetric Scanning Cone -->
      <polygon points="88,78 52,190 124,190" fill="url(#coneGrad)" />
      <line x1="88" y1="78" x2="88" y2="190" stroke="{CRIMSON}" stroke-width="1.2" stroke-dasharray="4 3" opacity="0.75" />

      <!-- Sleek Diamond-Wing Stealth Drone -->
      <polygon points="88,64 106,72 88,80 70,72" fill="#0F1B33" stroke="{CYAN_BRIGHT}" stroke-width="1.5" filter="url(#cGlow)" />
      <polygon points="88,68 97,72 88,76 79,72" fill="{CYAN_DIM}" />
      <circle cx="88" cy="72" r="2.6" fill="{CRIMSON}" filter="url(#cGlow)" />
      <circle cx="70" cy="72" r="1.8" fill="{CYAN_BRIGHT}" />
      <circle cx="106" cy="72" r="1.8" fill="{CYAN_BRIGHT}" />
    </g>
  </g>

  <line x1="24" y1="201" x2="936" y2="201" stroke="{BORDER_DIM}" stroke-width="1" />
  <text x="24" y="222" class="mono" font-size="10.5" fill="{TXT_SLATE}">CONTRIBUTIONS: <tspan fill="{TXT_WHITE}" font-weight="700">{total:,}</tspan>   •   ACTIVE DAYS: <tspan fill="{TXT_WHITE}" font-weight="700">{streak['active_days']}</tspan>   •   PEAK BURST: <tspan fill="{CRIMSON}" font-weight="700">{streak['peak_day']}</tspan>   •   BEST STREAK: <tspan fill="{CYAN_BRIGHT}" font-weight="700">{streak['longest_len']}d</tspan></text>
{chr(10).join(leg_svg)}
</svg>
'''


def build_telemetry_command(user: dict[str, Any], streak: dict[str, Any], events: list[dict[str, Any]], now: datetime) -> str:
    cc = user["contributionsCollection"]
    cal_total = cc["contributionCalendar"]["totalContributions"]
    since = f"{datetime.strptime(user['createdAt'], '%Y-%m-%dT%H:%M:%SZ').strftime('%b %Y')} - Present"

    hourly = [0] * 24
    lang_counts: dict[str, int] = {}
    sampled = 0
    for r in user["repositories"]["nodes"]:
        if r["name"].lower() == USERNAME.lower():
            continue
        pl = r.get("primaryLanguage")
        if pl and pl.get("name"):
            lang_counts[pl["name"]] = lang_counts.get(pl["name"], 0) + 1
        ref = r.get("defaultBranchRef")
        if ref and ref.get("target") and ref["target"].get("history"):
            for c in ref["target"]["history"].get("nodes") or []:
                dt = datetime.strptime(c["committedDate"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
                hourly[dt.astimezone(TZ_SL).hour] += 1
                sampled += 1

    # Panel 01: Dual-Arc Streak Core
    r_out = 54.0
    c_out = 2 * 3.14159265 * r_out
    ratio = min(1.0, streak["current_len"] / max(streak["longest_len"], 1)) if streak["current_len"] else 0.1
    arc_out = c_out * max(0.24, ratio)
    r_in = 42.0
    c_in = 2 * 3.14159265 * r_in
    arc_in = c_in * 0.56

    # Panel 02: 24H Velocity Wave
    x0, x1 = 438.0, 914.0
    y_top, y_bot = 118.0, 222.0
    w_plot, h_plot = x1 - x0, y_bot - y_top
    max_h = max(hourly) if max(hourly) > 0 else 1
    y_ceil = max(3, ((max_h + 2) // 3) * 3)

    pts = [(x0 + (hr / 23.0) * w_plot, y_bot - (hourly[hr] / y_ceil) * h_plot) for hr in range(24)]
    w_path = smooth_bezier_path(pts)
    a_path = f"{w_path} L {x1:.2f} {y_bot:.2f} L {x0:.2f} {y_bot:.2f} Z"

    best_win = max(range(19), key=lambda s: sum(hourly[s : s + 6]))
    peak_hr = max(range(24), key=lambda h: hourly[h])
    wx0 = x0 + (best_win / 23.0) * w_plot
    wx1 = x0 + ((best_win + 5) / 23.0) * w_plot
    wmid = (wx0 + wx1) / 2.0
    wlbl = f"PEAK WINDOW ({best_win:02d}:00-{best_win + 5:02d}:59)"

    y_grid = []
    for si in range(4):
        val = int((y_ceil / 3) * si)
        gy = y_bot - (si / 3.0) * h_plot
        y_grid.append(
            f'    <line x1="{x0:.0f}" y1="{gy:.1f}" x2="{x1:.0f}" y2="{gy:.1f}" stroke="{BORDER_DIM}" stroke-width="1" stroke-dasharray="3 4" />'
            f'<text x="{x0 - 8:.0f}" y="{gy + 3.5:.1f}" text-anchor="end" class="mono" font-size="9.5" fill="{TXT_MUTED}">{val}</text>'
        )

    x_ticks = [
        f'    <text x="{x0 + (hr / 23.0) * w_plot:.1f}" y="240" text-anchor="middle" class="mono" font-size="9.5" fill="{TXT_MUTED}">{hr:02d}</text>'
        for hr in range(0, 24, 2)
    ]

    peaks_svg = []
    chosen: list[int] = []
    for h in sorted([h for h in range(24) if hourly[h] > 0], key=lambda h: hourly[h], reverse=True):
        if all(abs(h - prev) >= 2 for prev in chosen):
            chosen.append(h)
        if len(chosen) >= 4:
            break
    for h in chosen:
        px, py = pts[h]
        is_max = h == peak_hr
        col = CRIMSON if is_max else CYAN_BRIGHT
        peaks_svg.append(
            f'    <circle cx="{px:.1f}" cy="{py:.1f}" r="{4.3 if is_max else 3.2}" fill="{col}" filter="url(#tGlow)" />\n'
            f'    <circle cx="{px:.1f}" cy="{py:.1f}" r="1.6" fill="{TXT_WHITE}" />\n'
            f'    <text x="{px:.1f}" y="{py - 9:.1f}" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{col}">{hourly[h]}</text>'
        )

    # Panel 03: Repository Stack Breakdown (x=24..474, y=268..444)
    tot_l = sum(lang_counts.values()) or 1
    ranked = sorted(lang_counts.items(), key=lambda kv: kv[1], reverse=True)[:4]
    top_l_txt = f"TOP: {ranked[0][0].upper()} ({ranked[0][1] / tot_l * 100:.0f}%)" if ranked else "N/A"
    bx, bw = 42.0, 414.0
    seg_x = bx
    segs = []
    rows_l = []
    ry = 342
    r_step = 32 if len(ranked) <= 3 else 25
    for i, (ln, cnt) in enumerate(ranked):
        pct = (cnt / tot_l) * 100.0
        col = LANG_COLORS[i % len(LANG_COLORS)]
        sw = (cnt / tot_l) * bw
        segs.append(f'    <rect x="{seg_x:.1f}" y="308" width="{max(sw, 3.0):.1f}" height="8" fill="{col}" />')
        seg_x += sw
        fw = max(6.0, (pct / 100.0) * 268.0)
        rows_l.append(
            f'    <circle cx="47" cy="{ry - 3.5}" r="3.3" fill="{col}" />\n'
            f'    <text x="58" y="{ry}" class="mono" font-size="11.5" fill="{TXT_ICE}">{escape(ln)}</text>\n'
            f'    <rect x="144" y="{ry - 7.5}" width="268" height="6.5" rx="3.25" fill="{BORDER_DIM}" />\n'
            f'    <rect x="144" y="{ry - 7.5}" width="{fw:.1f}" height="6.5" rx="3.25" fill="{col}" />\n'
            f'    <text x="456" y="{ry}" text-anchor="end" class="mono" font-size="11" font-weight="700" fill="{col}">{pct:.0f}%</text>'
        )
        ry += r_step

    # Panel 04: Compact Live Public Events (x=486..936, y=268..444)
    ev_list = summarize_events(events, now)
    ev_svg = []
    ey = 314
    for idx, (ago, tag, repo, detail) in enumerate(ev_list):
        is_red = tag == "REL"
        pbg = CRIMSON_DIM if is_red else CYAN_DIM
        pbrd = CRIMSON_BRD if is_red else CYAN_BRD
        pfg = CRIMSON if is_red else CYAN_BRIGHT
        ev_svg.append(
            f'    <rect x="502" y="{ey - 13}" width="418" height="26" rx="6" fill="{"#0B1426" if idx % 2 == 0 else BG_ABYSS}" />\n'
            f'    <rect x="508" y="{ey - 8.5}" width="42" height="17" rx="4" fill="{pbg}" stroke="{pbrd}" stroke-width="1" />\n'
            f'    <text x="529" y="{ey + 3}" text-anchor="middle" class="mono" font-size="8.5" font-weight="700" fill="{pfg}">{escape(tag)}</text>\n'
            f'    <text x="558" y="{ey + 3.5}" class="mono" font-size="10.5" font-weight="600" fill="{TXT_WHITE}">{escape(truncate(repo, 20))}</text>\n'
            f'    <text x="706" y="{ey + 3.5}" class="mono" font-size="10" fill="{TXT_SLATE}">{escape(truncate(detail, 26))}</text>\n'
            f'    <text x="912" y="{ey + 3.5}" text-anchor="end" class="mono" font-size="9.5" fill="{TXT_MUTED}">{escape(ago)}</text>'
        )
        ey += 32

    synced = now.astimezone(TZ_SL).strftime("%Y-%m-%d %H:%M IST")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 462" width="960" height="462" role="img" aria-label="Thenuda Sahas Telemetry Command Deck">
  <defs>
    <linearGradient id="tcBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#091122" />
      <stop offset="100%" stop-color="#050811" />
    </linearGradient>
    <linearGradient id="subBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0D1629" />
      <stop offset="100%" stop-color="#070C17" />
    </linearGradient>
    <linearGradient id="ringC" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{CYAN_BRIGHT}" />
      <stop offset="100%" stop-color="{CYAN_DEEP}" />
    </linearGradient>
    <linearGradient id="waveLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CYAN_DEEP}" />
      <stop offset="55%" stop-color="{CYAN_BRIGHT}" />
      <stop offset="100%" stop-color="{CRIMSON}" />
    </linearGradient>
    <linearGradient id="waveArea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.30" />
      <stop offset="70%" stop-color="{CRIMSON}" stop-opacity="0.06" />
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="winBand" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0.14" />
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0.02" />
    </linearGradient>
    <filter id="tGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.8" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <clipPath id="segClip">
      <rect x="42" y="308" width="414" height="8" rx="4" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .pulse {{ animation: p 2.2s ease-in-out infinite; }}
      @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="461" rx="14" fill="url(#tcBg)" stroke="{BORDER}" stroke-width="1" />

  <rect x="24" y="18" width="4" height="15" rx="2" fill="{CYAN}" />
  <text x="36" y="30" class="mono" font-size="11.5" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.2">THENUDASAHAS2008  //  LIVE TELEMETRY COMMAND DECK</text>

  <rect x="742" y="14" width="194" height="22" rx="11" fill="{CYAN_DIM}" stroke="{CYAN_BRD}" stroke-width="1" />
  <circle class="pulse" cx="755" cy="25" r="3" fill="{CYAN_BRIGHT}" />
  <text x="765" y="28.5" class="mono" font-size="9.5" font-weight="600" fill="{CYAN_BRIGHT}">SYNC {synced}</text>

  <!-- PANEL 01: DUAL-ARC STREAK CORE -->
  <g>
    <rect x="24" y="52" width="364" height="202" rx="12" fill="url(#subBg)" stroke="{BORDER}" stroke-width="1" />
    <text x="42" y="75" class="mono" font-size="10.5" font-weight="700" fill="{CYAN_BRIGHT}" letter-spacing="0.9">01 // CONTRIBUTIONS &amp; STREAK</text>

    <circle cx="110" cy="164" r="{r_out:.0f}" fill="none" stroke="{BORDER_DIM}" stroke-width="8" />
    <circle cx="110" cy="164" r="{r_out:.0f}" fill="none" stroke="url(#ringC)" stroke-width="8" stroke-linecap="round"
            stroke-dasharray="{arc_out:.1f} {c_out:.1f}" transform="rotate(-90 110 164)" filter="url(#tGlow)" />
    <circle cx="110" cy="164" r="{r_in:.0f}" fill="none" stroke="{BORDER_DIM}" stroke-width="3.2" />
    <circle cx="110" cy="164" r="{r_in:.0f}" fill="none" stroke="{CRIMSON}" stroke-width="3.2" stroke-linecap="round" opacity="0.85"
            stroke-dasharray="{arc_in:.1f} {c_in:.1f}" transform="rotate(35 110 164)" />

    <text x="110" y="166" text-anchor="middle" class="sans" font-size="30" font-weight="800" fill="{TXT_WHITE}">{streak['current_len']:02d}</text>
    <text x="110" y="183" text-anchor="middle" class="mono" font-size="8.5" fill="{TXT_MUTED}" letter-spacing="0.9">DAYS STREAK</text>

    <g transform="translate(186, 90)">
      <rect x="0" y="0" width="184" height="46" rx="7" fill="{BG_ABYSS}" stroke="{BORDER_DIM}" stroke-width="1" />
      <rect x="0" y="8" width="3" height="30" rx="1.5" fill="{TXT_WHITE}" />
      <text x="12" y="14" class="mono" font-size="8.5" fill="{TXT_MUTED}">TOTAL CONTRIBUTIONS</text>
      <text x="12" y="33" class="sans" font-size="18" font-weight="800" fill="{TXT_WHITE}">{cal_total:,}</text>
      <text x="174" y="31" text-anchor="end" class="mono" font-size="8.5" fill="{TXT_MUTED}">{escape(since)}</text>

      <rect x="0" y="54" width="184" height="46" rx="7" fill="{BG_ABYSS}" stroke="{BORDER_DIM}" stroke-width="1" />
      <rect x="0" y="62" width="3" height="30" rx="1.5" fill="{CYAN}" />
      <text x="12" y="68" class="mono" font-size="8.5" fill="{TXT_MUTED}">CURRENT STREAK</text>
      <text x="12" y="87" class="sans" font-size="17" font-weight="800" fill="{CYAN_BRIGHT}">{streak['current_len']} days</text>
      <text x="174" y="85" text-anchor="end" class="mono" font-size="8.5" fill="{TXT_MUTED}">{escape(streak['current_range'])}</text>

      <rect x="0" y="108" width="184" height="46" rx="7" fill="{BG_ABYSS}" stroke="{BORDER_DIM}" stroke-width="1" />
      <rect x="0" y="116" width="3" height="30" rx="1.5" fill="{CRIMSON}" />
      <text x="12" y="122" class="mono" font-size="8.5" fill="{TXT_MUTED}">LONGEST STREAK</text>
      <text x="12" y="141" class="sans" font-size="17" font-weight="800" fill="{CRIMSON}">{streak['longest_len']} days</text>
      <text x="174" y="139" text-anchor="end" class="mono" font-size="8.5" fill="{TXT_MUTED}">{escape(streak['longest_range'])}</text>
    </g>
  </g>

  <!-- PANEL 02: 24H VELOCITY WAVEFORM -->
  <g>
    <rect x="402" y="52" width="534" height="202" rx="12" fill="url(#subBg)" stroke="{BORDER}" stroke-width="1" />
    <text x="420" y="75" class="mono" font-size="10.5" font-weight="700" fill="{CYAN_BRIGHT}" letter-spacing="0.9">02 // 24H COMMIT VELOCITY WAVE</text>
    <text x="918" y="75" text-anchor="end" class="mono" font-size="10" fill="{TXT_MUTED}">{sampled} commits  •  Peak {peak_hr:02d}:00 IST</text>

    <rect x="{wx0:.1f}" y="102" width="{max(40.0, wx1 - wx0):.1f}" height="120" rx="4" fill="url(#winBand)" stroke="{CRIMSON_BRD}" stroke-width="0.7" stroke-dasharray="3 3" />
    <rect x="{max(438.0, min(766.0, wmid - 78)):.1f}" y="84" width="156" height="17" rx="4" fill="{CRIMSON_DIM}" stroke="{CRIMSON_BRD}" stroke-width="0.9" />
    <text x="{max(516.0, min(844.0, wmid)):.1f}" y="95.5" text-anchor="middle" class="mono" font-size="8.5" font-weight="700" fill="{CRIMSON}">{escape(wlbl)}</text>

{chr(10).join(y_grid)}
    <line x1="{x0:.0f}" y1="{y_bot:.0f}" x2="{x1:.0f}" y2="{y_bot:.0f}" stroke="{BORDER}" stroke-width="1" />
{chr(10).join(x_ticks)}

    <path d="{a_path}" fill="url(#waveArea)" />
    <path d="{w_path}" fill="none" stroke="url(#waveLine)" stroke-width="2.5" stroke-linecap="round" filter="url(#tGlow)" />
{chr(10).join(peaks_svg)}
  </g>

  <!-- PANEL 03: REPOSITORY STACK BREAKDOWN -->
  <g>
    <rect x="24" y="268" width="450" height="174" rx="12" fill="url(#subBg)" stroke="{BORDER}" stroke-width="1" />
    <text x="42" y="292" class="mono" font-size="10.5" font-weight="700" fill="{CYAN_BRIGHT}" letter-spacing="0.9">03 // REPOSITORY LANGUAGE MATRIX</text>
    <text x="456" y="292" text-anchor="end" class="mono" font-size="10" fill="{TXT_MUTED}">{escape(top_l_txt)}</text>
    <g clip-path="url(#segClip)">
      <rect x="42" y="308" width="414" height="8" fill="{BORDER_DIM}" />
{chr(10).join(segs)}
    </g>
{chr(10).join(rows_l)}
  </g>

  <!-- PANEL 04: LIVE ACTIVITY STREAM -->
  <g>
    <rect x="486" y="268" width="450" height="174" rx="12" fill="url(#subBg)" stroke="{BORDER}" stroke-width="1" />
    <text x="504" y="292" class="mono" font-size="10.5" font-weight="700" fill="{CRIMSON}" letter-spacing="0.9">04 // RECENT PUBLIC ACTIVITY</text>
    <text x="918" y="292" text-anchor="end" class="mono" font-size="9.5" fill="{TXT_MUTED}">LIVE FEED</text>
{chr(10).join(ev_svg)}
  </g>
</svg>
'''


def main() -> None:
    now = datetime.now(timezone.utc)
    user = fetch_graphql_profile()
    events = fetch_public_events()

    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    all_days = [d for w in weeks for d in w["contributionDays"]]
    streak = compute_streaks(all_days)

    outputs = {
        "cyber-interceptor-grid.svg": build_drone_matrix(weeks, cal["totalContributions"], streak),
        "telemetry-command.svg": build_telemetry_command(user, streak, events, now),
    }

    for fname, content in outputs.items():
        (ASSETS_DIR / fname).write_text(content, encoding="utf-8")
        print(f"Generated assets/{fname} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
