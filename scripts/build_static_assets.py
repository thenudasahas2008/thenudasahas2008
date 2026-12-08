"""Generate upgraded v2 Obsidian-Glass & Tactical Emerald cybersecurity SVGs
for Thenuda Sahas (thenudasahas2008) GitHub profile README.
"""

from html import escape
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# Disciplined Obsidian-Glass & Tactical Emerald/Teal Palette (zero rainbow noise)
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

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace"


def build_hero_dossier() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 278" width="960" height="278" role="img" aria-label="Thenuda Sahas - Cybersecurity and Digital Forensics Profile">
  <defs>
    <linearGradient id="voidBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0A111A" />
      <stop offset="52%" stop-color="#060A0F" />
      <stop offset="100%" stop-color="#05080D" />
    </linearGradient>
    <linearGradient id="nameAccent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{MINT}" />
      <stop offset="100%" stop-color="{TEAL}" />
    </linearGradient>
    <linearGradient id="shieldStroke" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{MINT}" />
      <stop offset="100%" stop-color="{TEAL}" />
    </linearGradient>
    <linearGradient id="topSheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0" />
      <stop offset="28%" stop-color="{MINT}" stop-opacity="0.65" />
      <stop offset="72%" stop-color="{TEAL}" stop-opacity="0.45" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="accentRule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{MINT}" stop-opacity="0.95" />
      <stop offset="50%" stop-color="{TEAL}" stop-opacity="0.55" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="radarBeam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0" />
      <stop offset="50%" stop-color="{MINT}" stop-opacity="0.065" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="radarCone" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{MINT}" stop-opacity="0.28" />
      <stop offset="100%" stop-color="{TEAL}" stop-opacity="0" />
    </linearGradient>
    <radialGradient id="crestAura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0.24" />
      <stop offset="55%" stop-color="{TEAL}" stop-opacity="0.07" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="leftAura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0.11" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0" />
    </radialGradient>
    <pattern id="microGrid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="#111B28" stroke-width="0.7" />
    </pattern>
    <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3.2" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
    <clipPath id="heroClip">
      <rect x="0.5" y="0.5" width="959" height="277" rx="14" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .pulse {{ animation: pulseAnim 2.4s ease-in-out infinite; }}
      .ring-cw {{ transform-origin: 786px 142px; animation: spinCW 26s linear infinite; }}
      .ring-ccw {{ transform-origin: 786px 142px; animation: spinCCW 18s linear infinite; }}
      .radar-rot {{ transform-origin: 786px 142px; animation: spinCW 6.5s linear infinite; }}
      .sweep {{ animation: sweepAnim 10s linear infinite; }}
      .drift-a {{ animation: driftA 7s ease-in-out infinite; }}
      .drift-b {{ animation: driftB 9s ease-in-out infinite; }}
      @keyframes pulseAnim {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
      @keyframes spinCW {{
        from {{ transform: rotate(0deg); }}
        to {{ transform: rotate(360deg); }}
      }}
      @keyframes spinCCW {{
        from {{ transform: rotate(360deg); }}
        to {{ transform: rotate(0deg); }}
      }}
      @keyframes sweepAnim {{
        0% {{ transform: translateX(-260px); }}
        100% {{ transform: translateX(1080px); }}
      }}
      @keyframes driftA {{
        0%, 100% {{ transform: translateY(0px); opacity: 0.55; }}
        50% {{ transform: translateY(-6px); opacity: 0.95; }}
      }}
      @keyframes driftB {{
        0%, 100% {{ transform: translateY(0px); opacity: 0.35; }}
        50% {{ transform: translateY(7px); opacity: 0.8; }}
      }}
    </style>
  </defs>

  <g clip-path="url(#heroClip)">
    <!-- Deep Abyss Base & Atmospheric Lighting -->
    <rect width="960" height="278" fill="url(#voidBg)" />
    <rect width="960" height="278" fill="url(#microGrid)" opacity="0.8" />
    <ellipse cx="190" cy="128" rx="260" ry="130" fill="url(#leftAura)" />
    <circle cx="786" cy="142" r="142" fill="url(#crestAura)" />

    <!-- Animated Subtle Horizontal Radar Sweep -->
    <rect class="sweep" x="0" y="0" width="220" height="278" fill="url(#radarBeam)" />

    <!-- Ambient Floating Telemetry Particles -->
    <circle class="drift-a" cx="624" cy="78" r="1.8" fill="{MINT}" />
    <circle class="drift-b" cx="658" cy="210" r="1.5" fill="{TEAL}" />
    <circle class="drift-a" cx="908" cy="92" r="1.6" fill="{MINT}" />
    <circle class="drift-b" cx="590" cy="146" r="1.3" fill="{TEXT_MUTED}" />

    <!-- Top Status HUD Rail -->
    <rect x="0" y="0" width="960" height="36" fill="#0A1019" opacity="0.94" />
    <line x1="0" y1="36" x2="960" y2="36" stroke="{BORDER}" stroke-width="1" />
    <rect x="140" y="0.5" width="680" height="1.5" fill="url(#topSheen)" />

    <circle class="pulse" cx="28" cy="18" r="4" fill="{MINT}" filter="url(#softGlow)" />
    <text x="41" y="22" class="mono" font-size="10.5" font-weight="600" fill="{MINT}" letter-spacing="1.3">ONLINE</text>
    <text x="95" y="22" class="mono" font-size="11" fill="{BORDER_LIGHT}">|</text>
    <text x="109" y="22" class="mono" font-size="10.5" fill="{TEXT_SECONDARY}" letter-spacing="0.9">NODE // LK-SOC-01</text>
    <text x="242" y="22" class="mono" font-size="11" fill="{BORDER_LIGHT}">|</text>
    <text x="256" y="22" class="mono" font-size="10.5" fill="{TEXT_SECONDARY}" letter-spacing="0.9">CERT // CWFE-00411</text>
    <text x="932" y="22" text-anchor="end" class="mono" font-size="10.5" fill="{TEXT_MUTED}" letter-spacing="1">SRI LANKA  •  UTC+05:30</text>

    <!-- Corner Precision Brackets -->
    <path d="M 18 62 L 18 50 L 30 50" fill="none" stroke="{MINT}" stroke-width="1.4" opacity="0.7" />
    <path d="M 18 246 L 18 258 L 30 258" fill="none" stroke="{MINT}" stroke-width="1.4" opacity="0.7" />
    <path d="M 942 62 L 942 50 L 930 50" fill="none" stroke="{MINT}" stroke-width="1.4" opacity="0.7" />
    <path d="M 942 246 L 942 258 L 930 258" fill="none" stroke="{MINT}" stroke-width="1.4" opacity="0.7" />

    <!-- Eyebrow Pill -->
    <rect x="44" y="60" width="298" height="24" rx="12" fill="{EMERALD_DIM}" stroke="{EMERALD_BORDER}" stroke-width="1" />
    <circle class="pulse" cx="59" cy="72" r="3" fill="{MINT}" />
    <text x="71" y="76" class="mono" font-size="10.5" font-weight="600" fill="{MINT}" letter-spacing="1.2">CYBERSECURITY &amp; DIGITAL FORENSICS</text>

    <!-- Main Bold Display Typography -->
    <text x="42" y="137" class="sans" font-size="48" font-weight="800" fill="{TEXT_WHITE}" letter-spacing="1.6">THENUDA <tspan fill="url(#nameAccent)">SAHAS</tspan></text>

    <!-- Crisp Subtitle -->
    <text x="44" y="168" class="sans" font-size="15.5" font-weight="400" fill="{TEXT_PRIMARY}" opacity="0.9">Security Engineering  <tspan fill="{MINT}">•</tspan>  DFIR &amp; Web Forensics  <tspan fill="{MINT}">•</tspan>  Network &amp; AI Defense</text>

    <!-- Glowing Accent Rule -->
    <rect x="44" y="186" width="560" height="2" rx="1" fill="url(#accentRule)" />

    <!-- Glassmorphic Spec Pills -->
    <g transform="translate(44, 206)">
      <rect x="0" y="0" width="218" height="30" rx="7" fill="{BG_ELEVATED}" stroke="{BORDER_LIGHT}" stroke-width="1" />
      <circle cx="15" cy="15" r="3" fill="{MINT}" />
      <text x="27" y="19" class="mono" font-size="11" fill="{TEXT_PRIMARY}">BTEC L5 HND Cyber Security</text>

      <rect x="230" y="0" width="166" height="30" rx="7" fill="{BG_ELEVATED}" stroke="{BORDER_LIGHT}" stroke-width="1" />
      <circle cx="245" cy="15" r="3" fill="{TEAL}" />
      <text x="257" y="19" class="mono" font-size="11" fill="{TEXT_PRIMARY}">Web Forensics CWFE</text>

      <rect x="408" y="0" width="154" height="30" rx="7" fill="{EMERALD_DIM}" stroke="{EMERALD_BORDER}" stroke-width="1" />
      <text x="485" y="19" text-anchor="middle" class="mono" font-size="11" font-weight="600" fill="{MINT}">thenudasahas.site</text>
    </g>

    <!-- Right-Side Animated Tactical Shield & Radar HUD -->
    <g>
      <!-- Subtle Outer Guide Ring & Crosshairs -->
      <circle cx="786" cy="142" r="84" fill="none" stroke="{BORDER}" stroke-width="1" opacity="0.8" />
      <line x1="786" y1="52" x2="786" y2="64" stroke="{MINT}" stroke-width="1.5" opacity="0.85" />
      <line x1="786" y1="220" x2="786" y2="232" stroke="{MINT}" stroke-width="1.5" opacity="0.85" />
      <line x1="696" y1="142" x2="708" y2="142" stroke="{MINT}" stroke-width="1.5" opacity="0.85" />
      <line x1="864" y1="142" x2="876" y2="142" stroke="{MINT}" stroke-width="1.5" opacity="0.85" />

      <!-- Rotating Radar Cone -->
      <g class="radar-rot">
        <path d="M 786 142 L 786 68 A 74 74 0 0 1 850 105 Z" fill="url(#radarCone)" />
        <line x1="786" y1="142" x2="786" y2="68" stroke="{MINT}" stroke-width="1.2" opacity="0.55" />
      </g>

      <!-- Outer Rotating Telemetry Ring -->
      <circle class="ring-cw" cx="786" cy="142" r="75" fill="none" stroke="{EMERALD}" stroke-width="1.5" stroke-dasharray="18 10 5 10" opacity="0.75" />

      <!-- Inner Counter-Rotating Precision Ring -->
      <circle class="ring-ccw" cx="786" cy="142" r="59" fill="none" stroke="{TEAL}" stroke-width="1.1" stroke-dasharray="32 16 6 16" opacity="0.6" />

      <!-- Center Glass Hex-Shield -->
      <path d="M 786 100 L 819 114 L 819 144 C 819 167 804 180 786 188 C 768 180 753 167 753 144 L 753 114 Z"
            fill="#0A151B" stroke="url(#shieldStroke)" stroke-width="2" filter="url(#softGlow)" />
      <path d="M 786 109 L 810 119 L 810 143 C 810 160 799 170 786 177 C 773 170 762 160 762 143 L 762 119 Z"
            fill="{EMERALD_DIM}" stroke="{EMERALD_BORDER}" stroke-width="1" />

      <!-- Crisp Security Lock Core -->
      <rect x="776" y="140" width="20" height="16" rx="3" fill="none" stroke="{MINT}" stroke-width="1.9" />
      <path d="M 780 140 L 780 134 C 780 130.5 782.7 128 786 128 C 789.3 128 792 130.5 792 134 L 792 140"
            fill="none" stroke="{MINT}" stroke-width="1.9" />
      <circle class="pulse" cx="786" cy="148" r="2.3" fill="{TEXT_WHITE}" filter="url(#softGlow)" />

      <!-- Status Micro-Caption -->
      <text x="786" y="254" text-anchor="middle" class="mono" font-size="10" fill="{TEXT_MUTED}" letter-spacing="1.4">POSTURE // <tspan fill="{MINT}">VERIFIED</tspan></text>
    </g>
  </g>

  <rect x="0.5" y="0.5" width="959" height="277" rx="14" fill="none" stroke="{BORDER}" stroke-width="1" />
</svg>
'''


def build_soc_terminal() -> str:
    profile_rows = [
        ("operator", "Thenuda Sahas Sooriyaarachchi"),
        ("handle", "thenudasahas2008  |  discord: zyrox_01xi"),
        ("education", "Pearson BTEC Level 5 HND - Cyber Security"),
        ("credential", "Certified Web Forensic Expert (CWFE-00411)"),
        ("focus", "DFIR, Network IDS, SIEM, AI/LLM Firewalls"),
        ("forensics", "FTK Imager, Autopsy, Kali Linux, UFS Explorer"),
        ("stack", "Python, TypeScript, Node.js, C#, FastAPI"),
        ("website", "https://www.thenudasahas.site"),
    ]
    rows_svg = []
    y = 104
    for key, val in profile_rows:
        is_hl = key in ("credential", "website")
        val_color = MINT if is_hl else TEXT_PRIMARY
        rows_svg.append(
            f'    <text x="28" y="{y}" class="mono" font-size="12" fill="{MINT}">{escape(key):<11}</text>'
            f'<text x="116" y="{y}" class="mono" font-size="12" fill="{TEXT_MUTED}">:</text>'
            f'<text x="130" y="{y}" class="mono" font-size="12" fill="{val_color}">{escape(val)}</text>'
        )
        y += 24.5

    domains = [
        (
            "01 // DFIR &amp; WEB FORENSICS",
            "Evidence acquisition, integrity &amp; online preservation.",
            ["CWFE-00411", "FTK Imager", "Autopsy", "R-Studio"],
            88,
        ),
        (
            "02 // DEFENSIVE SECURITY",
            "SIEM detection rules, packet IDS, WAF &amp; LLM defense.",
            ["SentinelLog", "PromptSentry", "PacketSentry"],
            94,
        ),
        (
            "03 // SYSTEMS &amp; AUTOMATION",
            "Security CLIs, 24/7 daemons &amp; full-stack platforms.",
            ["Python", "Node.js", "C#", "FastAPI", "Docker"],
            90,
        ),
    ]

    domains_svg = []
    dy = 82
    for title, desc, pills, pct in domains:
        pills_markup = []
        px = 576
        for p in pills:
            pw = len(p) * 6.7 + 15
            pills_markup.append(
                f'<rect x="{px:.0f}" y="{dy + 52}" width="{pw:.0f}" height="20" rx="4" fill="{BG_VOID}" stroke="{BORDER}" stroke-width="1" />'
                f'<text x="{px + pw / 2:.1f}" y="{dy + 65.5}" text-anchor="middle" class="mono" font-size="10" fill="{TEXT_SECONDARY}">{escape(p)}</text>'
            )
            px += pw + 6

        bar_w = int(344 * (pct / 100.0))
        domains_svg.append(
            f'''    <rect x="562" y="{dy}" width="372" height="82" rx="9" fill="url(#termCard)" stroke="{BORDER}" stroke-width="1" />
    <rect x="562" y="{dy + 12}" width="3" height="58" rx="1.5" fill="url(#vAccent)" />
    <text x="576" y="{dy + 21}" class="mono" font-size="11.5" font-weight="600" fill="{TEXT_WHITE}" letter-spacing="0.5">{title}</text>
    <text x="920" y="{dy + 21}" text-anchor="end" class="mono" font-size="9.5" fill="{MINT}">ACTIVE</text>
    <text x="576" y="{dy + 37}" class="sans" font-size="11.5" fill="{TEXT_SECONDARY}">{desc}</text>
    <rect x="576" y="{dy + 44}" width="344" height="3" rx="1.5" fill="{BORDER_SUBTLE}" />
    <rect x="576" y="{dy + 44}" width="{bar_w}" height="3" rx="1.5" fill="url(#barGrad)" />
    {"".join(pills_markup)}'''
        )
        dy += 92

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 374" width="960" height="374" role="img" aria-label="Thenuda Sahas DFIR Command Console">
  <defs>
    <linearGradient id="termBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#090F17" />
      <stop offset="100%" stop-color="#060A0F" />
    </linearGradient>
    <linearGradient id="termCard" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#111A26" />
      <stop offset="100%" stop-color="#0B111A" />
    </linearGradient>
    <linearGradient id="barGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{EMERALD}" />
      <stop offset="100%" stop-color="{TEAL}" />
    </linearGradient>
    <linearGradient id="vAccent" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{MINT}" />
      <stop offset="100%" stop-color="{TEAL}" />
    </linearGradient>
    <pattern id="termGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="#0E1621" stroke-width="0.6" />
    </pattern>
    <filter id="ledGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <clipPath id="termClip">
      <rect x="0.5" y="0.5" width="959" height="373" rx="14" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .blink {{ animation: blinkAnim 1.05s step-end infinite; }}
      .pulse {{ animation: p 2.4s ease-in-out infinite; }}
      @keyframes blinkAnim {{
        0%, 50% {{ opacity: 1; }}
        51%, 100% {{ opacity: 0; }}
      }}
      @keyframes p {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.4; }}
      }}
    </style>
  </defs>

  <g clip-path="url(#termClip)">
    <rect width="960" height="374" fill="url(#termBg)" />
    <rect width="960" height="374" fill="url(#termGrid)" opacity="0.7" />

    <!-- Terminal Header Chrome -->
    <rect x="0" y="0" width="960" height="40" fill="#0B121B" />
    <line x1="0" y1="40" x2="960" y2="40" stroke="{BORDER}" stroke-width="1" />

    <!-- Minimalist Monochrome Controls -->
    <circle cx="22" cy="20" r="5" fill="#182230" stroke="#2D3D52" stroke-width="1" />
    <circle cx="38" cy="20" r="5" fill="#182230" stroke="#2D3D52" stroke-width="1" />
    <circle cx="54" cy="20" r="5" fill="{EMERALD_DIM}" stroke="{MINT}" stroke-width="1" />

    <text x="480" y="24" text-anchor="middle" class="mono" font-size="11.5" fill="{TEXT_SECONDARY}">thenuda@kali-dfir: ~/sec-dossier  //  tmux [0:ops]</text>

    <!-- Right Status Pill -->
    <rect x="790" y="9" width="152" height="22" rx="11" fill="{EMERALD_DIM}" stroke="{EMERALD_BORDER}" stroke-width="1" />
    <circle class="pulse" cx="804" cy="20" r="3" fill="{MINT}" filter="url(#ledGlow)" />
    <text x="815" y="23.5" class="mono" font-size="10" font-weight="600" fill="{MINT}" letter-spacing="0.8">DFIR SHELL [LIVE]</text>

    <!-- Vertical Split Pane Divider -->
    <line x1="542" y1="40" x2="542" y2="374" stroke="{BORDER}" stroke-width="1" />

    <!-- Left Pane Command -->
    <text x="28" y="70" class="mono" font-size="12" fill="{MINT}">thenuda@kali-dfir</text>
    <text x="150" y="70" class="mono" font-size="12" fill="{TEXT_MUTED}">:~$</text>
    <text x="176" y="70" class="mono" font-size="12" fill="{TEXT_WHITE}">cat operator_profile.yml</text>
    <line x1="28" y1="81" x2="520" y2="81" stroke="{BORDER_SUBTLE}" stroke-width="1" />

    <!-- Left Pane Dossier Output -->
{chr(10).join(rows_svg)}

    <!-- Left Pane Live Footer Prompt -->
    <line x1="28" y1="308" x2="520" y2="308" stroke="{BORDER_SUBTLE}" stroke-width="1" />
    <text x="28" y="330" class="mono" font-size="10.5" fill="{TEXT_MUTED}">[OK] Verified CWFE-00411  •  [OK] Defensive stack loaded</text>
    <text x="28" y="352" class="mono" font-size="12" fill="{MINT}">thenuda@kali-dfir</text>
    <text x="150" y="352" class="mono" font-size="12" fill="{TEXT_MUTED}">:~$</text>
    <text x="176" y="352" class="mono" font-size="12" fill="{TEXT_SECONDARY}">./watch --siem --dfir</text>
    <rect class="blink" x="332" y="340" width="8" height="14" fill="{MINT}" filter="url(#ledGlow)" />

    <!-- Right Pane Header -->
    <text x="562" y="70" class="mono" font-size="12" fill="{MINT}">$</text>
    <text x="576" y="70" class="mono" font-size="12" fill="{TEXT_WHITE}">sec-domains --telemetry</text>
    <text x="934" y="70" text-anchor="end" class="mono" font-size="10" fill="{TEXT_MUTED}">3 ACTIVE MODULES</text>

    <!-- Right Pane Elevated Domain Cards -->
{chr(10).join(domains_svg)}
  </g>

  <rect x="0.5" y="0.5" width="959" height="373" rx="14" fill="none" stroke="{BORDER}" stroke-width="1" />
</svg>
'''


def _card_icon(kind: str) -> str:
    frame = f'<rect x="24" y="22" width="32" height="32" rx="8" fill="{EMERALD_DIM}" stroke="{EMERALD_BORDER}" stroke-width="1" />'
    if kind == "siem":
        glyph = (
            '<line x1="31" y1="32" x2="49" y2="32" />'
            '<line x1="31" y1="38" x2="44" y2="38" />'
            '<line x1="31" y1="44" x2="49" y2="44" />'
        )
    elif kind == "llm":
        glyph = (
            '<path d="M 40 29 L 48 32.5 L 48 38.5 C 48 43 44.5 46.5 40 48 C 35.5 46.5 32 43 32 38.5 L 32 32.5 Z" />'
            f'<circle cx="40" cy="38.5" r="1.8" fill="{MINT}" />'
        )
    elif kind == "ids":
        glyph = '<polyline points="29,38 34,38 37,31 41.5,45 44.5,38 51,38" />'
    elif kind == "malware":
        glyph = (
            '<circle cx="38.5" cy="37" r="5.5" />'
            '<line x1="42.8" y1="41.3" x2="48" y2="46.5" />'
            f'<circle cx="38.5" cy="37" r="1.4" fill="{MINT}" />'
        )
    elif kind == "waf":
        glyph = (
            '<rect x="33" y="38" width="14" height="9" rx="2" />'
            '<path d="M 36 38 L 36 35 C 36 32.8 37.8 31 40 31 C 42.2 31 44 32.8 44 35 L 44 38" />'
        )
    else:
        glyph = (
            '<polyline points="33,34 38,38.5 33,43" />'
            '<line x1="40" y1="43" x2="47" y2="43" />'
        )

    return f'''  <g stroke="{MINT}" stroke-width="1.7" fill="none" stroke-linecap="round" stroke-linejoin="round">
    {frame}
    {glyph}
  </g>'''


def build_project_card(
    code: str,
    category: str,
    repo: str,
    lang: str,
    line1: str,
    line2: str,
    pills: list[str],
    icon: str,
) -> str:
    lang_w = len(lang) * 6.8 + 26
    lang_x = 444 - lang_w

    pills_svg = []
    px = 24
    for idx, pill in enumerate(pills):
        pw = len(pill) * 6.8 + 18
        if idx == 0:
            bg, brd, fg = EMERALD_DIM, EMERALD_BORDER, MINT
        else:
            bg, brd, fg = BG_VOID, BORDER, TEXT_SECONDARY
        pills_svg.append(
            f'  <rect x="{px:.0f}" y="118" width="{pw:.0f}" height="22" rx="5" fill="{bg}" stroke="{brd}" stroke-width="1" />\n'
            f'  <text x="{px + pw / 2:.1f}" y="132.5" text-anchor="middle" class="mono" font-size="10" fill="{fg}">{escape(pill)}</text>'
        )
        px += pw + 8

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 468 186" width="468" height="186" role="img" aria-label="{escape(repo)}">
  <defs>
    <linearGradient id="cardBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#101824" />
      <stop offset="100%" stop-color="#080D14" />
    </linearGradient>
    <linearGradient id="topGlow" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{MINT}" stop-opacity="0.7" />
      <stop offset="55%" stop-color="{TEAL}" stop-opacity="0.2" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0" />
    </linearGradient>
    <radialGradient id="iconGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0.18" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="cClip">
      <rect x="0.5" y="0.5" width="467" height="185" rx="12" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>

  <g clip-path="url(#cClip)">
    <rect width="468" height="186" fill="url(#cardBg)" />
    <circle cx="42" cy="38" r="56" fill="url(#iconGlow)" />
    <rect x="0" y="0.5" width="240" height="1.5" fill="url(#topGlow)" />

    {_card_icon(icon)}

    <!-- Category & Bold Title -->
    <text x="68" y="34" class="mono" font-size="10" font-weight="600" fill="{MINT}" letter-spacing="1">{escape(code)} // {escape(category)}</text>
    <text x="68" y="54" class="sans" font-size="17.5" font-weight="700" fill="{TEXT_WHITE}">{escape(repo)}</text>

    <!-- Top-Right Language Badge Pill -->
    <rect x="{lang_x:.0f}" y="22" width="{lang_w:.0f}" height="22" rx="11" fill="{BG_VOID}" stroke="{BORDER_LIGHT}" stroke-width="1" />
    <circle cx="{lang_x + 12:.0f}" cy="33" r="3.2" fill="{MINT}" />
    <text x="{lang_x + 21:.0f}" y="36.5" class="mono" font-size="10.5" fill="{TEXT_PRIMARY}">{escape(lang)}</text>

    <!-- Description -->
    <text x="24" y="84" class="sans" font-size="12.5" fill="{TEXT_SECONDARY}">{escape(line1)}</text>
    <text x="24" y="102" class="sans" font-size="12.5" fill="{TEXT_SECONDARY}">{escape(line2)}</text>

    <!-- Capability Pills -->
{chr(10).join(pills_svg)}

    <!-- Footer Strip -->
    <line x1="24" y1="152" x2="444" y2="152" stroke="{BORDER_SUBTLE}" stroke-width="1" />
    <text x="24" y="171" class="mono" font-size="10.5" fill="{TEXT_MUTED}">thenudasahas2008/{escape(repo)}</text>
    <text x="444" y="171" text-anchor="end" class="mono" font-size="10.5" font-weight="600" fill="{MINT}">Inspect ↗</text>
  </g>

  <rect x="0.5" y="0.5" width="467" height="185" rx="12" fill="none" stroke="{BORDER}" stroke-width="1" />
</svg>
'''


def build_stack_matrix() -> str:
    columns = [
        (
            "01 // SECURITY & DFIR",
            [
                "Kali Linux",
                "FTK Imager",
                "Autopsy Forensics",
                "Wireshark",
                "UFS Explorer",
                "R-Studio Recovery",
                "VMware Labs",
            ],
        ),
        (
            "02 // LANGUAGES & DEV",
            [
                "Python 3",
                "TypeScript",
                "JavaScript (ES6+)",
                "Node.js",
                "C# (.NET)",
                "FastAPI / React",
                "Bash & PowerShell",
            ],
        ),
        (
            "03 // INFRA & DATA",
            [
                "Linux Hardening",
                "PostgreSQL",
                "Supabase",
                "Docker",
                "Git & Actions",
                "Render Cloud",
                "Windows Systems",
            ],
        ),
        (
            "04 // CREDENTIALS",
            [
                "CWFE-00411 (Ricta)",
                "Web Forensic Expert",
                "BTEC L5 HND Cyber",
                "ESU Campus (25-27)",
                "Cisco Intro Cyber",
                "L3 Diploma IT (ESOFT)",
                "SIBA Adv. Cert ICT",
            ],
        ),
    ]

    col_width = 218
    gap = 14
    start_x = 24
    cols_svg = []

    for idx, (heading, items) in enumerate(columns):
        cx = start_x + idx * (col_width + gap)
        is_cred = idx == 3
        card_fill = "url(#credCard)" if is_cred else "url(#stdCard)"
        card_border = EMERALD_BORDER if is_cred else BORDER

        item_lines = []
        iy = 92
        for item in items:
            dot_col = MINT if is_cred else EMERALD
            txt_col = TEXT_PRIMARY if is_cred else TEXT_SECONDARY
            item_lines.append(
                f'    <rect x="{cx + 14}" y="{iy - 6.5}" width="4.5" height="4.5" rx="1" fill="{dot_col}" />'
                f'<text x="{cx + 27}" y="{iy}" class="mono" font-size="11.5" fill="{txt_col}">{escape(item)}</text>'
            )
            iy += 23.5

        cols_svg.append(
            f'''  <rect x="{cx}" y="46" width="{col_width}" height="206" rx="10" fill="{card_fill}" stroke="{card_border}" stroke-width="1" />
  <rect x="{cx + 14}" y="46" width="68" height="2" rx="1" fill="{MINT if is_cred else EMERALD}" opacity="{0.9 if is_cred else 0.55}" />
  <text x="{cx + 14}" y="69" class="mono" font-size="10.5" font-weight="600" fill="{MINT}" letter-spacing="0.8">{escape(heading)}</text>
  <line x1="{cx + 14}" y1="77" x2="{cx + col_width - 14}" y2="77" stroke="{BORDER_SUBTLE}" stroke-width="1" />
{chr(10).join(item_lines)}'''
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 272" width="960" height="272" role="img" aria-label="Technical Stack and Verified Credentials">
  <defs>
    <linearGradient id="matBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#090F17" />
      <stop offset="100%" stop-color="#060A0F" />
    </linearGradient>
    <linearGradient id="stdCard" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0F1722" />
      <stop offset="100%" stop-color="#0A1018" />
    </linearGradient>
    <linearGradient id="credCard" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0C211C" />
      <stop offset="100%" stop-color="#081414" />
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="271" rx="14" fill="url(#matBg)" stroke="{BORDER}" stroke-width="1" />
  <rect x="24" y="18" width="4" height="14" rx="2" fill="{MINT}" />
  <text x="36" y="29" class="mono" font-size="11" font-weight="600" fill="{TEXT_PRIMARY}" letter-spacing="1.2">CAPABILITY MATRIX  //  VERIFIED TOOLS, STACK &amp; CREDENTIALS</text>
  <text x="936" y="29" text-anchor="end" class="mono" font-size="10.5" fill="{MINT}">4 CORE DOMAINS</text>

{chr(10).join(cols_svg)}
</svg>
'''


def build_footer_seal() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 90" width="960" height="90" role="img" aria-label="Thenuda Sahas Footer">
  <defs>
    <linearGradient id="footBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0A111A" />
      <stop offset="100%" stop-color="#060A0F" />
    </linearGradient>
    <linearGradient id="footLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0" />
      <stop offset="50%" stop-color="{MINT}" stop-opacity="0.85" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0" />
    </linearGradient>
    <filter id="fGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2.5" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .pulse {{ animation: p 2.5s ease-in-out infinite; }}
      @keyframes p {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="89" rx="12" fill="url(#footBg)" stroke="{BORDER}" stroke-width="1" />
  <rect x="110" y="0.5" width="740" height="1.5" fill="url(#footLine)" />

  <circle class="pulse" cx="30" cy="45" r="4" fill="{MINT}" filter="url(#fGlow)" />
  <text x="45" y="40" class="mono" font-size="12.5" font-weight="700" fill="{TEXT_WHITE}" letter-spacing="1.1">THENUDA SAHAS SOORIYAARACHCHI</text>
  <text x="45" y="59" class="mono" font-size="10.5" fill="{TEXT_MUTED}" letter-spacing="0.9">EXPLORE  •  LEARN  •  BUILD  •  SECURE THE DIGITAL WORLD</text>

  <text x="932" y="40" text-anchor="end" class="mono" font-size="11.5" font-weight="600" fill="{MINT}" letter-spacing="0.8">thenudasahas.site</text>
  <text x="932" y="59" text-anchor="end" class="mono" font-size="10" fill="{TEXT_MUTED}" letter-spacing="0.9">CYBERSECURITY &amp; DFIR  //  SRI LANKA</text>
</svg>
'''


def main() -> None:
    files = {
        "hero-dossier.svg": build_hero_dossier(),
        "soc-terminal.svg": build_soc_terminal(),
        "stack-matrix.svg": build_stack_matrix(),
        "footer-seal.svg": build_footer_seal(),
        "card-sentinel-log.svg": build_project_card(
            "01",
            "SIEM PLATFORM",
            "sentinel-log",
            "Python",
            "Security log intelligence platform and SIEM with real-time",
            "threat detection rules and automated incident dossiers.",
            ["SIEM", "Threat Rules", "Incident Reports"],
            "siem",
        ),
        "card-prompt-sentry.svg": build_project_card(
            "02",
            "AI FIREWALL",
            "PromptSentry",
            "Python",
            "AI security gateway and LLM firewall built for real-time",
            "prompt injection detection and jailbreak defense.",
            ["LLM Defense", "FastAPI", "Prompt Guard"],
            "llm",
        ),
        "card-packet-sentry.svg": build_project_card(
            "03",
            "NETWORK IDS",
            "packet-sentry-ids",
            "Python",
            "Light-speed network packet analyzer and anomaly intrusion",
            "detection system for real-time traffic inspection.",
            ["Packet Audit", "IDS", "Anomaly Engine"],
            "ids",
        ),
        "card-mal-triage.svg": build_project_card(
            "04",
            "MALWARE TRIAGE",
            "mal-triage-sandbox",
            "Python",
            "Static file and Portable Executable (PE) binary inspector",
            "with composite 0-100 risk scoring and verdict engine.",
            ["PE Forensics", "Static Analysis", "Risk Score"],
            "malware",
        ),
        "card-api-shield.svg": build_project_card(
            "05",
            "API WAF",
            "api-shield-waf",
            "Python",
            "Reverse proxy API gateway combining behavioral rate",
            "limiting with a web application firewall defense layer.",
            ["WAF", "API Gateway", "Rate Limiter"],
            "waf",
        ),
        "card-quest-completer.svg": build_project_card(
            "06",
            "AUTOMATION",
            "DiscordAllQuestCompleter",
            "C#",
            "Standalone Windows utility that automatically detects and",
            "completes Discord Quests with packaged execution.",
            ["Windows", "Node.js", "Standalone"],
            "automation",
        ),
    }

    for fname, content in files.items():
        (ASSETS_DIR / fname).write_text(content, encoding="utf-8")
        print(f"Generated assets/{fname} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
