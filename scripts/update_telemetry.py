"""Fetch live GitHub telemetry for thenudasahas2008 and generate
v2 Obsidian-Glass & Tactical Emerald cybersecurity SVG panels:
  - assets/telemetry-overview.svg  (4-Panel Telemetry Command Grid)
  - assets/contrib-heatmap.svg     (Animated 52-Week SOC Scanner Matrix)
  - assets/live-audit-log.svg      (Live Public SIEM Audit Feed)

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

# Sri Lanka Standard Time (UTC+05:30)
TZ_SL = timezone(timedelta(hours=5, minutes=30))

# Disciplined Obsidian-Glass & Tactical Emerald/Teal Palette
BG_VOID = "#060A0F"
BG_BASE = "#090E15"
BG_PANEL = "#0D141F"
BG_ELEVATED = "#111B28"
BORDER = "#1C293A"
BORDER_LIGHT = "#25364B"
BORDER_SUBTLE = "#141F2D"

TEXT_WHITE = "#FFFFFF"
TEXT_PRIMARY = "#E6EDF3"
TEXT_SECONDARY = "#94A3B8"
TEXT_MUTED = "#64748B"

EMERALD = "#10B981"
MINT = "#34D399"
TEAL = "#2DD4BF"
EMERALD_DIM = "#082920"
EMERALD_BORDER = "#155945"

# Restrained tonal palette for bars (monochrome emerald -> teal -> slate)
TONAL_SCALE = ["#10B981", "#2DD4BF", "#64748B", "#475569", "#334155"]

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace"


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
        createdAt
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
                    nodes {
                      committedDate
                    }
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


def fmt_short_date(date_str: str) -> str:
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    return dt.strftime("%b %d").replace(" 0", " ")


def compute_streak_details(days: list[dict[str, Any]]) -> dict[str, Any]:
    active_days = sum(1 for d in days if d["contributionCount"] > 0)
    peak_day = max((d["contributionCount"] for d in days), default=0)

    # Longest streak with dates
    best_len = 0
    best_start = ""
    best_end = ""
    run_len = 0
    run_start = ""
    for d in days:
        if d["contributionCount"] > 0:
            if run_len == 0:
                run_start = d["date"]
            run_len += 1
            if run_len >= best_len:
                best_len = run_len
                best_start = run_start
                best_end = d["date"]
        else:
            run_len = 0

    # Current streak with dates (allow today = 0 if yesterday > 0)
    cur_len = 0
    cur_start = ""
    cur_end = ""
    idx = len(days) - 1
    if idx >= 0 and days[idx]["contributionCount"] == 0:
        idx -= 1
    if idx >= 0 and days[idx]["contributionCount"] > 0:
        cur_end = days[idx]["date"]
        while idx >= 0 and days[idx]["contributionCount"] > 0:
            cur_start = days[idx]["date"]
            cur_len += 1
            idx -= 1

    return {
        "active_days": active_days,
        "peak_day": peak_day,
        "current_len": cur_len,
        "current_range": (
            f"{fmt_short_date(cur_start)} to {fmt_short_date(cur_end)}"
            if cur_len > 0
            else "No active streak"
        ),
        "longest_len": best_len,
        "longest_range": (
            f"{fmt_short_date(best_start)} to {fmt_short_date(best_end)}"
            if best_len > 0
            else "N/A"
        ),
    }


def smooth_bezier_path(points: list[tuple[float, float]]) -> str:
    """Build a smooth cubic bezier SVG path clamped within valid y bounds."""
    if not points:
        return ""
    if len(points) == 1:
        return f"M {points[0][0]:.2f} {points[0][1]:.2f}"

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


def _render_lang_panel(
    x: int,
    y: int,
    w: int,
    h: int,
    title: str,
    items: list[tuple[str, float]],
) -> str:
    top_label = f"TOP: {items[0][0].upper()} ({items[0][1]:.0f}%)" if items else "NO DATA"

    # Segmented bar geometry
    bx = x + 18
    bw = w - 36
    by = y + 40
    total_pct = sum(p for _, p in items) or 1.0
    seg_x = float(bx)
    segs = []
    for i, (_, pct) in enumerate(items):
        sw = (pct / total_pct) * bw
        col = TONAL_SCALE[i % len(TONAL_SCALE)]
        segs.append(
            f'    <rect x="{seg_x:.2f}" y="{by}" width="{max(sw, 2.0):.2f}" height="8" fill="{col}" />'
        )
        seg_x += sw

    clip_id = f"segClip_{x}_{y}"
    rows_svg = []
    shown = items[:4]
    row_step = 34 if len(shown) <= 3 else 28
    ry = y + (82 if len(shown) <= 3 else 74)
    track_x = x + 114
    track_w = w - 178

    for i, (lname, pct) in enumerate(shown):
        col = TONAL_SCALE[i % len(TONAL_SCALE)]
        fill_w = max(4.0, (pct / 100.0) * track_w)
        rows_svg.append(
            f'  <circle cx="{x + 23}" cy="{ry - 3.5}" r="3.2" fill="{col}" />\n'
            f'  <text x="{x + 34}" y="{ry}" class="mono" font-size="11.5" fill="{TEXT_PRIMARY}">{escape(lname)}</text>\n'
            f'  <rect x="{track_x}" y="{ry - 7.5}" width="{track_w}" height="6.5" rx="3.25" fill="{BORDER_SUBTLE}" />\n'
            f'  <rect x="{track_x}" y="{ry - 7.5}" width="{fill_w:.1f}" height="6.5" rx="3.25" fill="{col}" />\n'
            f'  <text x="{x + w - 18}" y="{ry}" text-anchor="end" class="mono" font-size="11" font-weight="600" fill="{MINT if i == 0 else TEXT_SECONDARY}">{pct:.0f}%</text>'
        )
        ry += row_step

    return f'''  <g>
    <defs>
      <clipPath id="{clip_id}">
        <rect x="{bx}" y="{by}" width="{bw}" height="8" rx="4" />
      </clipPath>
    </defs>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="11" fill="url(#subCard)" stroke="{BORDER}" stroke-width="1" />
    <text x="{x + 18}" y="{y + 24}" class="mono" font-size="10.5" font-weight="600" fill="{MINT}" letter-spacing="0.9">{escape(title)}</text>
    <text x="{x + w - 18}" y="{y + 24}" text-anchor="end" class="mono" font-size="10" fill="{TEXT_MUTED}">{escape(top_label)}</text>
    <g clip-path="url(#{clip_id})">
      <rect x="{bx}" y="{by}" width="{bw}" height="8" fill="{BORDER_SUBTLE}" />
{chr(10).join(segs)}
    </g>
{chr(10).join(rows_svg)}
  </g>'''


def build_telemetry_command_grid(
    user: dict[str, Any],
    streak: dict[str, Any],
    now: datetime,
) -> str:
    cc = user["contributionsCollection"]
    cal_total = cc["contributionCalendar"]["totalContributions"]
    created_dt = datetime.strptime(user["createdAt"], "%Y-%m-%dT%H:%M:%SZ")
    since_label = f"{created_dt.strftime('%b %Y')} - Present"

    # Compute hourly commit histogram (UTC+05:30), repo lang distribution, and commit weight by lang
    hourly = [0] * 24
    repo_lang_counts: dict[str, int] = {}
    commit_lang_counts: dict[str, int] = {}
    total_sampled_commits = 0

    for repo in user["repositories"]["nodes"]:
        if repo["name"].lower() == USERNAME.lower():
            continue
        pl = repo.get("primaryLanguage")
        lname = pl["name"] if pl else None
        if lname:
            repo_lang_counts[lname] = repo_lang_counts.get(lname, 0) + 1

        ref = repo.get("defaultBranchRef")
        if ref and ref.get("target") and ref["target"].get("history"):
            hist = ref["target"]["history"]
            nodes = hist.get("nodes") or []
            if lname:
                commit_lang_counts[lname] = commit_lang_counts.get(lname, 0) + hist.get("totalCount", len(nodes))
            for c in nodes:
                dt_utc = datetime.strptime(c["committedDate"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
                hr = dt_utc.astimezone(TZ_SL).hour
                hourly[hr] += 1
                total_sampled_commits += 1

    # Normalize language rankings to percentages
    def to_pct_list(counts: dict[str, int]) -> list[tuple[str, float]]:
        tot = sum(counts.values()) or 1
        ranked = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:4]
        return [(k, (v / tot) * 100.0) for k, v in ranked]

    repo_langs = to_pct_list(repo_lang_counts)
    commit_langs = to_pct_list(commit_lang_counts)

    # Panel 01: Radial Streak Ring geometry
    ring_r = 54.0
    ring_circ = 2 * 3.14159265 * ring_r
    ratio = (
        min(1.0, streak["current_len"] / max(streak["longest_len"], 1))
        if streak["current_len"] > 0
        else 0.08
    )
    # Keep visual arc stylish (minimum 22% so active ring always feels substantial)
    arc_len = ring_circ * max(0.22, ratio)

    inner_r = 42.0
    inner_circ = 2 * 3.14159265 * inner_r
    inner_arc = inner_circ * 0.62

    # Panel 02: 24H Commit Velocity Waveform geometry
    # Panel box: x=402, y=54, w=534, h=202
    plot_x0 = 438.0
    plot_x1 = 914.0
    plot_y_top = 120.0
    plot_y_bot = 224.0
    plot_w = plot_x1 - plot_x0
    plot_h = plot_y_bot - plot_y_top

    max_h = max(hourly) if max(hourly) > 0 else 1
    # Round ceiling up nicely to a multiple of 3
    y_ceil = max(3, ((max_h + 2) // 3) * 3)

    pts: list[tuple[float, float]] = []
    for hr in range(24):
        px = plot_x0 + (hr / 23.0) * plot_w
        py = plot_y_bot - (hourly[hr] / y_ceil) * plot_h
        pts.append((px, py))

    wave_path = smooth_bezier_path(pts)
    area_path = f"{wave_path} L {plot_x1:.2f} {plot_y_bot:.2f} L {plot_x0:.2f} {plot_y_bot:.2f} Z"

    # Find best 6-hour peak window
    best_win_start = 0
    best_win_sum = -1
    for start in range(19):
        s = sum(hourly[start : start + 6])
        if s > best_win_sum:
            best_win_sum = s
            best_win_start = start
    peak_hr = max(range(24), key=lambda h: hourly[h])
    win_x0 = plot_x0 + (best_win_start / 23.0) * plot_w
    win_x1 = plot_x0 + ((best_win_start + 5) / 23.0) * plot_w
    win_mid = (win_x0 + win_x1) / 2.0
    win_label = f"PEAK WINDOW ({best_win_start:02d}:00-{best_win_start + 5:02d}:59)"

    # Gridlines & axis labels
    y_grid_svg = []
    for step_idx in range(4):
        val = int((y_ceil / 3) * step_idx)
        gy = plot_y_bot - (step_idx / 3.0) * plot_h
        y_grid_svg.append(
            f'    <line x1="{plot_x0:.0f}" y1="{gy:.1f}" x2="{plot_x1:.0f}" y2="{gy:.1f}" stroke="{BORDER_SUBTLE}" stroke-width="1" stroke-dasharray="3 4" />'
            f'<text x="{plot_x0 - 8:.0f}" y="{gy + 3.5:.1f}" text-anchor="end" class="mono" font-size="9.5" fill="{TEXT_MUTED}">{val}</text>'
        )

    x_ticks_svg = []
    for hr in range(0, 24, 2):
        tx = plot_x0 + (hr / 23.0) * plot_w
        x_ticks_svg.append(
            f'    <text x="{tx:.1f}" y="242" text-anchor="middle" class="mono" font-size="9.5" fill="{TEXT_MUTED}">{hr:02d}</text>'
        )

    # Highlight top non-zero local peaks
    peak_dots_svg = []
    top_hrs = sorted([h for h in range(24) if hourly[h] > 0], key=lambda h: hourly[h], reverse=True)[:5]
    # Keep peaks visually separated by >= 2 hours
    chosen_peaks: list[int] = []
    for h in top_hrs:
        if all(abs(h - prev) >= 2 for prev in chosen_peaks):
            chosen_peaks.append(h)
        if len(chosen_peaks) >= 4:
            break

    for h in chosen_peaks:
        px, py = pts[h]
        is_max = h == peak_hr
        dot_col = MINT if is_max else TEAL
        peak_dots_svg.append(
            f'    <circle cx="{px:.1f}" cy="{py:.1f}" r="{4.2 if is_max else 3.2}" fill="{dot_col}" filter="url(#waveGlow)" />\n'
            f'    <circle cx="{px:.1f}" cy="{py:.1f}" r="1.6" fill="{TEXT_WHITE}" />\n'
            f'    <text x="{px:.1f}" y="{py - 9:.1f}" text-anchor="middle" class="mono" font-size="9.5" font-weight="600" fill="{dot_col}">{hourly[h]}</text>'
        )

    panel3 = _render_lang_panel(24, 270, 450, 184, "03 // REPOSITORY LANGUAGE MATRIX", repo_langs)
    panel4 = _render_lang_panel(486, 270, 450, 184, "04 // COMMIT WEIGHT BY LANGUAGE", commit_langs)

    synced_sl = now.astimezone(TZ_SL).strftime("%Y-%m-%d %H:%M")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 476" width="960" height="476" role="img" aria-label="Thenuda Sahas Developer Telemetry Command Grid">
  <defs>
    <linearGradient id="dashBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#090F17" />
      <stop offset="100%" stop-color="#060A0F" />
    </linearGradient>
    <linearGradient id="subCard" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0E1621" />
      <stop offset="100%" stop-color="#090E15" />
    </linearGradient>
    <linearGradient id="ringGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{MINT}" />
      <stop offset="100%" stop-color="{TEAL}" />
    </linearGradient>
    <linearGradient id="waveStroke" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{EMERALD}" />
      <stop offset="50%" stop-color="{MINT}" />
      <stop offset="100%" stop-color="{TEAL}" />
    </linearGradient>
    <linearGradient id="waveFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{MINT}" stop-opacity="0.30" />
      <stop offset="75%" stop-color="{EMERALD}" stop-opacity="0.06" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="peakBand" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{MINT}" stop-opacity="0.11" />
      <stop offset="100%" stop-color="{MINT}" stop-opacity="0.02" />
    </linearGradient>
    <filter id="waveGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="2.8" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .pulse {{ animation: p 2.4s ease-in-out infinite; }}
      @keyframes p {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
    </style>
  </defs>

  <!-- Main Outer Frame -->
  <rect x="0.5" y="0.5" width="959" height="475" rx="14" fill="url(#dashBg)" stroke="{BORDER}" stroke-width="1" />

  <!-- Top Header Rail -->
  <rect x="24" y="18" width="4" height="15" rx="2" fill="{MINT}" />
  <text x="36" y="30" class="mono" font-size="11.5" font-weight="700" fill="{TEXT_WHITE}" letter-spacing="1.2">{escape(USERNAME.upper())}  //  TELEMETRY COMMAND GRID</text>

  <rect x="748" y="14" width="188" height="22" rx="11" fill="{EMERALD_DIM}" stroke="{EMERALD_BORDER}" stroke-width="1" />
  <circle class="pulse" cx="761" cy="25" r="3" fill="{MINT}" />
  <text x="771" y="28.5" class="mono" font-size="9.5" font-weight="600" fill="{MINT}" letter-spacing="0.6">SYNC {synced_sl} IST</text>

  <!-- PANEL 01: CONTRIBUTIONS & STREAK CORE -->
  <g>
    <rect x="24" y="52" width="364" height="204" rx="11" fill="url(#subCard)" stroke="{BORDER}" stroke-width="1" />
    <text x="42" y="75" class="mono" font-size="10.5" font-weight="600" fill="{MINT}" letter-spacing="0.9">01 // CONTRIBUTIONS &amp; STREAK CORE</text>

    <!-- Dual Concentric Radial Streak Ring -->
    <circle cx="110" cy="166" r="{ring_r:.0f}" fill="none" stroke="{BORDER_SUBTLE}" stroke-width="8" />
    <circle cx="110" cy="166" r="{ring_r:.0f}" fill="none" stroke="url(#ringGrad)" stroke-width="8" stroke-linecap="round"
            stroke-dasharray="{arc_len:.1f} {ring_circ:.1f}" transform="rotate(-90 110 166)" filter="url(#waveGlow)" />
    <circle cx="110" cy="166" r="{inner_r:.0f}" fill="none" stroke="{BORDER_SUBTLE}" stroke-width="3" />
    <circle cx="110" cy="166" r="{inner_r:.0f}" fill="none" stroke="{TEAL}" stroke-width="3" stroke-linecap="round" opacity="0.65"
            stroke-dasharray="{inner_arc:.1f} {inner_circ:.1f}" transform="rotate(40 110 166)" />

    <text x="110" y="168" text-anchor="middle" class="sans" font-size="30" font-weight="800" fill="{TEXT_WHITE}">{streak['current_len']:02d}</text>
    <text x="110" y="185" text-anchor="middle" class="mono" font-size="8.5" fill="{TEXT_MUTED}" letter-spacing="0.9">DAYS STREAK</text>

    <!-- Side Metric Stack -->
    <g transform="translate(186, 92)">
      <rect x="0" y="0" width="184" height="46" rx="7" fill="{BG_VOID}" stroke="{BORDER_SUBTLE}" stroke-width="1" />
      <rect x="0" y="8" width="3" height="30" rx="1.5" fill="{TEXT_WHITE}" />
      <text x="12" y="14" class="mono" font-size="8.5" fill="{TEXT_MUTED}" letter-spacing="0.8">TOTAL CONTRIBUTIONS (1Y)</text>
      <text x="12" y="32" class="sans" font-size="18" font-weight="800" fill="{TEXT_WHITE}">{cal_total:,}</text>
      <text x="174" y="31" text-anchor="end" class="mono" font-size="8.5" fill="{TEXT_MUTED}">{escape(since_label)}</text>

      <rect x="0" y="54" width="184" height="46" rx="7" fill="{BG_VOID}" stroke="{BORDER_SUBTLE}" stroke-width="1" />
      <rect x="0" y="62" width="3" height="30" rx="1.5" fill="{MINT}" />
      <text x="12" y="68" class="mono" font-size="8.5" fill="{TEXT_MUTED}" letter-spacing="0.8">CURRENT STREAK</text>
      <text x="12" y="86" class="sans" font-size="17" font-weight="800" fill="{MINT}">{streak['current_len']} days</text>
      <text x="174" y="85" text-anchor="end" class="mono" font-size="8.5" fill="{TEXT_MUTED}">{escape(streak['current_range'])}</text>

      <rect x="0" y="108" width="184" height="46" rx="7" fill="{BG_VOID}" stroke="{BORDER_SUBTLE}" stroke-width="1" />
      <rect x="0" y="116" width="3" height="30" rx="1.5" fill="{TEAL}" />
      <text x="12" y="122" class="mono" font-size="8.5" fill="{TEXT_MUTED}" letter-spacing="0.8">LONGEST STREAK</text>
      <text x="12" y="140" class="sans" font-size="17" font-weight="800" fill="{TEAL}">{streak['longest_len']} days</text>
      <text x="174" y="139" text-anchor="end" class="mono" font-size="8.5" fill="{TEXT_MUTED}">{escape(streak['longest_range'])}</text>
    </g>
  </g>

  <!-- PANEL 02: 24H COMMIT VELOCITY WAVEFORM -->
  <g>
    <rect x="402" y="52" width="534" height="204" rx="11" fill="url(#subCard)" stroke="{BORDER}" stroke-width="1" />
    <text x="420" y="75" class="mono" font-size="10.5" font-weight="600" fill="{MINT}" letter-spacing="0.9">02 // 24H COMMIT VELOCITY WAVEFORM</text>
    <text x="918" y="75" text-anchor="end" class="mono" font-size="10" fill="{TEXT_MUTED}">{total_sampled_commits} commits  •  Peak {peak_hr:02d}:00 IST</text>

    <!-- Highlighted Peak Window Band -->
    <rect x="{win_x0:.1f}" y="102" width="{max(40.0, win_x1 - win_x0):.1f}" height="122" rx="4" fill="url(#peakBand)" stroke="{EMERALD_BORDER}" stroke-width="0.7" stroke-dasharray="3 3" />
    <rect x="{max(438.0, min(766.0, win_mid - 78)):.1f}" y="84" width="156" height="17" rx="4" fill="{EMERALD_DIM}" stroke="{EMERALD_BORDER}" stroke-width="0.9" />
    <text x="{max(516.0, min(844.0, win_mid)):.1f}" y="95.5" text-anchor="middle" class="mono" font-size="8.5" font-weight="600" fill="{MINT}">{escape(win_label)}</text>

    <!-- Horizontal Grid & Axes -->
{chr(10).join(y_grid_svg)}
    <line x1="{plot_x0:.0f}" y1="{plot_y_bot:.0f}" x2="{plot_x1:.0f}" y2="{plot_y_bot:.0f}" stroke="{BORDER}" stroke-width="1" />
{chr(10).join(x_ticks_svg)}

    <!-- Glowing Area & Bezier Curve -->
    <path d="{area_path}" fill="url(#waveFill)" />
    <path d="{wave_path}" fill="none" stroke="url(#waveStroke)" stroke-width="2.4" stroke-linecap="round" filter="url(#waveGlow)" />

    <!-- Peak Markers -->
{chr(10).join(peak_dots_svg)}
  </g>

  <!-- PANEL 03 & PANEL 04: LANGUAGE MATRICES -->
{panel3}
{panel4}
</svg>
'''


def build_animated_radar_matrix(
    weeks: list[dict[str, Any]],
    total_contribs: int,
    streak: dict[str, Any],
) -> str:
    weeks = weeks[-52:]
    cell = 13
    gap = 3.5
    step = cell + gap
    grid_x = 58.0
    grid_y = 68.0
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

    def heat_style(c: int) -> tuple[str, str, bool]:
        if c <= 0:
            return "#0E1520", "#16202E", False
        if c <= q1:
            return "#0A3A2C", "#0F523E", False
        if c <= q2:
            return "#0D6F51", "#148F69", False
        if c <= q3:
            return "#10B981", "#34D399", True
        return "#34D399", "#6EE7B7", True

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
                    f'  <text x="{x:.1f}" y="57" class="mono" font-size="10" fill="{TEXT_MUTED}">{m_label}</text>'
                )
                last_month = m_label

        for d_idx, day in enumerate(days):
            y = grid_y + d_idx * step
            fill, stroke, glow = heat_style(day["contributionCount"])
            flt = ' filter="url(#cellGlow)"' if glow else ""
            cells_svg.append(
                f'  <rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.6" fill="{fill}" stroke="{stroke}" stroke-width="0.7"{flt} />'
            )

    day_svg = [
        f'  <text x="24" y="{grid_y + idx * step + 10.5:.1f}" class="mono" font-size="10" fill="{TEXT_MUTED}">{lbl}</text>'
        for idx, lbl in [(1, "Mon"), (3, "Wed"), (5, "Fri")]
    ]

    legend_cols = ["#0E1520", "#0A3A2C", "#0D6F51", "#10B981", "#34D399"]
    legend_svg = [
        f'  <text x="786" y="216" class="mono" font-size="9.5" fill="{TEXT_MUTED}">IDLE</text>'
    ]
    for i, col in enumerate(legend_cols):
        legend_svg.append(
            f'  <rect x="{818 + i * 15}" y="206" width="11" height="11" rx="2.2" fill="{col}" stroke="#1C293A" stroke-width="0.7" />'
        )
    legend_svg.append(
        f'  <text x="900" y="216" class="mono" font-size="9.5" font-weight="600" fill="{MINT}">PEAK</text>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 234" width="960" height="234" role="img" aria-label="Animated 52-Week SOC Contribution Matrix">
  <defs>
    <linearGradient id="hmBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#090F17" />
      <stop offset="100%" stop-color="#060A0F" />
    </linearGradient>
    <linearGradient id="laserTrail" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{MINT}" stop-opacity="0" />
      <stop offset="75%" stop-color="{MINT}" stop-opacity="0.14" />
      <stop offset="100%" stop-color="{MINT}" stop-opacity="0.45" />
    </linearGradient>
    <filter id="cellGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="1.8" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <clipPath id="gridClip">
      <rect x="{grid_x - 2:.0f}" y="{grid_y - 6:.0f}" width="{grid_w + 4:.0f}" height="{grid_h + 12:.0f}" rx="4" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .scanner {{ animation: scanSweep 11s linear infinite; }}
      @keyframes scanSweep {{
        0% {{ transform: translateX(-90px); }}
        100% {{ transform: translateX({grid_w + 70:.0f}px); }}
      }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="233" rx="14" fill="url(#hmBg)" stroke="{BORDER}" stroke-width="1" />

  <!-- Top Header -->
  <rect x="24" y="18" width="4" height="15" rx="2" fill="{MINT}" />
  <text x="36" y="30" class="mono" font-size="11.5" font-weight="700" fill="{TEXT_WHITE}" letter-spacing="1.2">SOC ACTIVITY RADAR  //  52-WEEK CONTRIBUTION MATRIX</text>
  <text x="936" y="30" text-anchor="end" class="mono" font-size="10.5" font-weight="600" fill="{MINT}" letter-spacing="0.8">SCANNER MODE [52W LIVE GRID]</text>

  <!-- Month & Day Labels -->
{chr(10).join(months_svg)}
{chr(10).join(day_svg)}

  <!-- Contribution Cells -->
{chr(10).join(cells_svg)}

  <!-- Animated SOC Laser Radar Beam Sweeping Across Active Matrix -->
  <g clip-path="url(#gridClip)">
    <g class="scanner">
      <rect x="{grid_x - 64:.0f}" y="{grid_y - 4:.0f}" width="64" height="{grid_h + 8:.0f}" fill="url(#laserTrail)" />
      <line x1="{grid_x:.0f}" y1="{grid_y - 4:.0f}" x2="{grid_x:.0f}" y2="{grid_y + grid_h + 4:.0f}" stroke="{MINT}" stroke-width="1.8" filter="url(#cellGlow)" />
      <polygon points="{grid_x - 4:.0f},{grid_y - 6:.0f} {grid_x + 4:.0f},{grid_y - 6:.0f} {grid_x:.0f},{grid_y - 1:.0f}" fill="{MINT}" />
      <polygon points="{grid_x - 4:.0f},{grid_y + grid_h + 6:.0f} {grid_x + 4:.0f},{grid_y + grid_h + 6:.0f} {grid_x:.0f},{grid_y + grid_h + 1:.0f}" fill="{MINT}" />
    </g>
  </g>

  <!-- Footer Telemetry Strip -->
  <line x1="24" y1="194" x2="936" y2="194" stroke="{BORDER_SUBTLE}" stroke-width="1" />
  <text x="24" y="216" class="mono" font-size="10.5" fill="{TEXT_SECONDARY}">CONTRIBUTIONS: <tspan fill="{TEXT_WHITE}" font-weight="600">{total_contribs:,}</tspan>   •   ACTIVE DAYS: <tspan fill="{TEXT_WHITE}" font-weight="600">{streak['active_days']}</tspan>   •   PEAK DAY: <tspan fill="{MINT}" font-weight="600">{streak['peak_day']}</tspan>   •   BEST STREAK: <tspan fill="{TEAL}" font-weight="600">{streak['longest_len']}d</tspan></text>
{chr(10).join(legend_svg)}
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

    events_sorted = sorted(events, key=lambda e: e.get("created_at", ""), reverse=True)
    for ev in events_sorted:
        parsed = _summarize_event(ev)
        if not parsed:
            continue
        tag, repo, detail = parsed
        key = (tag, repo, detail)
        if key in seen:
            continue
        seen.add(key)
        when = format_relative_time(ev["created_at"], now)
        rows.append((when, tag, repo, detail))
        if len(rows) >= 6:
            break

    if not rows:
        rows = [("live", "SYSTEM", USERNAME, "Telemetry pipeline online - awaiting next public event")]

    row_svg = []
    y = 84
    for idx, (when, tag, repo, detail) in enumerate(rows):
        row_bg = "#0C131D" if idx % 2 == 0 else BG_VOID
        is_primary = tag in ("PUSH", "RELEASE", "CREATE")
        pill_bg = EMERALD_DIM if is_primary else BG_ELEVATED
        pill_brd = EMERALD_BORDER if is_primary else BORDER
        pill_fg = MINT if is_primary else TEXT_SECONDARY

        row_svg.append(
            f'''  <rect x="20" y="{y - 16}" width="920" height="28" rx="6" fill="{row_bg}" />
  <text x="34" y="{y + 2}" class="mono" font-size="11" fill="{TEXT_MUTED}">{escape(when):<10}</text>
  <rect x="118" y="{y - 11.5}" width="66" height="18" rx="4" fill="{pill_bg}" stroke="{pill_brd}" stroke-width="1" />
  <text x="151" y="{y + 1}" text-anchor="middle" class="mono" font-size="9.5" font-weight="600" fill="{pill_fg}">{escape(tag)}</text>
  <text x="200" y="{y + 2}" class="mono" font-size="11.5" font-weight="600" fill="{TEXT_WHITE}">{escape(truncate(repo, 26))}</text>
  <text x="416" y="{y + 2}" class="mono" font-size="11" fill="{TEXT_SECONDARY}">{escape(truncate(detail, 64))}</text>'''
        )
        y += 31

    height = max(268, 76 + len(rows) * 31 + 14)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {height}" width="960" height="{height}" role="img" aria-label="Live GitHub SOC Audit Feed">
  <defs>
    <linearGradient id="logBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#090F17" />
      <stop offset="100%" stop-color="#060A0F" />
    </linearGradient>
    <filter id="dotGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .pulse {{ animation: p 2.2s ease-in-out infinite; }}
      @keyframes p {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="{height - 1}" rx="14" fill="url(#logBg)" stroke="{BORDER}" stroke-width="1" />

  <rect x="24" y="18" width="4" height="15" rx="2" fill="{MINT}" />
  <text x="36" y="30" class="mono" font-size="11.5" font-weight="700" fill="{TEXT_WHITE}" letter-spacing="1.2">SIEM AUDIT STREAM  //  LIVE PUBLIC GITHUB EVENTS</text>

  <rect x="820" y="14" width="116" height="22" rx="11" fill="{EMERALD_DIM}" stroke="{EMERALD_BORDER}" stroke-width="1" />
  <circle class="pulse" cx="834" cy="25" r="3" fill="{MINT}" filter="url(#dotGlow)" />
  <text x="844" y="28.5" class="mono" font-size="9.5" font-weight="600" fill="{MINT}" letter-spacing="0.8">LIVE STREAM</text>

  <line x1="20" y1="46" x2="940" y2="46" stroke="{BORDER_SUBTLE}" stroke-width="1" />
  <text x="34" y="60" class="mono" font-size="9.5" fill="{TEXT_MUTED}" letter-spacing="1">TIME</text>
  <text x="118" y="60" class="mono" font-size="9.5" fill="{TEXT_MUTED}" letter-spacing="1">EVENT</text>
  <text x="200" y="60" class="mono" font-size="9.5" fill="{TEXT_MUTED}" letter-spacing="1">REPOSITORY</text>
  <text x="416" y="60" class="mono" font-size="9.5" fill="{TEXT_MUTED}" letter-spacing="1">ACTIVITY DETAIL</text>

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
    streak = compute_streak_details(all_days)

    outputs = {
        "telemetry-overview.svg": build_telemetry_command_grid(user, streak, now),
        "contrib-heatmap.svg": build_animated_radar_matrix(weeks, cal["totalContributions"], streak),
        "live-audit-log.svg": build_live_audit_log(events, now),
    }

    for fname, content in outputs.items():
        (ASSETS_DIR / fname).write_text(content, encoding="utf-8")
        print(f"Generated assets/{fname} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
