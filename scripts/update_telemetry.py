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

LANG_COLORS = [CYAN, CRIMSON, CYAN_BRIGHT, "#818CF8", "#64748B"]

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
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, orderBy: {field: PUSHED_AT, direction: DESC}) {
          totalCount
          nodes {
            name
            description
            stargazerCount
            forkCount
            pushedAt
            primaryLanguage { name }
            languages(first: 6, orderBy: {field: SIZE, direction: DESC}) {
              edges {
                size
                node { name }
              }
            }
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
        return "#F43F5E", "#FDA4AF", True

    base_cells_svg = []
    active_cells: list[dict[str, Any]] = []
    months_svg = []
    last_m = ""

    for wi, week in enumerate(weeks):
        x = grid_x + wi * step
        days = week["contributionDays"]
        if days:
            ml = datetime.strptime(days[0]["date"], "%Y-%m-%d").strftime("%b")
            if ml != last_m and (wi == 0 or wi < len(weeks) - 1):
                months_svg.append(
                    f'  <text x="{x:.1f}" y="62" class="mono" font-size="10" fill="{TXT_MUTED}">{ml}</text>'
                )
                last_m = ml

        col_active = []
        for di, day in enumerate(days):
            y = grid_y + di * step
            # Always render the empty dark socket underneath so destroyed cells reveal an empty grid slot
            base_cells_svg.append(
                f'  <rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.8" fill="#0C1324" stroke="#15213B" stroke-width="0.7" />'
            )
            cnt = day["contributionCount"]
            if cnt > 0:
                fill, brd, gl = style_for(cnt)
                col_active.append(
                    {
                        "wi": wi,
                        "di": di,
                        "x": x,
                        "y": y,
                        "cx": x + cell / 2.0,
                        "cy": y + cell / 2.0,
                        "fill": fill,
                        "brd": brd,
                        "glow": gl,
                        "is_peak": cnt > q3,
                    }
                )
        # Alternate top-down / bottom-up per active column for silky smooth 2D drone routing
        if col_active:
            if len(active_cells) % 2 == 1:
                col_active.reverse()
            active_cells.extend(col_active)

    # Cap animated target sequence cleanly if user accumulates > 36 active days
    if len(active_cells) > 36:
        stride = len(active_cells) / 36.0
        targets = [active_cells[int(i * stride)] for i in range(36)]
        target_set = {(t["wi"], t["di"]) for t in targets}
        passive_active = [c for c in active_cells if (c["wi"], c["di"]) not in target_set]
    else:
        targets = active_cells
        passive_active = []

    day_svg = [
        f'  <text x="24" y="{grid_y + idx * step + 10.5:.1f}" class="mono" font-size="10" fill="{TXT_MUTED}">{lbl}</text>'
        for idx, lbl in [(1, "Mon"), (3, "Wed"), (5, "Fri")]
    ]

    leg_cols = ["#0C1324", "#0B3654", "#0284C7", "#38BDF8", "#F43F5E"]
    leg_svg = [f'  <text x="774" y="222" class="mono" font-size="9.5" fill="{TXT_MUTED}">IDLE</text>']
    for i, col in enumerate(leg_cols):
        leg_svg.append(
            f'  <rect x="{806 + i * 15}" y="212" width="11" height="11" rx="2.3" fill="{col}" stroke="#1E2C4A" stroke-width="0.7" />'
        )
    leg_svg.append(
        f'  <text x="888" y="222" class="mono" font-size="9.5" font-weight="700" fill="{CRIMSON}">PEAK</text>'
    )

    # Build frame-locked synchronized animation timeline (all elements share total_dur)
    n_t = len(targets)
    standby_x = 124.0
    standby_y = grid_y + 3 * step + cell / 2.0

    css_rules: list[str] = []
    active_rects_svg: list[str] = []
    fx_svg: list[str] = []

    # Render any passive active cells (only when >36 active days)
    for c in passive_active:
        flt = ' filter="url(#cGlow)"' if c["glow"] else ""
        active_rects_svg.append(
            f'  <rect x="{c["x"]:.1f}" y="{c["y"]:.1f}" width="{cell}" height="{cell}" rx="2.8" fill="{c["fill"]}" stroke="{c["brd"]}" stroke-width="0.7"{flt} />'
        )

    if n_t > 0:
        total_dur = max(13.0, n_t * 0.62 + 3.2)
        hunt_start_p = 6.0
        hunt_end_p = 86.0
        respawn_start_p = 93.0
        slot_p = (hunt_end_p - hunt_start_p) / n_t

        drone_kf: list[str] = [
            f"      0% {{ transform: translate({standby_x:.1f}px, {standby_y:.1f}px); }}"
        ]

        for idx, t in enumerate(targets):
            t_start = hunt_start_p + idx * slot_p
            t_arrive = t_start + slot_p * 0.42
            t_fire = t_start + slot_p * 0.54
            t_hit = t_start + slot_p * 0.70
            t_leave = t_start + slot_p * 0.94

            # Hover cleanly 42px to the left of the target cell
            hx = max(72.0, t["cx"] - 42.0)
            hy = t["cy"]

            drone_kf.append(f"      {t_arrive:.2f}% {{ transform: translate({hx:.1f}px, {hy:.1f}px); }}")
            drone_kf.append(f"      {t_leave:.2f}% {{ transform: translate({hx:.1f}px, {hy:.1f}px); }}")

            # 1) Active cell stays lit until t_hit, flashes bright, shrinks/vanishes, then recharges at respawn
            flt = ' filter="url(#cGlow)"' if t["glow"] else ""
            active_rects_svg.append(
                f'  <rect class="tcell-{idx}" x="{t["x"]:.1f}" y="{t["y"]:.1f}" width="{cell}" height="{cell}" rx="2.8" '
                f'fill="{t["fill"]}" stroke="{t["brd"]}" stroke-width="0.7"{flt} '
                f'style="transform-origin: {t["cx"]:.1f}px {t["cy"]:.1f}px; animation: die-{idx} {total_dur:.2f}s linear infinite;" />'
            )
            t_flash = max(0.01, t_hit - 0.35)
            t_gone = min(respawn_start_p - 0.5, t_hit + 0.95)
            t_rev = min(99.2, respawn_start_p + (idx / max(n_t, 1)) * 4.5)
            css_rules.append(
                f"      @keyframes die-{idx} {{\n"
                f"        0%, {t_flash:.2f}% {{ opacity: 1; fill: {t['fill']}; transform: scale(1); }}\n"
                f"        {t_hit:.2f}% {{ opacity: 1; fill: #FFFFFF; transform: scale(1.3); }}\n"
                f"        {t_gone:.2f}%, {t_rev - 0.4:.2f}% {{ opacity: 0; fill: {t['fill']}; transform: scale(0.15); }}\n"
                f"        {t_rev + 1.2:.2f}%, 100% {{ opacity: 1; fill: {t['fill']}; transform: scale(1); }}\n"
                f"      }}"
            )

            # 2) Crisp Plasma Bolt firing from drone nose (hx + 16, hy) into target (t["cx"], t["cy"])
            bolt_col = CRIMSON if t["is_peak"] else CYAN_BRIGHT
            bx_start = hx + 15.0
            bx_end = t["cx"] - 4.0
            fx_svg.append(
                f'  <rect class="bolt" x="0" y="-1.5" width="14" height="3" rx="1.5" fill="{bolt_col}" filter="url(#cGlow)" '
                f'style="animation: bolt-{idx} {total_dur:.2f}s linear infinite;" />'
            )
            css_rules.append(
                f"      @keyframes bolt-{idx} {{\n"
                f"        0%, {max(0.0, t_fire - 0.15):.2f}% {{ opacity: 0; transform: translate({bx_start:.1f}px, {hy:.1f}px) scaleX(0.4); }}\n"
                f"        {t_fire:.2f}% {{ opacity: 1; transform: translate({bx_start:.1f}px, {hy:.1f}px) scaleX(1.1); }}\n"
                f"        {t_hit:.2f}% {{ opacity: 1; transform: translate({bx_end:.1f}px, {hy:.1f}px) scaleX(0.8); }}\n"
                f"        {min(99.9, t_hit + 0.35):.2f}%, 100% {{ opacity: 0; transform: translate({bx_end:.1f}px, {hy:.1f}px) scaleX(0.2); }}\n"
                f"      }}"
            )

            # 3) Impact Shockwave Ring + 4 Micro-Sparks bursting at exact target center (cx, cy)
            ring_col = CRIMSON if t["is_peak"] else CYAN_BRIGHT
            t_boom_end = min(99.5, t_hit + 2.2)
            fx_svg.append(
                f'  <g transform="translate({t["cx"]:.1f}, {t["cy"]:.1f})">\n'
                f'    <circle cx="0" cy="0" r="10" fill="none" stroke="{ring_col}" stroke-width="2" filter="url(#cGlow)" '
                f'style="animation: boom-{idx} {total_dur:.2f}s ease-out infinite;" />\n'
                f'    <g style="animation: spk-{idx} {total_dur:.2f}s ease-out infinite;">\n'
                f'      <line x1="-10" y1="-10" x2="-5" y2="-5" stroke="{TXT_WHITE}" stroke-width="1.4" stroke-linecap="round" />\n'
                f'      <line x1="10" y1="-10" x2="5" y2="-5" stroke="{ring_col}" stroke-width="1.4" stroke-linecap="round" />\n'
                f'      <line x1="-10" y1="10" x2="-5" y2="5" stroke="{ring_col}" stroke-width="1.4" stroke-linecap="round" />\n'
                f'      <line x1="10" y1="10" x2="5" y2="5" stroke="{TXT_WHITE}" stroke-width="1.4" stroke-linecap="round" />\n'
                f'    </g>\n'
                f'  </g>'
            )
            css_rules.append(
                f"      @keyframes boom-{idx} {{\n"
                f"        0%, {max(0.0, t_hit - 0.1):.2f}% {{ opacity: 0; transform: scale(0.2); }}\n"
                f"        {t_hit + 0.15:.2f}% {{ opacity: 1; transform: scale(0.65); }}\n"
                f"        {t_boom_end:.2f}%, 100% {{ opacity: 0; transform: scale(1.75); }}\n"
                f"      }}\n"
                f"      @keyframes spk-{idx} {{\n"
                f"        0%, {max(0.0, t_hit - 0.1):.2f}% {{ opacity: 0; transform: scale(0.3); }}\n"
                f"        {t_hit + 0.2:.2f}% {{ opacity: 1; transform: scale(0.85); }}\n"
                f"        {t_boom_end:.2f}%, 100% {{ opacity: 0; transform: scale(1.55); }}\n"
                f"      }}"
            )

        drone_kf.append(f"      92.50%, 100% {{ transform: translate({standby_x:.1f}px, {standby_y:.1f}px); }}")
        drone_anim_css = (
            f"      .sentinel-drone {{ animation: droneHunt {total_dur:.2f}s linear infinite; }}\n"
            f"      @keyframes droneHunt {{\n"
            + "\n".join(drone_kf)
            + "\n      }"
        )
    else:
        drone_anim_css = (
            f"      .sentinel-drone {{ transform: translate({standby_x:.1f}px, {standby_y:.1f}px); }}"
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 242" width="960" height="242" role="img" aria-label="Sentinel-01 Contribution Interceptor Matrix">
  <defs>
    <linearGradient id="dmBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#091122" />
      <stop offset="100%" stop-color="#050811" />
    </linearGradient>
    <linearGradient id="hullGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0D182E" />
      <stop offset="100%" stop-color="#1D3354" />
    </linearGradient>
    <linearGradient id="thrusterGrad" x1="1" y1="0" x2="0" y2="0">
      <stop offset="0%" stop-color="{CYAN_BRIGHT}" stop-opacity="0.95" />
      <stop offset="60%" stop-color="{CYAN}" stop-opacity="0.4" />
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0" />
    </linearGradient>
    <filter id="cGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2.2" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .thruster {{ animation: thrustPulse 0.35s ease-in-out infinite; }}
      @keyframes thrustPulse {{
        0%, 100% {{ opacity: 0.95; transform: scaleX(1); }}
        50% {{ opacity: 0.55; transform: scaleX(0.72); }}
      }}
{drone_anim_css}
{chr(10).join(css_rules)}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="241" rx="14" fill="url(#dmBg)" stroke="{BORDER}" stroke-width="1" />

  <rect x="24" y="18" width="4" height="15" rx="2" fill="{CYAN}" />
  <text x="36" y="30" class="mono" font-size="11.5" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.2">SENTINEL-01  //  CONTRIBUTION INTERCEPTOR MATRIX</text>
  <text x="936" y="30" text-anchor="end" class="mono" font-size="10.5" font-weight="600" fill="{CYAN_BRIGHT}" letter-spacing="0.8">LIVE TARGET LOCK [{n_t} NODES]</text>

{chr(10).join(months_svg)}
{chr(10).join(day_svg)}

  <!-- Base Empty Grid Sockets -->
{chr(10).join(base_cells_svg)}

  <!-- Destructible Active Contribution Nodes -->
{chr(10).join(active_rects_svg)}

  <!-- Synchronized Plasma Bolts & Shockwave Detonations -->
{chr(10).join(fx_svg)}

  <!-- Sleek Stealth Cyber-Interceptor Drone (No red vertical line) -->
  <g class="sentinel-drone">
    <!-- Dual Plasma Thruster Plumes -->
    <polygon class="thruster" points="-12,-3.5 -27,0 -12,3.5" fill="url(#thrusterGrad)" style="transform-origin: -12px 0px;" />
    <!-- Outer Swept Stealth Wings -->
    <polygon points="16,0 -4,-10 -14,-6 -8,0 -14,6 -4,10" fill="url(#hullGrad)" stroke="{CYAN_BRIGHT}" stroke-width="1.35" stroke-linejoin="round" filter="url(#cGlow)" />
    <!-- Inner Cockpit Ridge -->
    <polygon points="10,0 -2,-4.2 -6,0 -2,4.2" fill="#081529" stroke="{CYAN}" stroke-width="0.9" />
    <!-- Glowing Crimson Sensor Core & Cannon Tip -->
    <circle cx="1.5" cy="0" r="2.1" fill="{CRIMSON}" filter="url(#cGlow)" />
    <circle cx="16" cy="0" r="1.5" fill="{TXT_WHITE}" />
  </g>

  <line x1="24" y1="201" x2="936" y2="201" stroke="{BORDER_DIM}" stroke-width="1" />
  <text x="24" y="222" class="mono" font-size="10.5" fill="{TXT_SLATE}">CONTRIBUTIONS: <tspan fill="{TXT_WHITE}" font-weight="700">{total:,}</tspan>   •   TARGETS: <tspan fill="{CYAN_BRIGHT}" font-weight="700">{n_t}</tspan>   •   PEAK BURST: <tspan fill="{CRIMSON}" font-weight="700">{streak['peak_day']}</tspan>   •   BEST STREAK: <tspan fill="{TXT_WHITE}" font-weight="700">{streak['longest_len']}d</tspan></text>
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
        edges = (r.get("languages") or {}).get("edges") or []
        if edges:
            for edge in edges:
                lname = (edge.get("node") or {}).get("name")
                lsize = edge.get("size") or 0
                if lname and lsize > 0:
                    lang_counts[lname] = lang_counts.get(lname, 0) + lsize
        else:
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
    ranked = sorted(lang_counts.items(), key=lambda kv: kv[1], reverse=True)[:5]
    top_l_txt = f"TOP: {ranked[0][0].upper()} ({ranked[0][1] / tot_l * 100:.0f}%)" if ranked else "N/A"
    bx, bw = 42.0, 414.0
    seg_x = bx
    segs = []
    rows_l = []
    ry = 337
    r_step = 30 if len(ranked) <= 3 else (25 if len(ranked) == 4 else 21)
    for i, (ln, cnt) in enumerate(ranked):
        pct = (cnt / tot_l) * 100.0
        col = LANG_COLORS[i % len(LANG_COLORS)]
        sw = (cnt / tot_l) * bw
        segs.append(f'    <rect x="{seg_x:.1f}" y="308" width="{max(sw, 3.0):.1f}" height="8" fill="{col}" />')
        seg_x += sw
        fw = max(6.0, (pct / 100.0) * 268.0)
        rows_l.append(
            f'    <circle cx="47" cy="{ry - 3.5}" r="3.3" fill="{col}" />\n'
            f'    <text x="58" y="{ry}" class="mono" font-size="11" fill="{TXT_ICE}">{escape(ln)}</text>\n'
            f'    <rect x="148" y="{ry - 7.5}" width="264" height="6.5" rx="3.25" fill="{BORDER_DIM}" />\n'
            f'    <rect x="148" y="{ry - 7.5}" width="{fw:.1f}" height="6.5" rx="3.25" fill="{col}" />\n'
            f'    <text x="456" y="{ry}" text-anchor="end" class="mono" font-size="10.5" font-weight="700" fill="{col}">{pct:.1f}%</text>'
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


def build_flagship_card(
    num: str,
    tag: str,
    repo: str,
    lang: str,
    line1: str,
    line2: str,
    pills: list[str],
    accent: str,
    stars: int = 0,
    updated_rel: str = "active",
) -> str:
    is_red = accent == "crimson"
    acc = CRIMSON if is_red else CYAN
    acc_dim = CRIMSON_DIM if is_red else CYAN_DIM
    acc_brd = CRIMSON_BRD if is_red else CYAN_BRD

    lang_w = len(lang) * 6.8 + 26
    lang_x = 444 - lang_w

    pills_svg = []
    px = 24
    for i, p in enumerate(pills):
        pw = len(p) * 6.7 + 18
        bg = acc_dim if i == 0 else BG_ABYSS
        brd = acc_brd if i == 0 else BORDER
        fg = acc if i == 0 else TXT_SLATE
        pills_svg.append(
            f'  <rect x="{px:.0f}" y="114" width="{pw:.0f}" height="22" rx="6" fill="{bg}" stroke="{brd}" stroke-width="1" />\n'
            f'  <text x="{px + pw / 2:.1f}" y="128.5" text-anchor="middle" class="mono" font-size="10" fill="{fg}">{escape(p)}</text>'
        )
        px += pw + 8

    meta_right = f"★ {stars}  •  {updated_rel}  •  Explore ↗" if stars > 0 else f"Synced {updated_rel}  •  Explore ↗"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 468 178" width="468" height="178" role="img" aria-label="{escape(repo)}">
  <defs>
    <linearGradient id="cGrad_{num}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0E172B" />
      <stop offset="100%" stop-color="#060A14" />
    </linearGradient>
    <linearGradient id="tLine_{num}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{acc}" stop-opacity="0.9" />
      <stop offset="55%" stop-color="{acc}" stop-opacity="0.18" />
      <stop offset="100%" stop-color="{acc}" stop-opacity="0" />
    </linearGradient>
    <radialGradient id="cAura_{num}" cx="10%" cy="15%" r="48%">
      <stop offset="0%" stop-color="{acc}" stop-opacity="0.14" />
      <stop offset="100%" stop-color="{acc}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="cp_{num}">
      <rect x="0.5" y="0.5" width="467" height="177" rx="13" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>

  <g clip-path="url(#cp_{num})">
    <rect width="468" height="178" fill="url(#cGrad_{num})" />
    <rect width="468" height="178" fill="url(#cAura_{num})" />
    <rect x="0" y="0.5" width="310" height="2" fill="url(#tLine_{num})" />

    <text x="24" y="30" class="mono" font-size="10" font-weight="700" fill="{acc}" letter-spacing="1.1">{escape(num)} // {escape(tag)}</text>
    <rect x="{lang_x:.0f}" y="16" width="{lang_w:.0f}" height="22" rx="11" fill="{BG_ABYSS}" stroke="{BORDER}" stroke-width="1" />
    <circle cx="{lang_x + 12:.0f}" cy="27" r="3.2" fill="{acc}" />
    <text x="{lang_x + 21:.0f}" y="30.5" class="mono" font-size="10.5" fill="{TXT_ICE}">{escape(lang)}</text>

    <text x="24" y="58" class="sans" font-size="20" font-weight="800" fill="{TXT_WHITE}">{escape(repo)}</text>

    <text x="24" y="83" class="sans" font-size="12.5" fill="{TXT_SLATE}">{escape(line1)}</text>
    <text x="24" y="101" class="sans" font-size="12.5" fill="{TXT_SLATE}">{escape(line2)}</text>

{chr(10).join(pills_svg)}

    <line x1="24" y1="147" x2="444" y2="147" stroke="{BORDER_DIM}" stroke-width="1" />
    <text x="24" y="165" class="mono" font-size="10.5" fill="{TXT_MUTED}">{escape(USERNAME)}/{escape(repo)}</text>
    <text x="444" y="165" text-anchor="end" class="mono" font-size="10.5" font-weight="700" fill="{acc}">{escape(meta_right)}</text>
  </g>

  <rect x="0.5" y="0.5" width="467" height="177" rx="13" fill="none" stroke="{BORDER}" stroke-width="1" />
</svg>
'''


FLAGSHIP_SPECS = [
    (
        "card-vortex-pc.svg",
        "01",
        "SYSTEMS & VPN",
        "VortexVPN-PC",
        "Rust",
        "Full-system Windows VPN client built with Rust +",
        "Tauri v2, sing-box & Wintun zero-leak shield.",
        ["Rust + Tauri", "sing-box", "Wintun"],
        "cyan",
    ),
    (
        "card-vortex-mobile.svg",
        "02",
        "MOBILE NETWORK",
        "VortexVPN-Mobile",
        "Kotlin",
        "High-speed Android VPN client powered by Kotlin,",
        "Jetpack Compose, Xray-core & hev-socks5-tunnel.",
        ["Kotlin", "Xray-core", "Compose"],
        "crimson",
    ),
    (
        "card-cloud-ssd.svg",
        "03",
        "STORAGE ENGINE",
        "cloud-ssd-drive",
        "Python",
        "Mount Google Drive as a real local Windows SSD",
        "with pure M.2 RAM streaming & Union Pool.",
        ["WinFsp", "RAM Stream", "16x Sync"],
        "cyan",
    ),
    (
        "card-prompt-sentry.svg",
        "04",
        "AI SECURITY",
        "PromptSentry",
        "Python",
        "Production AI Security Gateway & LLM Firewall for",
        "real-time prompt injection & jailbreak defense.",
        ["LLM Firewall", "FastAPI", "OWASP AI"],
        "crimson",
    ),
    (
        "card-sentinel-log.svg",
        "05",
        "BLUE TEAM SIEM",
        "sentinel-log",
        "Python",
        "Production Security Log Intelligence Platform &",
        "SIEM engine with real-time threat detection rules.",
        ["SIEM", "Detection", "Telemetry"],
        "cyan",
    ),
    (
        "card-recon-nexus.svg",
        "06",
        "ASM & OSINT",
        "recon-nexus",
        "Python",
        "Attack Surface Management (ASM) & automated",
        "OSINT reconnaissance framework for red/blue ops.",
        ["OSINT", "ASM", "Recon"],
        "crimson",
    ),
]


def main() -> None:
    now = datetime.now(timezone.utc)
    user = fetch_graphql_profile()
    events = fetch_public_events()

    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    all_days = [d for w in weeks for d in w["contributionDays"]]
    streak = compute_streaks(all_days)

    repo_map = {r["name"]: r for r in user["repositories"]["nodes"]}

    outputs = {
        "cyber-interceptor-grid.svg": build_drone_matrix(weeks, cal["totalContributions"], streak),
        "telemetry-command.svg": build_telemetry_command(user, streak, events, now),
    }

    for fname, num, tag, repo, fallback_lang, l1, l2, pills, accent in FLAGSHIP_SPECS:
        rmeta = repo_map.get(repo, {})
        lang = (rmeta.get("primaryLanguage") or {}).get("name") or fallback_lang
        stars = rmeta.get("stargazerCount") or 0
        pushed = rmeta.get("pushedAt")
        rel = f"{format_rel(pushed, now)} ago" if pushed else "active"
        outputs[fname] = build_flagship_card(num, tag, repo, lang, l1, l2, pills, accent, stars, rel)

    for fname, content in outputs.items():
        (ASSETS_DIR / fname).write_text(content, encoding="utf-8")
        print(f"Generated assets/{fname} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
