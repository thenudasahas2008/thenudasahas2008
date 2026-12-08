"""Generate luminous Midnight Obsidian + Ice-Cyan (Blue Team) & Crimson (Red Team)
cybersecurity SVGs for Thenuda Sahas (thenudasahas2008) GitHub profile.
"""

from html import escape
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# Midnight Obsidian + Blue-Team Ice-Cyan & Red-Team Crimson
BG_ABYSS = "#050811"
BG_DARK = "#080D1A"
BG_CARD = "#0B1222"
BG_ELEV = "#10192E"
BORDER = "#1A2640"
BORDER_GLOW = "#25375C"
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

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace"


def build_hero_sentinel() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 288" width="960" height="288" role="img" aria-label="Thenuda Sahas - Cybersecurity and Security Engineering">
  <defs>
    <linearGradient id="bgMain" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0A1226" />
      <stop offset="52%" stop-color="#060A14" />
      <stop offset="100%" stop-color="#090814" />
    </linearGradient>
    <radialGradient id="cyanAura" cx="18%" cy="48%" r="48%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.24" />
      <stop offset="55%" stop-color="{CYAN_DEEP}" stop-opacity="0.06" />
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="redAura" cx="88%" cy="30%" r="42%">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0.16" />
      <stop offset="60%" stop-color="{CRIMSON_DEEP}" stop-opacity="0.03" />
      <stop offset="100%" stop-color="{CRIMSON}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="65%" stop-color="#E0F2FE" />
      <stop offset="100%" stop-color="{CYAN_BRIGHT}" />
    </linearGradient>
    <linearGradient id="crestRing" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{CYAN_BRIGHT}" />
      <stop offset="60%" stop-color="{CYAN_DEEP}" />
      <stop offset="100%" stop-color="{CRIMSON}" />
    </linearGradient>
    <linearGradient id="topEdge" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0" />
      <stop offset="30%" stop-color="{CYAN}" stop-opacity="0.85" />
      <stop offset="72%" stop-color="{CRIMSON}" stop-opacity="0.7" />
      <stop offset="100%" stop-color="{CRIMSON}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="sweepGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0" />
      <stop offset="50%" stop-color="{CYAN}" stop-opacity="0.07" />
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0" />
    </linearGradient>
    <pattern id="fineGrid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#13203A" stroke-width="0.65" />
    </pattern>
    <filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="3.5" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <clipPath id="hClip">
      <rect x="0.5" y="0.5" width="959" height="287" rx="16" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .pulse {{ animation: p 2.2s ease-in-out infinite; }}
      .cw {{ transform-origin: 146px 146px; animation: spinCW 22s linear infinite; }}
      .ccw {{ transform-origin: 146px 146px; animation: spinCCW 16s linear infinite; }}
      .sweep {{ animation: sw 9.5s linear infinite; }}
      .f1 {{ animation: fl1 6s ease-in-out infinite; }}
      .f2 {{ animation: fl2 8s ease-in-out infinite; }}
      @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes spinCW {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes spinCCW {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
      @keyframes sw {{ 0% {{ transform: translateX(-240px); }} 100% {{ transform: translateX(1060px); }} }}
      @keyframes fl1 {{ 0%, 100% {{ transform: translateY(0px); opacity: 0.45; }} 50% {{ transform: translateY(-7px); opacity: 0.95; }} }}
      @keyframes fl2 {{ 0%, 100% {{ transform: translateY(0px); opacity: 0.35; }} 50% {{ transform: translateY(7px); opacity: 0.85; }} }}
    </style>
  </defs>

  <g clip-path="url(#hClip)">
    <!-- Velvet Midnight Canvas & Dual Atmospheric Auras -->
    <rect width="960" height="288" fill="url(#bgMain)" />
    <rect width="960" height="288" fill="url(#fineGrid)" opacity="0.65" />
    <rect width="960" height="288" fill="url(#cyanAura)" />
    <rect width="960" height="288" fill="url(#redAura)" />
    <rect class="sweep" x="0" y="0" width="210" height="288" fill="url(#sweepGrad)" />
    <rect x="80" y="0.5" width="800" height="2" fill="url(#topEdge)" />

    <!-- Subtle Horizon Wave Accent -->
    <path d="M 0 254 Q 240 228 480 250 T 960 240 L 960 288 L 0 288 Z" fill="#0B1528" opacity="0.55" />
    <path d="M 0 254 Q 240 228 480 250 T 960 240" fill="none" stroke="{CYAN}" stroke-width="1" opacity="0.22" />

    <!-- Floating Ambient Particles -->
    <circle class="f1" cx="694" cy="68" r="2" fill="{CYAN_BRIGHT}" filter="url(#glow)" />
    <circle class="f2" cx="842" cy="192" r="2.2" fill="{CRIMSON}" filter="url(#glow)" />
    <circle class="f1" cx="892" cy="112" r="1.5" fill="{CYAN}" />
    <circle class="f2" cx="586" cy="218" r="1.6" fill="{CYAN_BRIGHT}" />
    <circle class="f1" cx="764" cy="136" r="1.4" fill="{TXT_SLATE}" />

    <!-- Top-Right Minimal HUD Coordinates -->
    <text x="928" y="34" text-anchor="end" class="mono" font-size="10.5" fill="{TXT_MUTED}" letter-spacing="1">NODE: <tspan fill="{TXT_ICE}">LK-01</tspan></text>
    <text x="928" y="51" text-anchor="end" class="mono" font-size="10.5" fill="{TXT_MUTED}" letter-spacing="1">TZ: <tspan fill="{CYAN_BRIGHT}">UTC+05:30</tspan></text>

    <!-- LEFT SCULPTED CYBER-SENTINEL CREST (cx=146, cy=146) -->
    <g>
      <circle cx="146" cy="146" r="84" fill="#070D1C" stroke="{BORDER}" stroke-width="1.2" />
      <circle class="cw" cx="146" cy="146" r="76" fill="none" stroke="url(#crestRing)" stroke-width="2" stroke-dasharray="28 14 8 14" opacity="0.9" />
      <circle class="ccw" cx="146" cy="146" r="62" fill="none" stroke="{CYAN}" stroke-width="1" stroke-dasharray="18 14" opacity="0.55" />

      <!-- Glowing Glass Hex-Shield Emblem -->
      <path d="M 146 98 L 184 114 L 184 148 C 184 174 167 189 146 198 C 125 189 108 174 108 148 L 108 114 Z"
            fill="#0A162C" stroke="url(#crestRing)" stroke-width="2.2" filter="url(#glow)" />
      <path d="M 146 108 L 174 120 L 174 147 C 174 167 162 178 146 186 C 130 178 118 167 118 147 L 118 120 Z"
            fill="#071122" stroke="{CYAN_BRD}" stroke-width="1" />

      <!-- Stylized Geometric "TS" Visor Core -->
      <path d="M 128 134 L 164 134 M 146 134 L 146 168" fill="none" stroke="{TXT_WHITE}" stroke-width="3.2" stroke-linecap="round" />
      <path d="M 132 146 L 141 155 L 132 164" fill="none" stroke="{CYAN_BRIGHT}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
      <path d="M 160 146 L 151 155 L 160 164" fill="none" stroke="{CRIMSON}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
      <circle class="pulse" cx="146" cy="122" r="3" fill="{CRIMSON}" filter="url(#glow)" />
    </g>

    <!-- MAIN IDENTITY BLOCK -->
    <g transform="translate(264, 58)">
      <!-- Glowing Status Pill -->
      <rect x="0" y="0" width="276" height="26" rx="13" fill="{CYAN_DIM}" stroke="{CYAN_BRD}" stroke-width="1" />
      <circle class="pulse" cx="15" cy="13" r="3.5" fill="{CYAN_BRIGHT}" filter="url(#glow)" />
      <text x="27" y="17" class="mono" font-size="10.5" font-weight="600" fill="{CYAN_BRIGHT}" letter-spacing="1.2">OPERATOR // CYBERSECURITY</text>

      <!-- Bold Luminous Display Title -->
      <text x="-2" y="84" class="sans" font-size="52" font-weight="800" fill="url(#titleGrad)" letter-spacing="2">THENUDA SAHAS</text>

      <!-- Clean Subtitle -->
      <text x="0" y="114" class="sans" font-size="15.5" fill="{TXT_ICE}" opacity="0.92">Security Engineering  <tspan fill="{CYAN}">◆</tspan>  Network &amp; AI Defense  <tspan fill="{CRIMSON}">◆</tspan>  Automation</text>

      <!-- 3 Restrained Glassmorphic Spec Pills -->
      <g transform="translate(0, 138)">
        <rect x="0" y="0" width="176" height="32" rx="8" fill="{BG_CARD}" stroke="{CYAN_BRD}" stroke-width="1" />
        <text x="88" y="20" text-anchor="middle" class="mono" font-size="11" font-weight="600" fill="{CYAN_BRIGHT}">PYTHON / NODE / C#</text>

        <rect x="188" y="0" width="186" height="32" rx="8" fill="{BG_CARD}" stroke="{CRIMSON_BRD}" stroke-width="1" />
        <text x="281" y="20" text-anchor="middle" class="mono" font-size="11" font-weight="600" fill="{CRIMSON}">SIEM • IDS • WAF • LLM</text>

        <rect x="386" y="0" width="166" height="32" rx="8" fill="{BG_CARD}" stroke="{BORDER_GLOW}" stroke-width="1" />
        <text x="469" y="20" text-anchor="middle" class="mono" font-size="11" font-weight="600" fill="{TXT_WHITE}">thenudasahas.site</text>
      </g>
    </g>
  </g>

  <rect x="0.5" y="0.5" width="959" height="287" rx="16" fill="none" stroke="{BORDER}" stroke-width="1" />
</svg>
'''


def build_live_console() -> str:
    rows = [
        ("operator", "Thenuda Sahas (@thenudasahas2008)", TXT_WHITE),
        ("focus", "Defensive Security, Packet Analysis, SIEM & AI Firewalls", TXT_ICE),
        ("languages", "Python, JavaScript, TypeScript, C#, Bash, PowerShell", CYAN_BRIGHT),
        ("arsenal", "11 Open-Source Security Tools + 24/7 Automation Systems", TXT_ICE),
        ("discord", "zyrox_01xi  |  web: https://www.thenudasahas.site", CRIMSON),
    ]
    rows_svg = []
    ry = 116
    for k, v, col in rows:
        rows_svg.append(
            f'    <text x="34" y="{ry}" class="mono" font-size="12.5" fill="{CYAN}">{escape(k):<11}</text>'
            f'<text x="128" y="{ry}" class="mono" font-size="12.5" fill="{TXT_MUTED}">:</text>'
            f'<text x="144" y="{ry}" class="mono" font-size="12.5" fill="{col}">{escape(v)}</text>'
        )
        ry += 28

    # Live animated 5-band defense equalizer on right side of console
    bands = [
        ("SIEM", 74, CYAN, "eq1", "2.1s"),
        ("IDS", 58, CYAN_BRIGHT, "eq2", "1.7s"),
        ("WAF", 66, CRIMSON, "eq3", "2.4s"),
        ("LLM", 82, CYAN, "eq4", "1.9s"),
        ("PE", 52, CRIMSON, "eq5", "2.2s"),
    ]
    eq_svg = []
    bx = 706
    for lbl, h, col, cls, dur in bands:
        eq_svg.append(
            f'    <rect x="{bx}" y="114" width="24" height="106" rx="5" fill="#070D1A" stroke="{BORDER_DIM}" stroke-width="1" />\n'
            f'    <rect class="{cls}" x="{bx + 3}" y="{220 - h}" width="18" height="{h}" rx="3.5" fill="{col}" opacity="0.88" style="transform-origin: {bx + 12}px 220px; animation: {cls} {dur} ease-in-out infinite;" />\n'
            f'    <text x="{bx + 12}" y="238" text-anchor="middle" class="mono" font-size="9.5" font-weight="600" fill="{TXT_SLATE}">{lbl}</text>'
        )
        bx += 42

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 310" width="960" height="310" role="img" aria-label="Thenuda Sahas Live Cyber-Ops Console">
  <defs>
    <linearGradient id="cBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#091022" />
      <stop offset="100%" stop-color="#050811" />
    </linearGradient>
    <radialGradient id="eqGlow" cx="84%" cy="55%" r="34%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.16" />
      <stop offset="60%" stop-color="{CRIMSON}" stop-opacity="0.06" />
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0" />
    </radialGradient>
    <filter id="cGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.5" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <clipPath id="cClip">
      <rect x="0.5" y="0.5" width="959" height="309" rx="14" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .blink {{ animation: bl 1s step-end infinite; }}
      .pulse {{ animation: pl 2.3s ease-in-out infinite; }}
      @keyframes bl {{ 0%, 50% {{ opacity: 1; }} 51%, 100% {{ opacity: 0; }} }}
      @keyframes pl {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes eq1 {{ 0%, 100% {{ transform: scaleY(0.95); }} 50% {{ transform: scaleY(0.55); }} }}
      @keyframes eq2 {{ 0%, 100% {{ transform: scaleY(0.60); }} 50% {{ transform: scaleY(1.00); }} }}
      @keyframes eq3 {{ 0%, 100% {{ transform: scaleY(0.85); }} 50% {{ transform: scaleY(0.45); }} }}
      @keyframes eq4 {{ 0%, 100% {{ transform: scaleY(0.70); }} 50% {{ transform: scaleY(1.00); }} }}
      @keyframes eq5 {{ 0%, 100% {{ transform: scaleY(0.90); }} 50% {{ transform: scaleY(0.50); }} }}
    </style>
  </defs>

  <g clip-path="url(#cClip)">
    <rect width="960" height="310" fill="url(#cBg)" />
    <rect width="960" height="310" fill="url(#eqGlow)" />

    <!-- Glass Header Bar -->
    <rect x="0" y="0" width="960" height="42" fill="#0B1325" />
    <line x1="0" y1="42" x2="960" y2="42" stroke="{BORDER}" stroke-width="1" />

    <!-- Sleek Window Dots -->
    <circle cx="24" cy="21" r="5" fill="{CRIMSON}" opacity="0.85" />
    <circle cx="42" cy="21" r="5" fill="#334155" />
    <circle cx="60" cy="21" r="5" fill="{CYAN}" opacity="0.85" />

    <text x="480" y="25" text-anchor="middle" class="mono" font-size="11.5" fill="{TXT_SLATE}">thenuda@sec-ops: ~/arsenal  (zsh)</text>

    <rect x="782" y="10" width="158" height="22" rx="11" fill="{CYAN_DIM}" stroke="{CYAN_BRD}" stroke-width="1" />
    <circle class="pulse" cx="796" cy="21" r="3" fill="{CYAN_BRIGHT}" filter="url(#cGlow)" />
    <text x="807" y="24.5" class="mono" font-size="9.5" font-weight="600" fill="{CYAN_BRIGHT}" letter-spacing="0.8">SEC SHELL [ONLINE]</text>

    <!-- Left Console Output -->
    <text x="34" y="78" class="mono" font-size="12.5" fill="{CYAN_BRIGHT}">thenuda@sec-ops</text>
    <text x="156" y="78" class="mono" font-size="12.5" fill="{TXT_MUTED}">:~$</text>
    <text x="184" y="78" class="mono" font-size="12.5" fill="{TXT_WHITE}">whoami --arsenal</text>
    <line x1="34" y1="90" x2="646" y2="90" stroke="{BORDER_DIM}" stroke-width="1" />

{chr(10).join(rows_svg)}

    <line x1="34" y1="252" x2="646" y2="252" stroke="{BORDER_DIM}" stroke-width="1" />
    <text x="34" y="282" class="mono" font-size="12.5" fill="{CYAN_BRIGHT}">thenuda@sec-ops</text>
    <text x="156" y="282" class="mono" font-size="12.5" fill="{TXT_MUTED}">:~$</text>
    <text x="184" y="282" class="mono" font-size="12.5" fill="{TXT_SLATE}">./monitor --live-defenses</text>
    <rect class="blink" x="374" y="270" width="8.5" height="14.5" fill="{CRIMSON}" filter="url(#cGlow)" />

    <!-- Right Animated Live Defense Monitor -->
    <line x1="674" y1="58" x2="674" y2="290" stroke="{BORDER_DIM}" stroke-width="1" />
    <text x="706" y="78" class="mono" font-size="10.5" font-weight="700" fill="{TXT_WHITE}" letter-spacing="1">DEFENSE TELEMETRY</text>
    <text x="706" y="95" class="mono" font-size="9.5" fill="{TXT_MUTED}">5 ACTIVE SECURITY LAYERS</text>
{chr(10).join(eq_svg)}
    <text x="802" y="278" text-anchor="middle" class="mono" font-size="9.5" fill="{CYAN_BRIGHT}" letter-spacing="1">STATUS: ALL MODULES ARMED</text>
  </g>

  <rect x="0.5" y="0.5" width="959" height="309" rx="14" fill="none" stroke="{BORDER}" stroke-width="1" />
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

    <!-- Eyebrow & Language Pill -->
    <text x="24" y="30" class="mono" font-size="10" font-weight="700" fill="{acc}" letter-spacing="1.1">{escape(num)} // {escape(tag)}</text>
    <rect x="{lang_x:.0f}" y="16" width="{lang_w:.0f}" height="22" rx="11" fill="{BG_ABYSS}" stroke="{BORDER_GLOW}" stroke-width="1" />
    <circle cx="{lang_x + 12:.0f}" cy="27" r="3.2" fill="{acc}" />
    <text x="{lang_x + 21:.0f}" y="30.5" class="mono" font-size="10.5" fill="{TXT_ICE}">{escape(lang)}</text>

    <!-- Bold Title -->
    <text x="24" y="58" class="sans" font-size="20" font-weight="800" fill="{TXT_WHITE}">{escape(repo)}</text>

    <!-- Clean 2-Line Description -->
    <text x="24" y="83" class="sans" font-size="12.5" fill="{TXT_SLATE}">{escape(line1)}</text>
    <text x="24" y="101" class="sans" font-size="12.5" fill="{TXT_SLATE}">{escape(line2)}</text>

    <!-- Pills -->
{chr(10).join(pills_svg)}

    <!-- Footer Strip -->
    <line x1="24" y1="147" x2="444" y2="147" stroke="{BORDER_DIM}" stroke-width="1" />
    <text x="24" y="165" class="mono" font-size="10.5" fill="{TXT_MUTED}">thenudasahas2008/{escape(repo)}</text>
    <text x="444" y="165" text-anchor="end" class="mono" font-size="10.5" font-weight="700" fill="{acc}">Explore ↗</text>
  </g>

  <rect x="0.5" y="0.5" width="467" height="177" rx="13" fill="none" stroke="{BORDER}" stroke-width="1" />
</svg>
'''


def build_footer_wave() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 112" width="960" height="112" role="img" aria-label="Thenuda Sahas Cyber Wave Footer">
  <defs>
    <linearGradient id="fwBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#080F1E" />
      <stop offset="100%" stop-color="#050811" />
    </linearGradient>
    <linearGradient id="waveCyan" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.1" />
      <stop offset="50%" stop-color="{CYAN_BRIGHT}" stop-opacity="0.75" />
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0.1" />
    </linearGradient>
    <linearGradient id="waveRed" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0.08" />
      <stop offset="50%" stop-color="{CRIMSON}" stop-opacity="0.6" />
      <stop offset="100%" stop-color="{CRIMSON}" stop-opacity="0.08" />
    </linearGradient>
    <linearGradient id="waveFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.16" />
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0" />
    </linearGradient>
    <filter id="wGlow" x="-20%" y="-40%" width="140%" height="180%">
      <feGaussianBlur stdDeviation="2.5" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <clipPath id="fwClip">
      <rect x="0.5" y="0.5" width="959" height="111" rx="14" />
    </clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .w1 {{ animation: slide1 9s linear infinite; }}
      .w2 {{ animation: slide2 13s linear infinite; }}
      @keyframes slide1 {{ from {{ transform: translateX(0px); }} to {{ transform: translateX(-480px); }} }}
      @keyframes slide2 {{ from {{ transform: translateX(-480px); }} to {{ transform: translateX(0px); }} }}
    </style>
  </defs>

  <g clip-path="url(#fwClip)">
    <rect width="960" height="112" fill="url(#fwBg)" />

    <!-- Animated Undulating Cyber Waves -->
    <g class="w1">
      <path d="M 0 82 Q 120 66 240 82 T 480 82 T 720 82 T 960 82 T 1200 82 T 1440 82 L 1440 112 L 0 112 Z" fill="url(#waveFill)" />
      <path d="M 0 82 Q 120 66 240 82 T 480 82 T 720 82 T 960 82 T 1200 82 T 1440 82" fill="none" stroke="url(#waveCyan)" stroke-width="1.8" filter="url(#wGlow)" />
    </g>
    <g class="w2">
      <path d="M 0 88 Q 120 102 240 88 T 480 88 T 720 88 T 960 88 T 1200 88 T 1440 88" fill="none" stroke="url(#waveRed)" stroke-width="1.4" />
    </g>

    <!-- Centered Minimalist Sign-Off -->
    <text x="480" y="34" text-anchor="middle" class="mono" font-size="12.5" font-weight="700" fill="{TXT_WHITE}" letter-spacing="2">THENUDA SAHAS</text>
    <text x="480" y="52" text-anchor="middle" class="mono" font-size="10" fill="{TXT_SLATE}" letter-spacing="1.4">CYBERSECURITY  <tspan fill="{CYAN}">◆</tspan>  SECURITY ENGINEERING  <tspan fill="{CRIMSON}">◆</tspan>  thenudasahas.site</text>
  </g>

  <rect x="0.5" y="0.5" width="959" height="111" rx="14" fill="none" stroke="{BORDER}" stroke-width="1" />
</svg>
'''


def main() -> None:
    files = {
        "hero-sentinel.svg": build_hero_sentinel(),
        "live-console.svg": build_live_console(),
        "card-sentinel-log.svg": build_flagship_card(
            "01",
            "SIEM PLATFORM",
            "sentinel-log",
            "Python",
            "Security log intelligence platform and SIEM with real-time",
            "threat detection rules and automated incident dossiers.",
            ["SIEM", "Threat Rules", "Real-Time"],
            "cyan",
        ),
        "card-prompt-sentry.svg": build_flagship_card(
            "02",
            "AI FIREWALL",
            "PromptSentry",
            "Python",
            "AI security gateway and LLM firewall built for real-time",
            "prompt injection filtering and jailbreak defense.",
            ["LLM Guard", "FastAPI", "Defense"],
            "crimson",
        ),
        "card-packet-sentry.svg": build_flagship_card(
            "03",
            "NETWORK IDS",
            "packet-sentry-ids",
            "Python",
            "Light-speed network packet analyzer and anomaly intrusion",
            "detection system for real-time protocol inspection.",
            ["Packet Audit", "IDS", "TCP/IP"],
            "cyan",
        ),
        "card-quest-completer.svg": build_flagship_card(
            "04",
            "WINDOWS UTILITY",
            "DiscordAllQuestCompleter",
            "C#",
            "Standalone Windows desktop utility that automatically",
            "detects and completes Discord Quests in the background.",
            ["Windows", "Node.js", "Standalone"],
            "crimson",
        ),
        "footer-wave.svg": build_footer_wave(),
    }

    for fname, content in files.items():
        (ASSETS_DIR / fname).write_text(content, encoding="utf-8")
        print(f"Generated assets/{fname} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
