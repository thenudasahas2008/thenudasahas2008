"""Generate Stealth Carbon & Tactical Crimson Classified DFIR Dossier SVGs
for Thenuda Sahas (thenudasahas2008) GitHub profile README.
"""

from html import escape
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# Stealth Carbon & Tactical Crimson Palette (Zero rainbow, zero blue/purple)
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


def build_dossier_masthead() -> str:
    # Concentric fingerprint-inspired biometric arcs centered at (792, 148)
    fp_paths = [
        "M 792 84 C 828 84 854 110 854 148 C 854 176 842 198 824 210",
        "M 730 148 C 730 112 756 84 792 84",
        "M 740 166 C 736 158 738 140 742 126 C 750 102 770 94 792 94 C 822 94 844 116 844 148 C 844 172 834 190 816 202",
        "M 754 192 C 745 178 746 158 748 142 C 752 118 768 104 792 104 C 816 104 834 122 834 148 C 834 166 826 184 808 196",
        "M 768 202 C 758 188 756 168 758 146 C 760 124 774 114 792 114 C 810 114 824 128 824 148 C 824 164 816 178 800 190",
        "M 782 204 C 770 190 767 170 768 148 C 769 130 779 124 792 124 C 805 124 814 134 814 148 C 814 162 806 174 792 184",
        "M 792 174 C 782 168 778 158 778 148 C 778 139 784 134 792 134 C 800 134 804 140 804 148 C 804 156 799 162 792 166",
        "M 792 156 C 788 154 787 151 787 148 C 787 145 789 143 792 143 C 795 143 796 145 796 148",
    ]
    fp_svg = []
    for i, d in enumerate(fp_paths):
        stroke = CRIMSON_BRIGHT if i >= 5 else "#3F3F46"
        op = "0.85" if i >= 5 else "0.7"
        sw = "1.5" if i >= 5 else "1.2"
        fp_svg.append(
            f'      <path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" opacity="{op}" />'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 296" width="960" height="296" role="img" aria-label="Thenuda Sahas - Classified DFIR and Cybersecurity Dossier">
  <defs>
    <linearGradient id="mBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0E1015" />
      <stop offset="55%" stop-color="#090A0D" />
      <stop offset="100%" stop-color="#060709" />
    </linearGradient>
    <linearGradient id="crimTop" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0.95" />
      <stop offset="35%" stop-color="{CRIMSON_BRIGHT}" stop-opacity="0.5" />
      <stop offset="100%" stop-color="{CRIMSON}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="scanBar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{CRIMSON_BRIGHT}" stop-opacity="0" />
      <stop offset="50%" stop-color="{CRIMSON_BRIGHT}" stop-opacity="0.28" />
      <stop offset="100%" stop-color="{CRIMSON_BRIGHT}" stop-opacity="0" />
    </linearGradient>
    <radialGradient id="fpGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0.18" />
      <stop offset="65%" stop-color="{CRIMSON}" stop-opacity="0.03" />
      <stop offset="100%" stop-color="{CRIMSON}" stop-opacity="0" />
    </radialGradient>
    <pattern id="dotMatrix" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="1" cy="1" r="0.8" fill="#23262F" />
    </pattern>
    <filter id="redGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.6" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <clipPath id="mClip">
      <rect x="0.5" y="0.5" width="959" height="295" rx="12" />
    </clipPath>
    <clipPath id="fpBox">
      <rect x="698" y="64" width="188" height="174" rx="10" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .pulse {{ animation: p 2.2s ease-in-out infinite; }}
      .vscan {{ animation: vScanAnim 4.8s ease-in-out infinite; }}
      @keyframes p {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.3; }}
      }}
      @keyframes vScanAnim {{
        0% {{ transform: translateY(-20px); }}
        50% {{ transform: translateY(156px); }}
        100% {{ transform: translateY(-20px); }}
      }}
    </style>
  </defs>

  <g clip-path="url(#mClip)">
    <rect width="960" height="296" fill="url(#mBg)" />
    <rect width="960" height="296" fill="url(#dotMatrix)" opacity="0.9" />
    <rect x="0" y="0" width="960" height="2.5" fill="url(#crimTop)" />

    <!-- Top Classified Case-File Header -->
    <rect x="0" y="2.5" width="960" height="34" fill="#0D0F14" />
    <line x1="0" y1="36.5" x2="960" y2="36.5" stroke="{RULE}" stroke-width="1" />

    <rect x="24" y="13" width="6" height="12" rx="1" fill="{CRIMSON}" />
    <text x="38" y="23" class="mono" font-size="10.5" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.4">CASE FILE // LK-DFIR-2008</text>
    <text x="248" y="23" class="mono" font-size="10.5" fill="{RULE_LIGHT}">|</text>
    <text x="262" y="23" class="mono" font-size="10.5" fill="{TXT_MUTED}" letter-spacing="1">CLEARANCE: <tspan fill="{TXT_SILVER}">PUBLIC</tspan></text>
    <text x="412" y="23" class="mono" font-size="10.5" fill="{RULE_LIGHT}">|</text>
    <text x="426" y="23" class="mono" font-size="10.5" fill="{TXT_MUTED}" letter-spacing="1">VERIFIED: <tspan fill="{CRIMSON_BRIGHT}">CWFE-00411</tspan></text>

    <circle class="pulse" cx="784" cy="19.5" r="3" fill="{CRIMSON_BRIGHT}" filter="url(#redGlow)" />
    <text x="795" y="23" class="mono" font-size="10" fill="{TXT_MUTED}" letter-spacing="1">SRI LANKA  •  UTC+05:30</text>

    <!-- Asymmetric Vertical Hairline Split -->
    <line x1="654" y1="36.5" x2="654" y2="296" stroke="{RULE}" stroke-width="1" />

    <!-- LEFT EDITORIAL COLUMN -->
    <text x="36" y="72" class="mono" font-size="10.5" font-weight="600" fill="{CRIMSON_BRIGHT}" letter-spacing="1.6">[ SUBJECT 01 // DIGITAL FORENSICS &amp; SECURITY ENGINEERING ]</text>

    <!-- Massive Editorial Stacked Name -->
    <text x="34" y="128" class="sans" font-size="50" font-weight="800" fill="{TXT_WHITE}" letter-spacing="2">THENUDA</text>
    <text x="34" y="176" class="sans" font-size="44" font-weight="700" fill="{TXT_SILVER}" letter-spacing="2">SAHAS<tspan fill="{CRIMSON_BRIGHT}">.</tspan></text>

    <!-- Crisp Positioning Statement -->
    <text x="36" y="206" class="sans" font-size="14" fill="{TXT_MUTED}">Cybersecurity Student  <tspan fill="{CRIMSON}">/</tspan>  Web Forensics (CWFE)  <tspan fill="{CRIMSON}">/</tspan>  Defensive Security Tooling</text>

    <!-- Architectural Spec Ledger (Clean hairline dividers, no pill clutter) -->
    <line x1="36" y1="224" x2="622" y2="224" stroke="{RULE}" stroke-width="1" />

    <text x="36" y="244" class="mono" font-size="9.5" fill="{TXT_DIM}" letter-spacing="1">CREDENTIAL</text>
    <text x="36" y="263" class="mono" font-size="11.5" font-weight="600" fill="{TXT_WHITE}">CWFE-00411 (Ricta)</text>

    <line x1="216" y1="234" x2="216" y2="270" stroke="{RULE}" stroke-width="1" />
    <text x="234" y="244" class="mono" font-size="9.5" fill="{TXT_DIM}" letter-spacing="1">ACADEMIC TRACK</text>
    <text x="234" y="263" class="mono" font-size="11.5" font-weight="600" fill="{TXT_SILVER}">BTEC L5 HND Cyber</text>

    <line x1="428" y1="234" x2="428" y2="270" stroke="{RULE}" stroke-width="1" />
    <text x="446" y="244" class="mono" font-size="9.5" fill="{TXT_DIM}" letter-spacing="1">PORTFOLIO</text>
    <text x="446" y="263" class="mono" font-size="11.5" font-weight="600" fill="{CRIMSON_BRIGHT}">thenudasahas.site</text>

    <!-- RIGHT FORENSIC BIOMETRIC PANEL -->
    <circle cx="792" cy="150" r="108" fill="url(#fpGlow)" />

    <!-- Corner Framing Marks -->
    <path d="M 692 78 L 692 64 L 706 64" fill="none" stroke="{CRIMSON}" stroke-width="1.4" />
    <path d="M 892 78 L 892 64 L 878 64" fill="none" stroke="{CRIMSON}" stroke-width="1.4" />
    <path d="M 692 224 L 692 238 L 706 238" fill="none" stroke="{CRIMSON}" stroke-width="1.4" />
    <path d="M 892 224 L 892 238 L 878 238" fill="none" stroke="{CRIMSON}" stroke-width="1.4" />

    <!-- Subtle Crosshair Axis -->
    <line x1="792" y1="68" x2="792" y2="232" stroke="{RULE_DIM}" stroke-width="1" />
    <line x1="704" y1="148" x2="880" y2="148" stroke="{RULE_DIM}" stroke-width="1" />

    <!-- Fingerprint Ridges + Animated Crimson Laser Scanner -->
    <g clip-path="url(#fpBox)">
{chr(10).join(fp_svg)}
      <g class="vscan">
        <rect x="700" y="64" width="184" height="24" fill="url(#scanBar)" />
        <line x1="704" y1="76" x2="880" y2="76" stroke="{CRIMSON_BRIGHT}" stroke-width="1.6" filter="url(#redGlow)" />
      </g>
    </g>

    <!-- Forensic Verification Stamp -->
    <text x="792" y="258" text-anchor="middle" class="mono" font-size="10" font-weight="600" fill="{TXT_SILVER}" letter-spacing="1.2">IDENTITY // <tspan fill="{CRIMSON_BRIGHT}">AUTHENTICATED</tspan></text>
    <text x="792" y="274" text-anchor="middle" class="mono" font-size="9" fill="{TXT_DIM}" letter-spacing="1">DFIR CHAIN-OF-CUSTODY ACTIVE</text>
  </g>

  <rect x="0.5" y="0.5" width="959" height="295" rx="12" fill="none" stroke="{RULE}" stroke-width="1" />
</svg>
'''


def build_defense_architecture() -> str:
    stages = [
        ("01", "RECON & ASM", ["recon-nexus", "threat-lens-cve"], "Surface discovery & CVE triage"),
        ("02", "EDGE & AI GUARD", ["api-shield-waf", "PromptSentry"], "API WAF & LLM prompt firewall"),
        ("03", "NET & DECEPTION", ["packet-sentry-ids", "canary-vault"], "Packet IDS & active honeytokens"),
        ("04", "TRIAGE & CLOUD", ["mal-triage-sandbox", "vault-guard-secrets", "cloud-posture-audit"], "PE malware, secrets & IAM audit"),
        ("05", "SIEM & DFIR", ["sentinel-log", "CWFE Forensics"], "Log SIEM & legal web evidence"),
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
            is_hi = idx in (1, 4) and r in ("PromptSentry", "sentinel-log")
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
    <!-- Stage Node on Spine -->
    <circle cx="{cx:.1f}" cy="76" r="13" fill="{CARBON_BASE}" stroke="{CRIMSON if is_end else RULE_LIGHT}" stroke-width="1.6" />
    <text x="{cx:.1f}" y="80" text-anchor="middle" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT if is_end else TXT_WHITE}">{num}</text>
    <line x1="{cx:.1f}" y1="89" x2="{cx:.1f}" y2="108" stroke="{RULE_LIGHT}" stroke-width="1" stroke-dasharray="2 2" />

    <!-- Stage Card -->
    <rect x="{x}" y="108" width="{col_w}" height="154" rx="8" fill="url(#stageCard)" stroke="{CRIMSON_BORDER if is_end else RULE}" stroke-width="1" />
    <rect x="{x}" y="108" width="{col_w}" height="2" rx="1" fill="{CRIMSON if is_end else RULE_LIGHT}" />
    <text x="{x + 12}" y="127" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT if is_end else TXT_WHITE}" letter-spacing="0.6">{escape(title)}</text>
    <text x="{x + 12}" y="140" class="sans" font-size="9.5" fill="{TXT_MUTED}">{escape(sub)}</text>
{chr(10).join(repo_rows)}
  </g>'''
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 286" width="960" height="286" role="img" aria-label="5-Stage Cyber Defense Architecture">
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

  <!-- Header -->
  <rect x="24" y="18" width="4" height="14" rx="1" fill="{CRIMSON}" />
  <text x="36" y="29" class="mono" font-size="11" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.2">DEFENSE-IN-DEPTH ARCHITECTURE  //  10 OPEN-SOURCE SECURITY TOOLS MAPPED</text>
  <text x="936" y="29" text-anchor="end" class="mono" font-size="10" fill="{CRIMSON_BRIGHT}" letter-spacing="0.8">5 KILL-CHAIN LAYERS</text>

  <!-- Horizontal Pipeline Spine -->
  <line x1="110" y1="76" x2="850" y2="76" stroke="{RULE_LIGHT}" stroke-width="1.5" />
  <g clip-path="url(#spineClip)">
    <rect class="pkt" x="110" y="74.5" width="72" height="3" rx="1.5" fill="url(#pulseBeam)" filter="url(#pktGlow)" />
  </g>

  <!-- 5 Defense Stages -->
{chr(10).join(nodes_svg)}
</svg>
'''


def build_bento_card(
    index: str,
    stage: str,
    repo: str,
    lang: str,
    line1: str,
    line2: str,
    line3: str,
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
            f'  <rect x="{tx:.0f}" y="132" width="{tw:.0f}" height="20" rx="4" fill="{bg}" stroke="{brd}" stroke-width="1" />\n'
            f'  <text x="{tx + tw / 2:.1f}" y="145.5" text-anchor="middle" class="mono" font-size="9.5" fill="{fg}">{escape(t)}</text>'
        )
        tx += tw + 6

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 310 198" width="310" height="198" role="img" aria-label="{escape(repo)}">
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

  <rect x="0.5" y="0.5" width="309" height="197" rx="10" fill="url(#bBg)" stroke="{RULE}" stroke-width="1" />
  <rect x="18" y="0.5" width="44" height="2" rx="1" fill="{CRIMSON}" />

  <!-- Top Index & Language -->
  <text x="18" y="27" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT}" letter-spacing="0.9">{escape(index)} // {escape(stage)}</text>
  <text x="292" y="27" text-anchor="end" class="mono" font-size="10" fill="{TXT_MUTED}">{escape(lang)}</text>

  <!-- Repo Title -->
  <text x="18" y="54" class="sans" font-size="16.5" font-weight="700" fill="{TXT_WHITE}">{escape(repo)}</text>
  <line x1="18" y1="66" x2="292" y2="66" stroke="{RULE_DIM}" stroke-width="1" />

  <!-- 3 Compact Technical Lines -->
  <text x="18" y="86" class="sans" font-size="11.5" fill="{TXT_SILVER}">{escape(line1)}</text>
  <text x="18" y="103" class="sans" font-size="11.5" fill="{TXT_SILVER}">{escape(line2)}</text>
  <text x="18" y="120" class="sans" font-size="11.5" fill="{TXT_MUTED}">{escape(line3)}</text>

  <!-- Compact Tags -->
{chr(10).join(tag_svg)}

  <!-- Footer Rule -->
  <line x1="18" y1="164" x2="292" y2="164" stroke="{RULE_DIM}" stroke-width="1" />
  <text x="18" y="182" class="mono" font-size="9.5" fill="{TXT_DIM}">github.com/thenudasahas2008</text>
  <text x="292" y="182" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="{CRIMSON_BRIGHT}">SOURCE ↗</text>
</svg>
'''


def build_dfir_dossier() -> str:
    timeline = [
        ("2025-27", "Pearson BTEC Level 5 HND - Cyber Security", "ESU Campus  •  In Progress", True),
        ("2025", "Cisco Networking Academy", "Introduction to Cybersecurity", False),
        ("2024-25", "Level 3 Diploma in IT & Adv. Cert ICT", "ESOFT Metro Campus  •  SIBA (Superior A)", False),
    ]
    tl_svg = []
    ty = 144
    for yr, title, sub, active in timeline:
        tl_svg.append(
            f'    <circle cx="44" cy="{ty - 3}" r="4" fill="{CRIMSON_BRIGHT if active else CARBON_ELEV}" stroke="{CRIMSON if active else RULE_LIGHT}" stroke-width="1.5" />\n'
            f'    <text x="58" y="{ty}" class="mono" font-size="9.5" font-weight="700" fill="{CRIMSON_BRIGHT if active else TXT_MUTED}">{escape(yr)}</text>\n'
            f'    <text x="112" y="{ty}" class="sans" font-size="12" font-weight="600" fill="{TXT_WHITE if active else TXT_SILVER}">{escape(title)}</text>\n'
            f'    <text x="112" y="{ty + 16}" class="mono" font-size="9.5" fill="{TXT_MUTED}">{escape(sub)}</text>'
        )
        ty += 52

    rows = [
        ("DFIR & LABS", ["FTK Imager", "Autopsy", "Kali Linux", "Wireshark", "UFS Explorer", "R-Studio", "VMware"]),
        ("LANGUAGES", ["Python 3", "TypeScript", "JavaScript", "Node.js", "C# (.NET)", "FastAPI", "Bash / PS"]),
        ("INFRA & DATA", ["Linux Hardening", "PostgreSQL", "Supabase", "Docker", "Git & Actions", "Render", "Windows"]),
    ]

    spec_svg = []
    sy = 64
    for cat, items in rows:
        chips = []
        cx = 492
        cy = sy + 22
        for item in items:
            cw = len(item) * 6.5 + 16
            if cx + cw > 924:
                cx = 492
                cy += 26
            chips.append(
                f'    <rect x="{cx:.0f}" y="{cy}" width="{cw:.0f}" height="21" rx="4" fill="{CARBON_VOID}" stroke="{RULE}" stroke-width="1" />\n'
                f'    <text x="{cx + cw / 2:.1f}" y="{cy + 14}" text-anchor="middle" class="mono" font-size="10" fill="{TXT_SILVER}">{escape(item)}</text>'
            )
            cx += cw + 6

        spec_svg.append(
            f'  <rect x="478" y="{sy}" width="458" height="75" rx="8" fill="{CARBON_PANEL}" stroke="{RULE}" stroke-width="1" />\n'
            f'  <text x="492" y="{sy + 15}" class="mono" font-size="9.5" font-weight="700" fill="{CRIMSON_BRIGHT}" letter-spacing="1">{escape(cat)}</text>\n'
            f'{chr(10).join(chips)}'
        )
        sy += 82

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 320" width="960" height="320" role="img" aria-label="Verified Credentials and Technical Toolkit">
  <defs>
    <linearGradient id="dBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0D0F14" />
      <stop offset="100%" stop-color="#08090C" />
    </linearGradient>
    <linearGradient id="certBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1E0B12" />
      <stop offset="100%" stop-color="#100A0D" />
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="319" rx="12" fill="url(#dBg)" stroke="{RULE}" stroke-width="1" />

  <!-- Top Header -->
  <rect x="24" y="18" width="4" height="14" rx="1" fill="{CRIMSON}" />
  <text x="36" y="29" class="mono" font-size="11" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.2">CREDENTIALS &amp; FORENSICS LAB DOSSIER</text>
  <text x="936" y="29" text-anchor="end" class="mono" font-size="10" fill="{TXT_MUTED}" letter-spacing="0.8">VERIFIED ACADEMIC &amp; TECHNICAL RECORD</text>

  <!-- LEFT COLUMN: VERIFIED CERT + EDUCATION TIMELINE -->
  <rect x="24" y="48" width="436" height="64" rx="8" fill="url(#certBg)" stroke="{CRIMSON_BORDER}" stroke-width="1" />
  <rect x="24" y="48" width="4" height="64" rx="2" fill="{CRIMSON_BRIGHT}" />
  <text x="42" y="67" class="mono" font-size="9.5" font-weight="700" fill="{CRIMSON_BRIGHT}" letter-spacing="1">VERIFIED CERTIFICATION  //  ID: CWFE-00411</text>
  <text x="42" y="86" class="sans" font-size="14.5" font-weight="700" fill="{TXT_WHITE}">Certified Web Forensic Expert</text>
  <text x="42" y="102" class="mono" font-size="10" fill="{TXT_SILVER}">Ricta Technologies Srl  •  Legal Web Evidence Preservation</text>

  <!-- Academic Timeline -->
  <line x1="44" y1="138" x2="44" y2="254" stroke="{RULE_LIGHT}" stroke-width="1.2" />
{chr(10).join(tl_svg)}

  <!-- RIGHT COLUMN: TECHNICAL TOOLKIT -->
  <text x="478" y="56" class="mono" font-size="9.5" font-weight="600" fill="{TXT_MUTED}" letter-spacing="1">ACTIVE ENGINEERING &amp; INVESTIGATION STACK</text>
{chr(10).join(spec_svg)}
</svg>
'''


def build_dossier_footer() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 80" width="960" height="80" role="img" aria-label="Thenuda Sahas Dossier Footer">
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

  <rect x="0.5" y="0.5" width="959" height="79" rx="10" fill="{CARBON_BASE}" stroke="{RULE}" stroke-width="1" />
  <rect x="140" y="0.5" width="680" height="1.5" fill="url(#fLine)" />

  <rect x="24" y="25" width="3" height="30" rx="1" fill="{CRIMSON}" />
  <text x="38" y="38" class="mono" font-size="11.5" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1.2">END OF BRIEFING  //  THENUDA SAHAS SOORIYAARACHCHI</text>
  <text x="38" y="54" class="mono" font-size="10" fill="{TXT_MUTED}" letter-spacing="0.9">EXPLORE  •  LEARN  •  BUILD  •  SECURE THE DIGITAL WORLD</text>

  <text x="936" y="38" text-anchor="end" class="mono" font-size="11" font-weight="600" fill="{CRIMSON_BRIGHT}" letter-spacing="0.8">thenudasahas.site</text>
  <text x="936" y="54" text-anchor="end" class="mono" font-size="9.5" fill="{TXT_DIM}" letter-spacing="0.9">LK-DFIR-2008  •  SRI LANKA</text>
</svg>
'''


def main() -> None:
    files = {
        "dossier-masthead.svg": build_dossier_masthead(),
        "defense-architecture.svg": build_defense_architecture(),
        "dfir-dossier.svg": build_dfir_dossier(),
        "dossier-footer.svg": build_dossier_footer(),
        "bento-sentinel-log.svg": build_bento_card(
            "01",
            "SIEM",
            "sentinel-log",
            "Python",
            "Production security log intelligence",
            "platform and SIEM with real-time threat",
            "detection rules and incident dossiers.",
            ["SIEM", "Threat Rules", "Dossiers"],
        ),
        "bento-prompt-sentry.svg": build_bento_card(
            "02",
            "AI FIREWALL",
            "PromptSentry",
            "Python",
            "AI security gateway and LLM firewall",
            "engineered for real-time prompt injection",
            "filtering and jailbreak defense.",
            ["LLM Guard", "FastAPI", "Heuristics"],
        ),
        "bento-packet-sentry.svg": build_bento_card(
            "03",
            "NETWORK IDS",
            "packet-sentry-ids",
            "Python",
            "Light-speed network packet analyzer",
            "and anomaly intrusion detection engine",
            "for live protocol telemetry inspection.",
            ["IDS", "Packet Audit", "TCP/IP"],
        ),
        "bento-mal-triage.svg": build_bento_card(
            "04",
            "PE TRIAGE",
            "mal-triage-sandbox",
            "Python",
            "Static file and Portable Executable (PE)",
            "binary malware inspector with composite",
            "0-100 risk scoring and verdict triage.",
            ["PE Analysis", "Static", "Scoring"],
        ),
        "bento-api-shield.svg": build_bento_card(
            "05",
            "API WAF",
            "api-shield-waf",
            "Python",
            "Reverse proxy API security gateway",
            "combining behavioral rate limiting with",
            "web application firewall protection.",
            ["WAF", "Proxy", "Rate Limiter"],
        ),
        "bento-quest-completer.svg": build_bento_card(
            "06",
            "AUTOMATION",
            "DiscordAllQuestCompleter",
            "C# / Node",
            "Standalone Windows desktop utility that",
            "automatically detects and completes",
            "Discord Quests with packaged execution.",
            ["Windows", "Standalone", "CLI"],
        ),
    }

    for fname, content in files.items():
        (ASSETS_DIR / fname).write_text(content, encoding="utf-8")
        print(f"Generated assets/{fname} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
