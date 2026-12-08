"""Generate pure-tech Stealth Carbon & Tactical Crimson cybersecurity SVGs
for Thenuda Sahas (thenudasahas2008) GitHub profile README.
Zero academic/CV/certificate clutter - 100% security engineering & systems focus.
"""

from html import escape
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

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

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace"


def build_hero_cyber_ops() -> str:
    # Live network topology nodes on right side (x: 610..925, y: 58..248)
    nodes = [
        ("SIEM", 772, 148, True),
        ("IDS", 654, 96, False),
        ("WAF", 662, 206, False),
        ("LLM", 888, 96, False),
        ("PE", 886, 204, False),
        ("OSINT", 772, 66, False),
        ("AUTO", 772, 232, False),
    ]
    edges = [
        (654, 96, 772, 148),
        (662, 206, 772, 148),
        (888, 96, 772, 148),
        (886, 204, 772, 148),
        (772, 66, 772, 148),
        (772, 232, 772, 148),
        (654, 96, 772, 66),
        (772, 66, 888, 96),
        (654, 96, 662, 206),
        (888, 96, 886, 204),
        (662, 206, 772, 232),
        (772, 232, 886, 204),
    ]

    edge_svg = []
    for idx, (x1, y1, x2, y2) in enumerate(edges):
        is_core = idx < 6
        col = CRIMSON_BORDER if is_core else RULE
        dash = ' stroke-dasharray="4 4"' if not is_core else ""
        edge_svg.append(
            f'      <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{1.2 if is_core else 0.9}"{dash} />'
        )

    # Animated traveling crimson packets along core edges using SMIL animateMotion
    packets = [
        ("M 654 96 L 772 148", "2.6s", "0s"),
        ("M 888 96 L 772 148", "3.1s", "0.8s"),
        ("M 662 206 L 772 148", "2.9s", "1.4s"),
        ("M 772 148 L 886 204", "3.4s", "0.4s"),
        ("M 772 66 L 772 148", "2.4s", "1.1s"),
        ("M 772 232 L 772 148", "2.8s", "1.9s"),
    ]
    pkt_svg = []
    for path_d, dur, begin in packets:
        pkt_svg.append(
            f'''      <circle r="2.6" fill="{CRIMSON_BRIGHT}" filter="url(#redGlow)">
        <animateMotion dur="{dur}" begin="{begin}" repeatCount="indefinite" path="{path_d}" />
      </circle>'''
        )

    node_svg = []
    for label, nx, ny, is_hub in nodes:
        if is_hub:
            node_svg.append(
                f'''      <circle cx="{nx}" cy="{ny}" r="28" fill="{CRIMSON_DIM}" stroke="{CRIMSON_BRIGHT}" stroke-width="1.8" filter="url(#redGlow)" />
      <circle cx="{nx}" cy="{ny}" r="36" fill="none" stroke="{CRIMSON}" stroke-width="0.9" stroke-dasharray="6 6" class="hub-spin" />
      <text x="{nx}" y="{ny + 4}" text-anchor="middle" class="mono" font-size="11" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1">{label}</text>'''
            )
        else:
            node_svg.append(
                f'''      <rect x="{nx - 24}" y="{ny - 12}" width="48" height="24" rx="6" fill="{CARBON_PANEL}" stroke="{RULE_LIGHT}" stroke-width="1" />
      <text x="{nx}" y="{ny + 3.5}" text-anchor="middle" class="mono" font-size="9.5" font-weight="600" fill="{TXT_SILVER}" letter-spacing="0.6">{label}</text>'''
            )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 296" width="960" height="296" role="img" aria-label="Thenuda Sahas - Cybersecurity and Security Engineering">
  <defs>
    <linearGradient id="hBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0E1015" />
      <stop offset="55%" stop-color="#090A0D" />
      <stop offset="100%" stop-color="#060709" />
    </linearGradient>
    <linearGradient id="topCrim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0.95" />
      <stop offset="45%" stop-color="{CRIMSON_BRIGHT}" stop-opacity="0.45" />
      <stop offset="100%" stop-color="{CRIMSON}" stop-opacity="0" />
    </linearGradient>
    <radialGradient id="hubAura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0.22" />
      <stop offset="60%" stop-color="{CRIMSON}" stop-opacity="0.04" />
      <stop offset="100%" stop-color="{CRIMSON}" stop-opacity="0" />
    </radialGradient>
    <pattern id="microDot" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1" cy="1" r="0.8" fill="#20232C" />
    </pattern>
    <filter id="redGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2.8" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <clipPath id="hClip">
      <rect x="0.5" y="0.5" width="959" height="295" rx="12" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .pulse {{ animation: p 2.1s ease-in-out infinite; }}
      .blink {{ animation: b 1.05s step-end infinite; }}
      .hub-spin {{ transform-origin: 772px 148px; animation: spin 24s linear infinite; }}
      @keyframes p {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.3; }}
      }}
      @keyframes b {{
        0%, 50% {{ opacity: 1; }}
        51%, 100% {{ opacity: 0; }}
      }}
      @keyframes spin {{
        from {{ transform: rotate(0deg); }}
        to {{ transform: rotate(360deg); }}
      }}
    </style>
  </defs>

  <g clip-path="url(#hClip)">
    <rect width="960" height="296" fill="url(#hBg)" />
    <rect width="960" height="296" fill="url(#microDot)" opacity="0.9" />
    <rect x="0" y="0" width="960" height="2.5" fill="url(#topCrim)" />

    <!-- Right Topology Ambient Glow -->
    <circle cx="772" cy="148" r="145" fill="url(#hubAura)" />

    <!-- Top Minimalist Status Bar -->
    <rect x="0" y="2.5" width="960" height="34" fill="#0C0E13" />
    <line x1="0" y1="36.5" x2="960" y2="36.5" stroke="{RULE}" stroke-width="1" />

    <circle class="pulse" cx="26" cy="19.5" r="3.5" fill="{CRIMSON_BRIGHT}" filter="url(#redGlow)" />
    <text x="38" y="23" class="mono" font-size="10.5" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.4">SYSTEM.ONLINE</text>
    <text x="150" y="23" class="mono" font-size="10.5" fill="{RULE_LIGHT}">|</text>
    <text x="164" y="23" class="mono" font-size="10.5" fill="{TXT_MUTED}" letter-spacing="1">HANDLE: <tspan fill="{TXT_SILVER}">@thenudasahas2008</tspan></text>

    <text x="936" y="23" text-anchor="end" class="mono" font-size="10" fill="{TXT_MUTED}" letter-spacing="1">SRI LANKA  •  UTC+05:30</text>

    <!-- Left Bold Identity Block (Zero Academic / CV Clutter) -->
    <text x="38" y="78" class="mono" font-size="11" font-weight="600" fill="{CRIMSON_BRIGHT}" letter-spacing="1.5">&gt; CYBERSECURITY  •  SECURITY ENGINEERING  •  AUTOMATION</text>

    <text x="36" y="138" class="sans" font-size="52" font-weight="800" fill="{TXT_WHITE}" letter-spacing="2">THENUDA</text>
    <text x="36" y="188" class="sans" font-size="46" font-weight="700" fill="{TXT_SILVER}" letter-spacing="2">SAHAS<tspan class="blink" fill="{CRIMSON_BRIGHT}">_</tspan></text>

    <text x="38" y="218" class="sans" font-size="14" fill="{TXT_MUTED}">Building defensive security engines, packet analyzers, AI firewalls &amp; 24/7 systems.</text>

    <!-- Bottom Pure-Engineering Telemetry Ticker -->
    <line x1="38" y1="242" x2="588" y2="242" stroke="{RULE}" stroke-width="1" />
    <text x="38" y="264" class="mono" font-size="10.5" fill="{TXT_MUTED}">ARSENAL: <tspan fill="{TXT_WHITE}" font-weight="600">11 SECURITY TOOLS</tspan>   <tspan fill="{CRIMSON}">/</tspan>   CORE: <tspan fill="{TXT_SILVER}">PYTHON • NODE • C#</tspan>   <tspan fill="{CRIMSON}">/</tspan>   <tspan fill="{CRIMSON_BRIGHT}">thenudasahas.site</tspan></text>

    <!-- Subtle Vertical Separator -->
    <line x1="612" y1="54" x2="612" y2="274" stroke="{RULE_DIM}" stroke-width="1" stroke-dasharray="3 4" />

    <!-- Right Interactive-Style Live Security Mesh Topology -->
    <g>
{chr(10).join(edge_svg)}
{chr(10).join(pkt_svg)}
{chr(10).join(node_svg)}
      <text x="772" y="274" text-anchor="middle" class="mono" font-size="9.5" fill="{TXT_DIM}" letter-spacing="1.3">ACTIVE DEFENSE MESH  //  LIVE PACKET FLOW</text>
    </g>
  </g>

  <rect x="0.5" y="0.5" width="959" height="295" rx="12" fill="none" stroke="{RULE}" stroke-width="1" />
</svg>
'''


def build_defense_architecture() -> str:
    stages = [
        ("01", "RECON & ASM", ["recon-nexus", "threat-lens-cve"], "Attack surface & CVE intel"),
        ("02", "EDGE & AI GUARD", ["api-shield-waf", "PromptSentry"], "API WAF & LLM firewall"),
        ("03", "NET & DECEPTION", ["packet-sentry-ids", "canary-vault"], "Packet IDS & honeytokens"),
        ("04", "TRIAGE & CLOUD", ["mal-triage-sandbox", "vault-guard-secrets", "cloud-posture-audit"], "PE malware, secrets & IAM"),
        ("05", "SIEM & CRYPTO", ["sentinel-log", "Password-Strength"], "Log SIEM & entropy audit"),
    ]

    col_w = 172
    gap = 13
    start_x = 24
    nodes_svg = []

    for idx, (num, title, repos, sub) in enumerate(stages):
        x = start_x + idx * (col_w + gap)
        cx = x + col_w / 2.0
        is_end = idx == 4

        repo_rows = []
        ry = 148
        for r in repos:
            is_hi = r in ("PromptSentry", "sentinel-log")
            bg = CRIMSON_DIM if is_hi else CARBON_VOID
            brd = CRIMSON_BORDER if is_hi else RULE
            fg = TXT_WHITE if is_hi else TXT_SILVER
            repo_rows.append(
                f'    <rect x="{x + 10}" y="{ry}" width="{col_w - 20}" height="24" rx="5" fill="{bg}" stroke="{brd}" stroke-width="1" />\n'
                f'    <circle cx="{x + 21}" cy="{ry + 12}" r="2.2" fill="{CRIMSON_BRIGHT if is_hi else TXT_MUTED}" />\n'
                f'    <text x="{x + 30}" y="{ry + 15.5}" class="mono" font-size="10" fill="{fg}">{escape(r)}</text>'
            )
            ry += 30

        nodes_svg.append(
            f'''  <g>
    <circle cx="{cx:.1f}" cy="76" r="13" fill="{CARBON_BASE}" stroke="{CRIMSON if is_end else RULE_LIGHT}" stroke-width="1.6" />
    <text x="{cx:.1f}" y="80" text-anchor="middle" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT if is_end else TXT_WHITE}">{num}</text>
    <line x1="{cx:.1f}" y1="89" x2="{cx:.1f}" y2="108" stroke="{RULE_LIGHT}" stroke-width="1" stroke-dasharray="2 2" />

    <rect x="{x}" y="108" width="{col_w}" height="154" rx="8" fill="url(#stageCard)" stroke="{CRIMSON_BORDER if is_end else RULE}" stroke-width="1" />
    <rect x="{x}" y="108" width="{col_w}" height="2" rx="1" fill="{CRIMSON if is_end else RULE_LIGHT}" />
    <text x="{x + 12}" y="127" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT if is_end else TXT_WHITE}" letter-spacing="0.6">{escape(title)}</text>
    <text x="{x + 12}" y="140" class="sans" font-size="9.5" fill="{TXT_MUTED}">{escape(sub)}</text>
{chr(10).join(repo_rows)}
  </g>'''
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 286" width="960" height="286" role="img" aria-label="5-Stage Cyber Defense Pipeline">
  <defs>
    <linearGradient id="archBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0D0F14" />
      <stop offset="100%" stop-color="#08090C" />
    </linearGradient>
    <linearGradient id="stageCard" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#13161E" />
      <stop offset="100%" stop-color="#0C0E13" />
    </linearGradient>
    <linearGradient id="pulseBeam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0" />
      <stop offset="70%" stop-color="{CRIMSON_BRIGHT}" stop-opacity="0.95" />
      <stop offset="100%" stop-color="{TXT_WHITE}" stop-opacity="1" />
    </linearGradient>
    <filter id="pktGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.2" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <clipPath id="spineClip">
      <rect x="110" y="68" width="740" height="16" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .pkt {{ animation: flowAnim 5.5s linear infinite; }}
      @keyframes flowAnim {{
        0% {{ transform: translateX(-80px); }}
        100% {{ transform: translateX(780px); }}
      }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="285" rx="12" fill="url(#archBg)" stroke="{RULE}" stroke-width="1" />

  <rect x="24" y="18" width="4" height="14" rx="1" fill="{CRIMSON}" />
  <text x="36" y="29" class="mono" font-size="11" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.2">DEFENSE-IN-DEPTH PIPELINE  //  11 OPEN-SOURCE SECURITY REPOS MAPPED</text>
  <text x="936" y="29" text-anchor="end" class="mono" font-size="10" fill="{CRIMSON_BRIGHT}" letter-spacing="0.8">5 KILL-CHAIN STAGES</text>

  <line x1="110" y1="76" x2="850" y2="76" stroke="{RULE_LIGHT}" stroke-width="1.5" />
  <g clip-path="url(#spineClip)">
    <rect class="pkt" x="110" y="74.5" width="72" height="3" rx="1.5" fill="url(#pulseBeam)" filter="url(#pktGlow)" />
  </g>

{chr(10).join(nodes_svg)}
</svg>
'''


def build_flagship_card(
    index: str,
    tag: str,
    repo: str,
    lang: str,
    line1: str,
    line2: str,
    pills: list[str],
    visual: str,
) -> str:
    pill_svg = []
    px = 22
    for i, p in enumerate(pills):
        pw = len(p) * 6.5 + 16
        bg = CRIMSON_DIM if i == 0 else CARBON_VOID
        brd = CRIMSON_BORDER if i == 0 else RULE
        fg = CRIMSON_BRIGHT if i == 0 else TXT_MUTED
        pill_svg.append(
            f'  <rect x="{px:.0f}" y="128" width="{pw:.0f}" height="21" rx="4" fill="{bg}" stroke="{brd}" stroke-width="1" />\n'
            f'  <text x="{px + pw / 2:.1f}" y="142" text-anchor="middle" class="mono" font-size="9.5" fill="{fg}">{escape(p)}</text>'
        )
        px += pw + 7

    # Crisp mini embedded technical schematic on right side of flagship card
    if visual == "siem":
        bars = [18, 32, 22, 46, 28, 56, 38, 26]
        mini_items = []
        for bi, bh in enumerate(bars):
            bx = 342 + bi * 13
            by = 110 - bh
            col = CRIMSON_BRIGHT if bi == 5 else "#2B2F3A"
            mini_items.append(
                f'  <rect x="{bx}" y="{by}" width="8" height="{bh}" rx="2" fill="{col}" />'
            )
        mini = (
            f'  <rect x="330" y="34" width="118" height="86" rx="8" fill="{CARBON_VOID}" stroke="{RULE}" stroke-width="1" />\n'
            f'  <text x="342" y="48" class="mono" font-size="8" fill="{TXT_DIM}">ALERT STREAM</text>\n'
            + "\n".join(mini_items)
        )
    else:
        # AI firewall filter gate diagram
        mini = f'''  <rect x="330" y="34" width="118" height="86" rx="8" fill="{CARBON_VOID}" stroke="{RULE}" stroke-width="1" />
  <text x="342" y="48" class="mono" font-size="8" fill="{TXT_DIM}">PROMPT FILTER</text>
  <line x1="342" y1="66" x2="380" y2="66" stroke="{TXT_MUTED}" stroke-width="1.3" />
  <line x1="342" y1="82" x2="380" y2="82" stroke="{CRIMSON_BRIGHT}" stroke-width="1.5" />
  <line x1="342" y1="98" x2="380" y2="98" stroke="{TXT_MUTED}" stroke-width="1.3" />
  <rect x="382" y="56" width="14" height="52" rx="3" fill="{CRIMSON_DIM}" stroke="{CRIMSON_BRIGHT}" stroke-width="1.2" />
  <line x1="398" y1="66" x2="436" y2="66" stroke="{TXT_SILVER}" stroke-width="1.3" />
  <line x1="398" y1="98" x2="436" y2="98" stroke="{TXT_SILVER}" stroke-width="1.3" />
  <text x="417" y="85" text-anchor="middle" class="mono" font-size="8" font-weight="700" fill="{CRIMSON_BRIGHT}">BLOCK</text>'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 468 196" width="468" height="196" role="img" aria-label="{escape(repo)}">
  <defs>
    <linearGradient id="flBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#13161E" />
      <stop offset="100%" stop-color="#0A0B0F" />
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="467" height="195" rx="11" fill="url(#flBg)" stroke="{RULE}" stroke-width="1" />
  <rect x="22" y="0.5" width="66" height="2" rx="1" fill="{CRIMSON_BRIGHT}" />

  <text x="22" y="28" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT}" letter-spacing="1">{escape(index)} // {escape(tag)}</text>
  <text x="22" y="56" class="sans" font-size="20" font-weight="800" fill="{TXT_WHITE}">{escape(repo)}</text>

  <text x="22" y="84" class="sans" font-size="12" fill="{TXT_SILVER}">{escape(line1)}</text>
  <text x="22" y="102" class="sans" font-size="12" fill="{TXT_MUTED}">{escape(line2)}</text>

{mini}

{chr(10).join(pill_svg)}

  <line x1="22" y1="162" x2="446" y2="162" stroke="{RULE_DIM}" stroke-width="1" />
  <text x="22" y="180" class="mono" font-size="10" fill="{TXT_DIM}">thenudasahas2008/{escape(repo)}  •  {escape(lang)}</text>
  <text x="446" y="180" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT}">INSPECT ↗</text>
</svg>
'''


def build_bento_card(
    index: str,
    stage: str,
    repo: str,
    lang: str,
    line1: str,
    line2: str,
    tags: list[str],
) -> str:
    tag_svg = []
    tx = 18
    for i, t in enumerate(tags):
        tw = len(t) * 6.4 + 14
        bg = CRIMSON_DIM if i == 0 else CARBON_VOID
        brd = CRIMSON_BORDER if i == 0 else RULE
        fg = CRIMSON_BRIGHT if i == 0 else TXT_MUTED
        tag_svg.append(
            f'  <rect x="{tx:.0f}" y="118" width="{tw:.0f}" height="20" rx="4" fill="{bg}" stroke="{brd}" stroke-width="1" />\n'
            f'  <text x="{tx + tw / 2:.1f}" y="131.5" text-anchor="middle" class="mono" font-size="9.5" fill="{fg}">{escape(t)}</text>'
        )
        tx += tw + 6

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 310 182" width="310" height="182" role="img" aria-label="{escape(repo)}">
  <defs>
    <linearGradient id="bBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#12141B" />
      <stop offset="100%" stop-color="#0A0B0F" />
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="309" height="181" rx="10" fill="url(#bBg)" stroke="{RULE}" stroke-width="1" />
  <rect x="18" y="0.5" width="40" height="2" rx="1" fill="{CRIMSON}" />

  <text x="18" y="27" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT}" letter-spacing="0.9">{escape(index)} // {escape(stage)}</text>
  <text x="292" y="27" text-anchor="end" class="mono" font-size="10" fill="{TXT_MUTED}">{escape(lang)}</text>

  <text x="18" y="54" class="sans" font-size="16.5" font-weight="700" fill="{TXT_WHITE}">{escape(repo)}</text>
  <line x1="18" y1="65" x2="292" y2="65" stroke="{RULE_DIM}" stroke-width="1" />

  <text x="18" y="85" class="sans" font-size="11.5" fill="{TXT_SILVER}">{escape(line1)}</text>
  <text x="18" y="102" class="sans" font-size="11.5" fill="{TXT_MUTED}">{escape(line2)}</text>

{chr(10).join(tag_svg)}

  <line x1="18" y1="149" x2="292" y2="149" stroke="{RULE_DIM}" stroke-width="1" />
  <text x="18" y="167" class="mono" font-size="9.5" fill="{TXT_DIM}">thenudasahas2008/{escape(repo)}</text>
  <text x="292" y="167" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT}">SOURCE ↗</text>
</svg>
'''


def build_wide_utility_banner() -> str:
    specs = ["Auto-Detection", "Standalone Windows .exe", "C# & Node.js", "Background Runner"]
    spec_svg = []
    sx = 524
    for i, s in enumerate(specs):
        sw = len(s) * 6.2 + 16
        if sx + sw > 936:
            break
        bg = CRIMSON_DIM if i == 0 else CARBON_VOID
        brd = CRIMSON_BORDER if i == 0 else RULE
        fg = CRIMSON_BRIGHT if i == 0 else TXT_SILVER
        spec_svg.append(
            f'  <rect x="{sx:.0f}" y="44" width="{sw:.0f}" height="24" rx="5" fill="{bg}" stroke="{brd}" stroke-width="1" />\n'
            f'  <text x="{sx + sw / 2:.1f}" y="59.5" text-anchor="middle" class="mono" font-size="9.5" fill="{fg}">{escape(s)}</text>'
        )
        sx += sw + 7

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 112" width="960" height="112" role="img" aria-label="DiscordAllQuestCompleter Featured Utility">
  <defs>
    <linearGradient id="uBg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#141720" />
      <stop offset="100%" stop-color="#0B0C10" />
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="111" rx="11" fill="url(#uBg)" stroke="{RULE}" stroke-width="1" />
  <rect x="0.5" y="18" width="3.5" height="76" rx="1.5" fill="{CRIMSON_BRIGHT}" />

  <text x="24" y="28" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT}" letter-spacing="1">06 // PINNED WINDOWS AUTOMATION UTILITY</text>
  <text x="24" y="56" class="sans" font-size="20" font-weight="800" fill="{TXT_WHITE}">DiscordAllQuestCompleter</text>
  <text x="24" y="79" class="sans" font-size="12.5" fill="{TXT_SILVER}">Standalone Windows desktop utility that automatically detects and completes Discord Quests with zero-setup execution.</text>

  <!-- Right Spec Strip & Inspect Link -->
{chr(10).join(spec_svg)}
  <text x="936" y="94" text-anchor="end" class="mono" font-size="10.5" font-weight="700" fill="{CRIMSON_BRIGHT}">github.com/thenudasahas2008/DiscordAllQuestCompleter  ↗</text>
</svg>
'''


def build_tech_arsenal() -> str:
    tracks = [
        (
            "01 // SECURITY & ANALYSIS",
            ["Kali Linux", "Wireshark", "Packet Inspection", "PE Static Analysis", "SIEM Rules", "API WAF", "LLM Firewalls", "OSINT / ASM", "Honeytokens"],
        ),
        (
            "02 // LANGUAGES & RUNTIMES",
            ["Python 3", "TypeScript", "JavaScript", "Node.js", "C# (.NET)", "FastAPI", "React", "Bash", "PowerShell", "SQL"],
        ),
        (
            "03 // INFRASTRUCTURE & LABS",
            ["Linux Hardening", "Docker", "VMware Labs", "PostgreSQL", "Supabase", "Git & Actions", "Render Cloud", "Windows Internals"],
        ),
    ]

    rows_svg = []
    ry = 54
    for heading, items in tracks:
        chips = []
        cx = 236
        for i, item in enumerate(items):
            cw = len(item) * 6.6 + 18
            if cx + cw > 926:
                break
            is_first = i == 0
            bg = CRIMSON_DIM if is_first else CARBON_VOID
            brd = CRIMSON_BORDER if is_first else RULE
            fg = CRIMSON_BRIGHT if is_first else TXT_SILVER
            chips.append(
                f'    <rect x="{cx:.0f}" y="{ry + 11}" width="{cw:.0f}" height="24" rx="5" fill="{bg}" stroke="{brd}" stroke-width="1" />\n'
                f'    <text x="{cx + cw / 2:.1f}" y="{ry + 26.5}" text-anchor="middle" class="mono" font-size="10" fill="{fg}">{escape(item)}</text>'
            )
            cx += cw + 7

        rows_svg.append(
            f'''  <rect x="24" y="{ry}" width="912" height="46" rx="8" fill="{CARBON_PANEL}" stroke="{RULE}" stroke-width="1" />
  <rect x="24" y="{ry + 11}" width="3" height="24" rx="1.5" fill="{CRIMSON}" />
  <text x="40" y="{ry + 27}" class="mono" font-size="10.5" font-weight="700" fill="{TXT_WHITE}" letter-spacing="0.8">{escape(heading)}</text>
{chr(10).join(chips)}'''
        )
        ry += 56

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 232" width="960" height="232" role="img" aria-label="Technical Arsenal and Security Lab Stack">
  <defs>
    <linearGradient id="arBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0D0F14" />
      <stop offset="100%" stop-color="#08090C" />
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="231" rx="12" fill="url(#arBg)" stroke="{RULE}" stroke-width="1" />

  <rect x="24" y="18" width="4" height="14" rx="1" fill="{CRIMSON}" />
  <text x="36" y="29" class="mono" font-size="11" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.2">TECHNICAL ARSENAL  //  SECURITY TOOLING, LANGUAGES &amp; LABS</text>
  <text x="936" y="29" text-anchor="end" class="mono" font-size="10" fill="{TXT_MUTED}" letter-spacing="0.8">PRODUCTION STACK</text>

{chr(10).join(rows_svg)}
</svg>
'''


def build_dossier_footer() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 78" width="960" height="78" role="img" aria-label="Thenuda Sahas Footer">
  <defs>
    <linearGradient id="fLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0" />
      <stop offset="50%" stop-color="{CRIMSON_BRIGHT}" stop-opacity="0.85" />
      <stop offset="100%" stop-color="{CRIMSON}" stop-opacity="0" />
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="77" rx="10" fill="{CARBON_BASE}" stroke="{RULE}" stroke-width="1" />
  <rect x="140" y="0.5" width="680" height="1.5" fill="url(#fLine)" />

  <rect x="24" y="24" width="3" height="30" rx="1" fill="{CRIMSON}" />
  <text x="38" y="37" class="mono" font-size="11.5" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.2">THENUDA SAHAS  //  @thenudasahas2008</text>
  <text x="38" y="53" class="mono" font-size="10" fill="{TXT_MUTED}" letter-spacing="0.9">BREAK  •  ANALYZE  •  BUILD  •  DEFEND</text>

  <text x="936" y="37" text-anchor="end" class="mono" font-size="11" font-weight="600" fill="{CRIMSON_BRIGHT}" letter-spacing="0.8">thenudasahas.site</text>
  <text x="936" y="53" text-anchor="end" class="mono" font-size="9.5" fill="{TXT_DIM}" letter-spacing="0.9">CYBERSECURITY &amp; SYSTEMS  •  SRI LANKA</text>
</svg>
'''


def main() -> None:
    files = {
        "hero-cyber-ops.svg": build_hero_cyber_ops(),
        "defense-architecture.svg": build_defense_architecture(),
        "flagship-sentinel-log.svg": build_flagship_card(
            "01",
            "FLAGSHIP SIEM",
            "sentinel-log",
            "Python",
            "Security log intelligence platform and SIEM",
            "with real-time threat rules & incident dossiers.",
            ["SIEM", "Threat Rules", "Real-Time"],
            "siem",
        ),
        "flagship-prompt-sentry.svg": build_flagship_card(
            "02",
            "FLAGSHIP AI FIREWALL",
            "PromptSentry",
            "Python",
            "AI security gateway and LLM firewall engineered",
            "for live prompt injection & jailbreak defense.",
            ["LLM Guard", "FastAPI", "Heuristics"],
            "llm",
        ),
        "bento-packet-sentry.svg": build_bento_card(
            "03",
            "NETWORK IDS",
            "packet-sentry-ids",
            "Python",
            "Light-speed network packet analyzer and",
            "anomaly intrusion detection engine.",
            ["IDS", "Packet Audit", "TCP/IP"],
        ),
        "bento-mal-triage.svg": build_bento_card(
            "04",
            "PE TRIAGE",
            "mal-triage-sandbox",
            "Python",
            "Static file & Portable Executable (PE) binary",
            "inspector with 0-100 composite risk scoring.",
            ["PE Analysis", "Static", "Verdicts"],
        ),
        "bento-api-shield.svg": build_bento_card(
            "05",
            "API WAF",
            "api-shield-waf",
            "Python",
            "Reverse proxy API gateway combining behavioral",
            "rate limiting with WAF protection.",
            ["WAF", "Proxy", "Rate Limiter"],
        ),
        "wide-quest-completer.svg": build_wide_utility_banner(),
        "tech-arsenal.svg": build_tech_arsenal(),
        "dossier-footer.svg": build_dossier_footer(),
    }

    for fname, content in files.items():
        (ASSETS_DIR / fname).write_text(content, encoding="utf-8")
        print(f"Generated assets/{fname} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
