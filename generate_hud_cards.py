from pathlib import Path
import html

OUT = Path(r"C:\team pi\ASKCODER15\assets")
OUT.mkdir(parents=True, exist_ok=True)

MISSIONS = [
    {
        "file": "card-auto-skill.svg",
        "code": "MISSION 01 // FLAGSHIP",
        "status": "LIVE V2.2.0",
        "title": "AUTO SKILL",
        "subtitle": "Universal AI Skill Router & Specialist Relay",
        "line1": "Local SQLite FTS5 router (<30ms, 0 deps, 0 idle RAM)",
        "line2": "with Glass-Box Receipt, Beginner Shield & Skill-Forge.",
        "tags": ["PYTHON", "SQLITE FTS5", "AI AGENTS", "OFFLINE"],
        "accent": "#FF1E2D",
        "icon": "bolt",
    },
    {
        "file": "card-nullvector.svg",
        "code": "MISSION 02 // IBM CALL FOR CODE",
        "status": "ACTIVE LAB",
        "title": "NULLVECTOR MVP",
        "subtitle": "The Immune System for AI-Generated Code",
        "line1": "Automated security testing, vulnerability detection,",
        "line2": "and verification shield for AI-coded applications.",
        "tags": ["PYTHON", "AI SECURITY", "VERIFICATION"],
        "accent": "#FF2E3B",
        "icon": "shield",
    },
    {
        "file": "card-bolkirana.svg",
        "code": "MISSION 03 // VOICE COMMERCE",
        "status": "DEPLOYED",
        "title": "BOLKIRANA",
        "subtitle": "Voice-First Multilingual Kirana Platform",
        "line1": "Natural voice grocery ordering & neighbourhood kirana",
        "line2": "store management built for everyday Indian commerce.",
        "tags": ["TYPESCRIPT", "VOICE AI", "FULL-STACK"],
        "accent": "#FF1E2D",
        "icon": "wave",
    },
    {
        "file": "card-radar.svg",
        "code": "MISSION 04 // EDGE TELEMETRY",
        "status": "LIVE EDGE",
        "title": "FREE WINDOW RADAR",
        "subtitle": "Serverless Edge Radar on Cloudflare",
        "line1": "Ultra-fast edge web application running globally on",
        "line2": "Cloudflare Workers for real-time window tracking.",
        "tags": ["CLOUDFLARE", "WORKERS", "EDGE WEB"],
        "accent": "#FF3B47",
        "icon": "radar",
    },
    {
        "file": "card-calltoteacher.svg",
        "code": "MISSION 05 // VOICE EDTECH",
        "status": "DEPLOYED",
        "title": "CALLTOTEACHER",
        "subtitle": "Interactive AI Voice Study Companion",
        "line1": "Conversational AI tutor that talks from your side to",
        "line2": "explain concepts and clear doubts in real time.",
        "tags": ["TYPESCRIPT", "VOICE AI", "EDTECH"],
        "accent": "#FF1E2D",
        "icon": "mic",
    },
    {
        "file": "card-mhtcet.svg",
        "code": "MISSION 06 // ANALYTICS",
        "status": "LIVE APP",
        "title": "MHT-CET TRACKER",
        "subtitle": "Exam Preparation & Velocity Tracker",
        "line1": "Clean progress dashboard tracking syllabus milestones,",
        "line2": "mock test scores, and daily study velocity.",
        "tags": ["WEB APP", "ANALYTICS", "EDTECH"],
        "accent": "#FF2E3B",
        "icon": "chart",
    },
    {
        "file": "card-ov-companion.svg",
        "code": "MISSION 07 // DESKTOP BRIDGE",
        "status": "ACTIVE",
        "title": "OV DESKTOP COMPANION",
        "subtitle": "Lightweight Local Workflow Utility",
        "line1": "Fast desktop companion bridge built to streamline",
        "line2": "AI commands and everyday developer shortcuts.",
        "tags": ["JAVASCRIPT", "DESKTOP", "AUTOMATION"],
        "accent": "#FF1E2D",
        "icon": "cube",
    },
    {
        "file": "card-bhavani.svg",
        "code": "MISSION 08 // CLASSROOM HUB",
        "status": "DEPLOYED",
        "title": "BHAVANI SCIENCE CLASS",
        "subtitle": "Modern Coaching & Student Portal",
        "line1": "Dedicated web platform organizing science lessons,",
        "line2": "schedules, and study resources for students.",
        "tags": ["TYPESCRIPT", "WEB PLATFORM", "UI/UX"],
        "accent": "#FF3B47",
        "icon": "atom",
    },
]

ICONS = {
    "bolt": '<polygon points="28,4 10,28 23,28 19,46 38,22 25,22" fill="#FF1E2D" fill-opacity="0.22" stroke="#FF1E2D" stroke-width="2"/>',
    "shield": '<path d="M24 5 L40 12 V25 C40 35 33 42 24 45 C15 42 8 35 8 25 V12 Z" fill="#FF1E2D" fill-opacity="0.18" stroke="#FF1E2D" stroke-width="2"/><path d="M17 25 L22 30 L32 19" fill="none" stroke="#FFFFFF" stroke-width="2.2"/>',
    "wave": '<rect x="8" y="20" width="4" height="12" fill="#FF1E2D"/><rect x="16" y="12" width="4" height="28" fill="#FF1E2D"/><rect x="24" y="6" width="4" height="40" fill="#FFFFFF"/><rect x="32" y="14" width="4" height="24" fill="#FF1E2D"/><rect x="40" y="21" width="4" height="10" fill="#FF1E2D"/>',
    "radar": '<circle cx="24" cy="24" r="18" fill="none" stroke="#FF1E2D" stroke-width="1.5" stroke-opacity="0.5"/><circle cx="24" cy="24" r="10" fill="none" stroke="#FF1E2D" stroke-width="1.5"/><line x1="24" y1="24" x2="38" y2="12" stroke="#FFFFFF" stroke-width="2"/><circle cx="24" cy="24" r="3" fill="#FF1E2D"/>',
    "mic": '<rect x="18" y="7" width="12" height="20" rx="6" fill="#FF1E2D" fill-opacity="0.22" stroke="#FF1E2D" stroke-width="2"/><path d="M12 24 C12 32 36 32 36 24" fill="none" stroke="#FFFFFF" stroke-width="2"/><line x1="24" y1="32" x2="24" y2="42" stroke="#FF1E2D" stroke-width="2"/>',
    "chart": '<rect x="8" y="28" width="7" height="14" fill="#FF1E2D" fill-opacity="0.5"/><rect x="20" y="18" width="7" height="24" fill="#FF1E2D"/><rect x="32" y="8" width="7" height="34" fill="#FFFFFF"/>',
    "cube": '<polygon points="24,6 40,15 24,24 8,15" fill="#FF1E2D" fill-opacity="0.24" stroke="#FF1E2D" stroke-width="1.8"/><polygon points="8,15 24,24 24,42 8,33" fill="#FF1E2D" fill-opacity="0.08" stroke="#FF1E2D" stroke-width="1.5"/><polygon points="40,15 24,24 24,42 40,33" fill="#FF1E2D" fill-opacity="0.16" stroke="#FF1E2D" stroke-width="1.5"/>',
    "atom": '<circle cx="24" cy="24" r="4" fill="#FFFFFF"/><ellipse cx="24" cy="24" rx="19" ry="7" fill="none" stroke="#FF1E2D" stroke-width="1.6" transform="rotate(30 24 24)"/><ellipse cx="24" cy="24" rx="19" ry="7" fill="none" stroke="#FF1E2D" stroke-width="1.6" transform="rotate(-30 24 24)"/>',
}

def build_card(m):
    tags_svg = []
    tx = 28
    for tag in m["tags"]:
        tw = len(tag) * 7.8 + 18
        tags_svg.append(
            f'<rect x="{tx}" y="196" width="{tw:.0f}" height="24" rx="4" fill="#FF1E2D" fill-opacity="0.12" stroke="#FF1E2D" stroke-opacity="0.45" stroke-width="1"/>'
            f'<text x="{tx + tw/2:.1f}" y="212" text-anchor="middle" fill="#FF6B74" font-size="10.5" font-weight="700" class="mono">{html.escape(tag)}</text>'
        )
        tx += tw + 9

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 244" width="580" height="244">
  <defs>
    <linearGradient id="cbg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#130508"/>
      <stop offset="55%" stop-color="#090406"/>
      <stop offset="100%" stop-color="#050507"/>
    </linearGradient>
    <style>
      .mono {{ font-family: ui-monospace, 'Cascadia Code', Consolas, monospace; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; }}
      @keyframes blink {{ 0%,100% {{ opacity: 0.35; }} 50% {{ opacity: 1; }} }}
      .led {{ animation: blink 2.2s ease-in-out infinite; }}
    </style>
  </defs>

  <!-- Chamfered Tactical Card Frame -->
  <polygon points="16,2 578,2 578,228 564,242 2,242 2,16" fill="url(#cbg)" stroke="#FF1E2D" stroke-opacity="0.45" stroke-width="1.4"/>
  <!-- Top Accent Header Strip -->
  <polygon points="16,2 578,2 578,34 2,34 2,16" fill="#FF1E2D" fill-opacity="0.12"/>
  <line x1="2" y1="34" x2="578" y2="34" stroke="#FF1E2D" stroke-opacity="0.32" stroke-width="1"/>

  <!-- Header Telemetry -->
  <circle class="led" cx="22" cy="18" r="4" fill="#FF1E2D"/>
  <text x="34" y="22" fill="#FF5C66" font-size="11" font-weight="700" class="mono" letter-spacing="1.6">{html.escape(m["code"])}</text>
  <rect x="466" y="8" width="98" height="19" rx="3" fill="#FF1E2D" fill-opacity="0.20" stroke="#FF1E2D" stroke-opacity="0.6" stroke-width="1"/>
  <text x="515" y="21" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="700" class="mono" letter-spacing="1">{html.escape(m["status"])}</text>

  <!-- 3D Wireframe Icon Box -->
  <g transform="translate(500, 56)">
    <rect x="0" y="0" width="54" height="54" rx="8" fill="#180609" stroke="#FF1E2D" stroke-opacity="0.35" stroke-width="1.2"/>
    <g transform="translate(3, 3)">{ICONS[m["icon"]]}</g>
  </g>

  <!-- Title & Subtitle -->
  <text x="28" y="82" fill="#FFFFFF" font-size="27" font-weight="800" class="sans" letter-spacing="-0.5">{html.escape(m["title"])}</text>
  <text x="28" y="108" fill="#FF4D58" font-size="13.5" font-weight="700" class="mono">{html.escape(m["subtitle"])}</text>

  <!-- Crisp 2-line Description -->
  <text x="28" y="142" fill="#D4D4D8" font-size="13.5" class="sans">{html.escape(m["line1"])}</text>
  <text x="28" y="164" fill="#A1A1AA" font-size="13.5" class="sans">{html.escape(m["line2"])}</text>

  <!-- Tech Tags -->
  {''.join(tags_svg)}

  <!-- Open Link Indicator -->
  <text x="556" y="213" text-anchor="end" fill="#FFFFFF" font-size="11" font-weight="700" class="mono" letter-spacing="1">OPEN ↗</text>

  <!-- Corner Brackets -->
  <polyline points="2,24 2,16 16,2 28,2" fill="none" stroke="#FF1E2D" stroke-width="2.4"/>
  <polyline points="552,242 564,242 578,228 578,216" fill="none" stroke="#FF1E2D" stroke-width="2.4"/>
</svg>'''
    (OUT / m["file"]).write_text(svg, encoding="utf-8")


def build_dossier():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 220" width="1200" height="220">
  <defs>
    <linearGradient id="dbg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#090406"/>
      <stop offset="50%" stop-color="#140508"/>
      <stop offset="100%" stop-color="#070406"/>
    </linearGradient>
    <style>
      .mono { font-family: ui-monospace, 'Cascadia Code', Consolas, monospace; }
      @keyframes blink { 0%,100% { opacity: 0.2; } 50% { opacity: 1; } }
      .cur { animation: blink 1.1s step-end infinite; }
    </style>
  </defs>
  <polygon points="18,2 1198,2 1198,202 1182,218 2,218 2,18" fill="url(#dbg)" stroke="#FF1E2D" stroke-opacity="0.45" stroke-width="1.4"/>
  <rect x="2" y="2" width="1196" height="32" fill="#FF1E2D" fill-opacity="0.14"/>
  <text x="26" y="22" fill="#FF5C66" font-size="11.5" font-weight="700" class="mono" letter-spacing="2.2">TERMINAL // OPERATOR_PROFILE.SYS — WHO AM I</text>
  <text x="1174" y="22" text-anchor="end" fill="#A1A1AA" font-size="11" class="mono">INDIA [UTC+05:30]</text>

  <text x="34" y="72" fill="#FF1E2D" font-size="14" font-weight="700" class="mono">$ whoami</text>
  <text x="130" y="72" fill="#FFFFFF" font-size="14" font-weight="700" class="mono">Anmol Dubey (ASKCODER15) — AI Engineer · Product Builder · Motion &amp; Video Designer</text>

  <text x="34" y="106" fill="#FF1E2D" font-size="14" font-weight="700" class="mono">$ mission</text>
  <text x="130" y="106" fill="#D4D4D8" font-size="14" class="mono">Building fast, zero-bloat AI developer tools, security systems &amp; 60fps programmatic motion graphics.</text>

  <text x="34" y="140" fill="#FF1E2D" font-size="14" font-weight="700" class="mono">$ focus</text>
  <text x="130" y="140" fill="#D4D4D8" font-size="14" class="mono">[01] AI Agent Orchestration   [02] AI Code Security   [03] Voice-First Apps   [04] 3D / Motion UI</text>

  <text x="34" y="178" fill="#FF5C66" font-size="14" font-weight="700" class="mono">$ status</text>
  <text x="130" y="178" fill="#4ADE9F" font-size="14" font-weight="700" class="mono">ONLINE // SHIPPING REAL PRODUCTS &amp; OPEN-SOURCE TOOLS</text>
  <rect class="cur" x="615" y="164" width="10" height="17" fill="#FF1E2D"/>
</svg>'''
    (OUT / "dossier-hud.svg").write_text(svg, encoding="utf-8")


for m in MISSIONS:
    build_card(m)
build_dossier()
print(f"Generated {len(MISSIONS)} animated HUD project cards + dossier-hud.svg in {OUT}")
