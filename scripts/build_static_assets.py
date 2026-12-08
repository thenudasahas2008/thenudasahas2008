"""Generate bespoke monochrome obsidian-and-emerald cybersecurity SVGs
for Thenuda Sahas (thenudasahas2008) GitHub profile README.
"""

from html import escape
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# Unified restrained cybersecurity palette (Obsidian + Tactical Emerald)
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


def build_hero_dossier() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 264" width="960" height="264" role="img" aria-label="Thenuda Sahas - Cybersecurity and Digital Forensics Profile">
  <defs>
    <linearGradient id="heroBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0B1118" />
      <stop offset="60%" stop-color="#090D12" />
      <stop offset="100%" stop-color="#070B10" />
    </linearGradient>
    <linearGradient id="accentRule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0.95" />
      <stop offset="55%" stop-color="{ACCENT_BRIGHT}" stop-opacity="0.45" />
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="scanSweep" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0" />
      <stop offset="50%" stop-color="{ACCENT}" stop-opacity="0.07" />
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0" />
    </linearGradient>
    <radialGradient id="crestGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0.16" />
      <stop offset="70%" stop-color="{ACCENT}" stop-opacity="0.03" />
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0" />
    </radialGradient>
    <pattern id="tacGrid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#141E2B" stroke-width="0.7" />
    </pattern>
    <clipPath id="heroClip">
      <rect x="0.5" y="0.5" width="959" height="263" rx="12" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .pulse {{ animation: pulseAnim 2.4s ease-in-out infinite; }}
      .ring-cw {{ transform-origin: 792px 136px; animation: spinCW 28s linear infinite; }}
      .ring-ccw {{ transform-origin: 792px 136px; animation: spinCCW 20s linear infinite; }}
      .sweep {{ animation: sweepAnim 9s linear infinite; }}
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
        0% {{ transform: translateX(-240px); }}
        100% {{ transform: translateX(1060px); }}
      }}
    </style>
  </defs>

  <g clip-path="url(#heroClip)">
    <!-- Base & Subtle Tactical Grid -->
    <rect width="960" height="264" fill="url(#heroBg)" />
    <rect width="960" height="264" fill="url(#tacGrid)" opacity="0.75" />

    <!-- Animated Subtle Radar Sweep -->
    <rect class="sweep" x="0" y="0" width="200" height="264" fill="url(#scanSweep)" />

    <!-- Subtle Glow Behind Emblem -->
    <circle cx="792" cy="136" r="118" fill="url(#crestGlow)" />

    <!-- Top Status Bar -->
    <rect x="0" y="0" width="960" height="36" fill="#0C121A" opacity="0.92" />
    <line x1="0" y1="36" x2="960" y2="36" stroke="{BORDER}" stroke-width="1" />

    <circle class="pulse" cx="28" cy="18" r="4" fill="{ACCENT}" />
    <text x="42" y="22" class="mono" font-size="11" fill="{ACCENT_BRIGHT}" letter-spacing="1.2">ACTIVE</text>
    <text x="98" y="22" class="mono" font-size="11" fill="{TEXT_MUTED}">|</text>
    <text x="112" y="22" class="mono" font-size="11" fill="{TEXT_SECONDARY}" letter-spacing="0.8">DOSSIER // THENUDASAHAS2008</text>
    <text x="314" y="22" class="mono" font-size="11" fill="{TEXT_MUTED}">|</text>
    <text x="328" y="22" class="mono" font-size="11" fill="{TEXT_SECONDARY}" letter-spacing="0.8">CERT // CWFE-00411</text>

    <text x="932" y="22" text-anchor="end" class="mono" font-size="11" fill="{TEXT_MUTED}" letter-spacing="1">SRI LANKA  •  UTC+05:30</text>

    <!-- Corner Tactical Brackets -->
    <path d="M 18 60 L 18 48 L 30 48" fill="none" stroke="{ACCENT}" stroke-width="1.5" opacity="0.65" />
    <path d="M 18 234 L 18 246 L 30 246" fill="none" stroke="{ACCENT}" stroke-width="1.5" opacity="0.65" />
    <path d="M 942 60 L 942 48 L 930 48" fill="none" stroke="{ACCENT}" stroke-width="1.5" opacity="0.65" />
    <path d="M 942 234 L 942 246 L 930 246" fill="none" stroke="{ACCENT}" stroke-width="1.5" opacity="0.65" />

    <!-- Main Identity Block -->
    <text x="44" y="84" class="mono" font-size="12" fill="{ACCENT}" letter-spacing="1.6">&gt; CYBERSECURITY &amp; DIGITAL FORENSICS</text>
    <text x="42" y="136" class="sans" font-size="44" font-weight="700" fill="{TEXT_PRIMARY}" letter-spacing="1.5">THENUDA SAHAS</text>
    <text x="44" y="166" class="sans" font-size="15" font-weight="400" fill="{TEXT_SECONDARY}" letter-spacing="0.3">Security Engineering  •  DFIR &amp; Web Forensics  •  Network &amp; AI Defense</text>

    <!-- Emerald Divider Rule -->
    <rect x="44" y="184" width="540" height="2" fill="url(#accentRule)" />

    <!-- Bottom Identity Chips -->
    <g transform="translate(44, 202)">
      <rect x="0" y="0" width="212" height="28" rx="6" fill="{BG_ELEVATED}" stroke="{BORDER}" stroke-width="1" />
      <circle cx="14" cy="14" r="3" fill="{ACCENT}" />
      <text x="26" y="18" class="mono" font-size="11" fill="{TEXT_PRIMARY}">BTEC HND Cyber Security</text>

      <rect x="224" y="0" width="164" height="28" rx="6" fill="{BG_ELEVATED}" stroke="{BORDER}" stroke-width="1" />
      <circle cx="238" cy="14" r="3" fill="{ACCENT}" />
      <text x="250" y="18" class="mono" font-size="11" fill="{TEXT_PRIMARY}">Web Forensics CWFE</text>

      <rect x="400" y="0" width="156" height="28" rx="6" fill="{ACCENT_DIM}" stroke="{ACCENT_BORDER}" stroke-width="1" />
      <text x="478" y="18" text-anchor="middle" class="mono" font-size="11" fill="{ACCENT_BRIGHT}">thenudasahas.site</text>
    </g>

    <!-- Right-Side Security Crest Emblem -->
    <g>
      <!-- Outer Subtle Guide Circle -->
      <circle cx="792" cy="136" r="82" fill="none" stroke="{BORDER}" stroke-width="1" />

      <!-- Rotating Outer Telemetry Ring -->
      <circle class="ring-cw" cx="792" cy="136" r="74" fill="none" stroke="{ACCENT}" stroke-width="1.3" stroke-dasharray="14 10 4 10" opacity="0.6" />

      <!-- Counter-Rotating Inner Precision Arc -->
      <circle class="ring-ccw" cx="792" cy="136" r="56" fill="none" stroke="{TEXT_MUTED}" stroke-width="1" stroke-dasharray="28 18" opacity="0.7" />

      <!-- Cardinal Ticks -->
      <line x1="792" y1="48" x2="792" y2="58" stroke="{ACCENT}" stroke-width="1.5" opacity="0.8" />
      <line x1="792" y1="214" x2="792" y2="224" stroke="{ACCENT}" stroke-width="1.5" opacity="0.8" />
      <line x1="704" y1="136" x2="714" y2="136" stroke="{ACCENT}" stroke-width="1.5" opacity="0.8" />
      <line x1="870" y1="136" x2="880" y2="136" stroke="{ACCENT}" stroke-width="1.5" opacity="0.8" />

      <!-- Center Hexagonal Shield -->
      <path d="M 792 98 L 822 110 L 822 138 C 822 158 809 170 792 177 C 775 170 762 158 762 138 L 762 110 Z"
            fill="{BG_ELEVATED}" stroke="{ACCENT}" stroke-width="1.8" />
      <path d="M 792 106 L 814 115 L 814 137 C 814 152 805 162 792 168 C 779 162 770 152 770 137 L 770 115 Z"
            fill="{ACCENT_DIM}" stroke="{ACCENT_BORDER}" stroke-width="1" />

      <!-- Minimalist Lock / Check Core Inside Shield -->
      <rect x="783" y="133" width="18" height="14" rx="2.5" fill="none" stroke="{ACCENT_BRIGHT}" stroke-width="1.8" />
      <path d="M 786.5 133 L 786.5 128 C 786.5 124.8 789 122.5 792 122.5 C 795 122.5 797.5 124.8 797.5 128 L 797.5 133"
            fill="none" stroke="{ACCENT_BRIGHT}" stroke-width="1.8" />
      <circle class="pulse" cx="792" cy="140" r="2" fill="{ACCENT_BRIGHT}" />

      <!-- Telemetry Caption -->
      <text x="792" y="242" text-anchor="middle" class="mono" font-size="10" fill="{TEXT_MUTED}" letter-spacing="1.4">SEC.POSTURE // VERIFIED</text>
    </g>
  </g>

  <!-- Crisp Outer Border -->
  <rect x="0.5" y="0.5" width="959" height="263" rx="12" fill="none" stroke="{BORDER}" stroke-width="1" />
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
    y = 98
    for key, val in profile_rows:
        is_accent = key in ("credential", "website")
        val_color = ACCENT_BRIGHT if is_accent else TEXT_PRIMARY
        rows_svg.append(
            f'    <text x="28" y="{y}" class="mono" font-size="12" fill="{ACCENT}">{escape(key):<11}</text>'
            f'<text x="116" y="{y}" class="mono" font-size="12" fill="{TEXT_MUTED}">:</text>'
            f'<text x="130" y="{y}" class="mono" font-size="12" fill="{val_color}">{escape(val)}</text>'
        )
        y += 24

    domains = [
        (
            "01 // DFIR &amp; WEB FORENSICS",
            "Evidence acquisition, integrity &amp; online preservation.",
            ["CWFE-00411", "FTK Imager", "Autopsy", "R-Studio"],
        ),
        (
            "02 // DEFENSIVE SECURITY",
            "SIEM detection rules, packet IDS, WAF &amp; LLM defense.",
            ["SentinelLog", "PromptSentry", "PacketSentry"],
        ),
        (
            "03 // SYSTEMS &amp; AUTOMATION",
            "Security CLIs, 24/7 daemons &amp; full-stack platforms.",
            ["Python", "Node.js", "C#", "FastAPI", "Docker"],
        ),
    ]

    domains_svg = []
    dy = 82
    for title, desc, pills in domains:
        pills_markup = []
        px = 576
        for p in pills:
            pw = len(p) * 6.8 + 16
            pills_markup.append(
                f'<rect x="{px:.0f}" y="{dy + 47}" width="{pw:.0f}" height="20" rx="4" fill="{BG_BASE}" stroke="{BORDER}" stroke-width="1" />'
                f'<text x="{px + pw / 2:.1f}" y="{dy + 60.5}" text-anchor="middle" class="mono" font-size="10" fill="{TEXT_SECONDARY}">{escape(p)}</text>'
            )
            px += pw + 6
        domains_svg.append(
            f'''    <rect x="562" y="{dy}" width="372" height="76" rx="8" fill="{BG_ELEVATED}" stroke="{BORDER}" stroke-width="1" />
    <rect x="562" y="{dy + 12}" width="3" height="52" rx="1.5" fill="{ACCENT}" />
    <text x="576" y="{dy + 21}" class="mono" font-size="11.5" font-weight="600" fill="{TEXT_PRIMARY}" letter-spacing="0.6">{title}</text>
    <text x="576" y="{dy + 38}" class="sans" font-size="11.5" fill="{TEXT_SECONDARY}">{desc}</text>
    {"".join(pills_markup)}'''
        )
        dy += 86

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 356" width="960" height="356" role="img" aria-label="Thenuda Sahas Security Analyst Terminal">
  <defs>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .blink {{ animation: blinkAnim 1.1s step-end infinite; }}
      @keyframes blinkAnim {{
        0%, 50% {{ opacity: 1; }}
        51%, 100% {{ opacity: 0; }}
      }}
    </style>
  </defs>

  <!-- Outer Shell Frame -->
  <rect x="0.5" y="0.5" width="959" height="355" rx="12" fill="{BG_BASE}" stroke="{BORDER}" stroke-width="1" />

  <!-- Terminal Header Chrome -->
  <path d="M 1 12 Q 1 1 12 1 L 948 1 Q 959 1 959 12 L 959 38 L 1 38 Z" fill="#0D131B" />
  <line x1="0" y1="38" x2="960" y2="38" stroke="{BORDER}" stroke-width="1" />

  <!-- Monochrome Window Controls -->
  <circle cx="22" cy="19.5" r="5" fill="#1F2937" stroke="#334155" stroke-width="1" />
  <circle cx="38" cy="19.5" r="5" fill="#1F2937" stroke="#334155" stroke-width="1" />
  <circle cx="54" cy="19.5" r="5" fill="{ACCENT_DIM}" stroke="{ACCENT}" stroke-width="1" />

  <text x="480" y="23.5" text-anchor="middle" class="mono" font-size="11.5" fill="{TEXT_SECONDARY}">thenuda@kali-dfir: ~/dossier  [tmux 0:sec-ops]</text>
  <text x="938" y="23.5" text-anchor="end" class="mono" font-size="10.5" fill="{ACCENT}">ZSH // READONLY</text>

  <!-- Vertical Split Pane Divider -->
  <line x1="542" y1="38" x2="542" y2="356" stroke="{BORDER}" stroke-width="1" />

  <!-- Left Pane Command Header -->
  <text x="28" y="68" class="mono" font-size="12" fill="{ACCENT}">thenuda@kali-dfir</text>
  <text x="150" y="68" class="mono" font-size="12" fill="{TEXT_MUTED}">:~$</text>
  <text x="176" y="68" class="mono" font-size="12" fill="{TEXT_PRIMARY}">cat operator_profile.yml</text>
  <line x1="28" y1="78" x2="520" y2="78" stroke="{BORDER_SUBTLE}" stroke-width="1" />

  <!-- Left Pane Rows -->
{chr(10).join(rows_svg)}

  <!-- Left Pane Bottom Prompt -->
  <line x1="28" y1="296" x2="520" y2="296" stroke="{BORDER_SUBTLE}" stroke-width="1" />
  <text x="28" y="324" class="mono" font-size="12" fill="{ACCENT}">thenuda@kali-dfir</text>
  <text x="150" y="324" class="mono" font-size="12" fill="{TEXT_MUTED}">:~$</text>
  <text x="176" y="324" class="mono" font-size="12" fill="{TEXT_SECONDARY}">./monitor --defensive-stack</text>
  <rect class="blink" x="374" y="312" width="8" height="14" fill="{ACCENT}" />

  <!-- Right Pane Command Header -->
  <text x="562" y="68" class="mono" font-size="12" fill="{ACCENT}">$</text>
  <text x="576" y="68" class="mono" font-size="12" fill="{TEXT_PRIMARY}">sec-domains --active</text>
  <text x="934" y="68" text-anchor="end" class="mono" font-size="10.5" fill="{TEXT_MUTED}">3 MODULES</text>

  <!-- Right Pane Domain Cards -->
{chr(10).join(domains_svg)}
</svg>
'''


def _card_icon(kind: str) -> str:
    if kind == "siem":
        return f'''<g stroke="{ACCENT}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <rect x="24" y="24" width="26" height="26" rx="6" fill="{ACCENT_DIM}" stroke="{ACCENT_BORDER}" stroke-width="1" />
      <line x1="30" y1="32" x2="44" y2="32" />
      <line x1="30" y1="37" x2="40" y2="37" />
      <line x1="30" y1="42" x2="44" y2="42" />
    </g>'''
    if kind == "llm":
        return f'''<g stroke="{ACCENT}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <rect x="24" y="24" width="26" height="26" rx="6" fill="{ACCENT_DIM}" stroke="{ACCENT_BORDER}" stroke-width="1" />
      <path d="M 37 29 L 44 32 L 44 37 C 44 41 41 44 37 45 C 33 44 30 41 30 37 L 30 32 Z" />
      <circle cx="37" cy="37" r="1.5" fill="{ACCENT}" />
    </g>'''
    if kind == "ids":
        return f'''<g stroke="{ACCENT}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <rect x="24" y="24" width="26" height="26" rx="6" fill="{ACCENT_DIM}" stroke="{ACCENT_BORDER}" stroke-width="1" />
      <polyline points="28,37 32,37 34.5,31 38.5,43 41,37 46,37" />
    </g>'''
    if kind == "malware":
        return f'''<g stroke="{ACCENT}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <rect x="24" y="24" width="26" height="26" rx="6" fill="{ACCENT_DIM}" stroke="{ACCENT_BORDER}" stroke-width="1" />
      <circle cx="36" cy="36" r="5" />
      <line x1="40" y1="40" x2="44.5" y2="44.5" />
      <circle cx="36" cy="36" r="1.2" fill="{ACCENT}" />
    </g>'''
    if kind == "waf":
        return f'''<g stroke="{ACCENT}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <rect x="24" y="24" width="26" height="26" rx="6" fill="{ACCENT_DIM}" stroke="{ACCENT_BORDER}" stroke-width="1" />
      <rect x="31" y="36" width="12" height="8" rx="1.5" />
      <path d="M 33.5 36 L 33.5 33.5 C 33.5 31.6 35 30 37 30 C 39 30 40.5 31.6 40.5 33.5 L 40.5 36" />
    </g>'''
    # automation
    return f'''<g stroke="{ACCENT}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <rect x="24" y="24" width="26" height="26" rx="6" fill="{ACCENT_DIM}" stroke="{ACCENT_BORDER}" stroke-width="1" />
      <polyline points="31,33 35,37 31,41" />
      <line x1="37" y1="41" x2="43" y2="41" />
    </g>'''


def build_project_card(
    code: str,
    category: str,
    title: str,
    line1: str,
    line2: str,
    pills: list[str],
    icon: str,
) -> str:
    pills_svg = []
    px = 24
    for idx, pill in enumerate(pills):
        pw = len(pill) * 6.8 + 18
        if idx == 0:
            bg, brd, fg = ACCENT_DIM, ACCENT_BORDER, ACCENT_BRIGHT
        else:
            bg, brd, fg = BG_BASE, BORDER, TEXT_SECONDARY
        pills_svg.append(
            f'  <rect x="{px:.0f}" y="128" width="{pw:.0f}" height="22" rx="5" fill="{bg}" stroke="{brd}" stroke-width="1" />\n'
            f'  <text x="{px + pw / 2:.1f}" y="142.5" text-anchor="middle" class="mono" font-size="10.5" fill="{fg}">{escape(pill)}</text>'
        )
        px += pw + 8

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 468 168" width="468" height="168" role="img" aria-label="{escape(title)}">
  <defs>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="467" height="167" rx="10" fill="{BG_PANEL}" stroke="{BORDER}" stroke-width="1" />
  <rect x="0.5" y="18" width="3" height="38" rx="1.5" fill="{ACCENT}" />

  {_card_icon(icon)}

  <!-- Header & Metadata -->
  <text x="62" y="34" class="mono" font-size="10" fill="{ACCENT}" letter-spacing="1">{escape(code)} // {escape(category)}</text>
  <text x="62" y="53" class="sans" font-size="17" font-weight="700" fill="{TEXT_PRIMARY}">{escape(title)}</text>

  <!-- Subtle Arrow Indicator -->
  <text x="444" y="36" text-anchor="end" class="mono" font-size="12" fill="{TEXT_MUTED}">↗</text>

  <!-- Divider -->
  <line x1="24" y1="68" x2="444" y2="68" stroke="{BORDER_SUBTLE}" stroke-width="1" />

  <!-- Description (2 clean lines) -->
  <text x="24" y="90" class="sans" font-size="12.5" fill="{TEXT_SECONDARY}">{escape(line1)}</text>
  <text x="24" y="109" class="sans" font-size="12.5" fill="{TEXT_SECONDARY}">{escape(line2)}</text>

  <!-- Tech Pills -->
{chr(10).join(pills_svg)}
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
        card_fill = "#0D1716" if is_cred else BG_PANEL
        card_border = ACCENT_BORDER if is_cred else BORDER

        item_lines = []
        iy = 88
        for item in items:
            dot_color = ACCENT_BRIGHT if is_cred else ACCENT
            item_lines.append(
                f'    <circle cx="{cx + 16}" cy="{iy - 3.5}" r="2.2" fill="{dot_color}" />'
                f'<text x="{cx + 27}" y="{iy}" class="mono" font-size="11.5" fill="{TEXT_PRIMARY if is_cred else TEXT_SECONDARY}">{escape(item)}</text>'
            )
            iy += 23

        cols_svg.append(
            f'''  <rect x="{cx}" y="44" width="{col_width}" height="202" rx="9" fill="{card_fill}" stroke="{card_border}" stroke-width="1" />
  <text x="{cx + 14}" y="66" class="mono" font-size="10.5" font-weight="600" fill="{ACCENT_BRIGHT}" letter-spacing="0.8">{escape(heading)}</text>
  <line x1="{cx + 14}" y1="74" x2="{cx + col_width - 14}" y2="74" stroke="{BORDER_SUBTLE}" stroke-width="1" />
{chr(10).join(item_lines)}'''
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 264" width="960" height="264" role="img" aria-label="Technical Stack and Verified Credentials">
  <defs>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="263" rx="12" fill="{BG_BASE}" stroke="{BORDER}" stroke-width="1" />
  <text x="24" y="28" class="mono" font-size="11" fill="{TEXT_MUTED}" letter-spacing="1.2">CAPABILITY MATRIX  //  VERIFIED TOOLS, STACK &amp; ACADEMIC CREDENTIALS</text>
  <text x="936" y="28" text-anchor="end" class="mono" font-size="11" fill="{ACCENT}">4 DOMAINS</text>

{chr(10).join(cols_svg)}
</svg>
'''


def build_footer_seal() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 84" width="960" height="84" role="img" aria-label="Thenuda Sahas Footer">
  <defs>
    <linearGradient id="footLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0" />
      <stop offset="50%" stop-color="{ACCENT}" stop-opacity="0.7" />
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0" />
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .pulse {{ animation: p 2.6s ease-in-out infinite; }}
      @keyframes p {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="83" rx="10" fill="{BG_BASE}" stroke="{BORDER}" stroke-width="1" />
  <rect x="120" y="0.5" width="720" height="1.5" fill="url(#footLine)" />

  <circle class="pulse" cx="30" cy="42" r="4" fill="{ACCENT}" />
  <text x="44" y="38" class="mono" font-size="12" font-weight="600" fill="{TEXT_PRIMARY}" letter-spacing="1">THENUDA SAHAS SOORIYAARACHCHI</text>
  <text x="44" y="56" class="mono" font-size="10.5" fill="{TEXT_MUTED}" letter-spacing="0.8">EXPLORE  •  LEARN  •  BUILD  •  SECURE THE DIGITAL WORLD</text>

  <text x="932" y="38" text-anchor="end" class="mono" font-size="11" fill="{ACCENT_BRIGHT}" letter-spacing="0.8">thenudasahas.site</text>
  <text x="932" y="56" text-anchor="end" class="mono" font-size="10" fill="{TEXT_MUTED}" letter-spacing="0.8">CYBERSECURITY &amp; DFIR  //  SRI LANKA</text>
</svg>
'''


def main() -> None:
    files = {
        "hero-dossier.svg": build_hero_dossier(),
        "soc-terminal.svg": build_soc_terminal(),
        "stack-matrix.svg": build_stack_matrix(),
        "footer-seal.svg": build_footer_seal(),
        "card-sentinel-log.svg": build_project_card(
            "MOD-01",
            "SIEM PLATFORM",
            "sentinel-log",
            "Security log intelligence platform and SIEM with real-time",
            "threat detection rules and automated incident dossiers.",
            ["Python", "SIEM", "Threat Rules"],
            "siem",
        ),
        "card-prompt-sentry.svg": build_project_card(
            "MOD-02",
            "AI FIREWALL",
            "PromptSentry",
            "AI security gateway and LLM firewall built for real-time",
            "prompt injection detection and jailbreak defense.",
            ["Python", "FastAPI", "LLM Defense"],
            "llm",
        ),
        "card-packet-sentry.svg": build_project_card(
            "MOD-03",
            "NETWORK IDS",
            "packet-sentry-ids",
            "Light-speed network packet analyzer and anomaly intrusion",
            "detection system for real-time traffic inspection.",
            ["Python", "Packet Audit", "IDS"],
            "ids",
        ),
        "card-mal-triage.svg": build_project_card(
            "MOD-04",
            "MALWARE TRIAGE",
            "mal-triage-sandbox",
            "Static file and Portable Executable (PE) binary inspector",
            "with composite 0-100 risk scoring and verdict engine.",
            ["Python", "PE Forensics", "Static Analysis"],
            "malware",
        ),
        "card-api-shield.svg": build_project_card(
            "MOD-05",
            "API WAF",
            "api-shield-waf",
            "Reverse proxy API gateway combining behavioral rate",
            "limiting with a web application firewall defense layer.",
            ["Python", "WAF", "API Gateway"],
            "waf",
        ),
        "card-quest-completer.svg": build_project_card(
            "MOD-06",
            "AUTOMATION",
            "DiscordAllQuestCompleter",
            "Standalone Windows utility that automatically detects and",
            "completes Discord Quests with packaged CLI execution.",
            ["C#", "Node.js", "Windows"],
            "automation",
        ),
    }

    for fname, content in files.items():
        (ASSETS_DIR / fname).write_text(content, encoding="utf-8")
        print(f"Generated assets/{fname} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
