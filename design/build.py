#!/usr/bin/env python3
"""Build the images for the GitHub profile README.

Every image is an HTML page rendered by headless Chrome at 2x, then
converted to WebP. Needs Google Chrome and cwebp (`brew install webp`),
and a network connection for the Google Fonts.

    python3 design/build.py              # hero and every cover
    python3 design/build.py jarvis rag   # only the images whose slug contains a word
"""

import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

FONTS = (
    '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600'
    "&family=JetBrains+Mono:wght@500;600;700&family=Space+Grotesk:wght@500;600;700"
    '&display=block" rel="stylesheet">'
)

# Shrinks any [data-fit] element until it fits its width and the height in data-fit.
FIT_JS = """
<script>
(async () => {
  await document.fonts.ready;
  for (const el of document.querySelectorAll('[data-fit]')) {
    const maxH = parseFloat(el.dataset.fit);
    let s = parseFloat(getComputedStyle(el).fontSize);
    while ((el.scrollWidth > el.clientWidth + 0.5 || el.scrollHeight > maxH + 0.5) && s > 12) {
      s -= 0.5;
      el.style.fontSize = s + 'px';
    }
  }
})();
</script>
"""

BASE_CSS = """
html, body { margin: 0; background: transparent; }
* { box-sizing: border-box; }
.card {
  position: relative; overflow: hidden; border-radius: 16px;
  background:
    radial-gradient(380px 260px at 80% 52%, color-mix(in srgb, var(--a) 20%, transparent), transparent 72%),
    linear-gradient(160deg, #111830 0%, #0A0E1C 100%);
  box-shadow: inset 0 0 0 1px rgba(255,255,255,.09);
}
.grid {
  position: absolute; inset: 0;
  background-image:
    linear-gradient(rgba(255,255,255,.04) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,.04) 1px, transparent 1px);
  background-size: 24px 24px;
  -webkit-mask-image: linear-gradient(90deg, transparent 10%, #000 60%);
}
.topline {
  position: absolute; left: 0; right: 0; top: 0; height: 2px;
  background: linear-gradient(90deg, transparent 0%, var(--a) 35%, var(--b) 75%, transparent 100%);
}
.kicker {
  font: 600 11px/1 'JetBrains Mono', monospace; letter-spacing: .2em;
  text-transform: uppercase; color: var(--a);
}
.title {
  font: 700 36px/1.04 'Space Grotesk', sans-serif; letter-spacing: -.025em;
  color: #F8FAFC; margin-top: 12px;
}
.tag { font: 500 15px/1.4 'Inter', sans-serif; color: #A9B3C9; margin-top: 10px; }
.chips { position: absolute; display: flex; gap: 7px; }
.chip {
  font: 500 11px/1 'JetBrains Mono', monospace; color: #CBD5E1; white-space: nowrap;
  padding: 7px 10px; border-radius: 999px;
  border: 1px solid rgba(255,255,255,.14); background: rgba(255,255,255,.05);
}
.chip b { color: var(--a); font-weight: 700; }
.art { position: absolute; }
.art svg { width: 100%; height: 100%; display: block; overflow: visible; }
svg text { font-family: 'JetBrains Mono', monospace; }
"""

STANDARD_CSS = """
.card { width: 600px; height: 240px; }
.txt { position: absolute; left: 32px; top: 30px; width: 322px; }
.chips { left: 32px; bottom: 24px; }
.art { right: 14px; top: 18px; width: 228px; height: 206px; }
"""

COMPACT_CSS = """
.card { width: 600px; height: 300px; }
.txt { position: absolute; left: 34px; top: 36px; width: 272px; }
.kicker { font-size: 14px; }
.title { font-size: 44px; margin-top: 16px; }
.chips { left: 34px; bottom: 32px; }
.chip { font-size: 14px; padding: 8px 12px; }
.art { right: 14px; top: 34px; width: 248px; height: 226px; }
"""

PANEL = "#131B2F"
EDGE = "rgba(255,255,255,.16)"
PAPER = "#F4F1E8"
TEXT = "#E2E8F0"
MUTED = "#8B96AE"

# ---------------------------------------------------------------- illustrations
# Each is drawn in a 220 x 200 box. $A and $B are the card's two accent colours.

ART_REVIEWER = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <g transform="rotate(-8 100 100)"><rect x="40" y="24" width="112" height="150" rx="7" fill="#1A2238" stroke="{EDGE}"/></g>
  <g transform="rotate(2 100 100)">
    <rect x="44" y="16" width="118" height="160" rx="7" fill="{PAPER}"/>
    <rect x="58" y="30" width="74" height="8" rx="4" fill="#1E2A44"/>
    <rect x="58" y="44" width="46" height="5" rx="2.5" fill="#97A0B3"/>
    <rect x="58" y="60" width="90" height="4" rx="2" fill="#C5CAD5"/>
    <rect x="55" y="68" width="92" height="10" rx="2" fill="$A" opacity=".5"/>
    <rect x="58" y="71" width="86" height="4" rx="2" fill="#7D8597"/>
    <rect x="58" y="84" width="80" height="4" rx="2" fill="#C5CAD5"/>
    <rect x="58" y="96" width="90" height="4" rx="2" fill="#C5CAD5"/>
    <rect x="58" y="108" width="64" height="4" rx="2" fill="#C5CAD5"/>
    <path d="M58 121 q3-4 6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0" stroke="#E5484D" stroke-width="2" fill="none"/>
    <rect x="58" y="132" width="44" height="4" rx="2" fill="#C5CAD5"/>
    <rect x="58" y="144" width="70" height="4" rx="2" fill="#C5CAD5"/>
  </g>
  <path d="M168 46 C160 56 156 62 148 70" stroke="$A" stroke-width="1.6" stroke-dasharray="3 3" fill="none"/>
  <rect x="160" y="22" width="52" height="26" rx="8" fill="$A"/>
  <text x="186" y="39.5" text-anchor="middle" font-size="12" font-weight="700" fill="#1A1206">W1</text>
  <path d="M30 116 C40 118 48 120 56 120" stroke="#E5484D" stroke-width="1.6" stroke-dasharray="3 3" fill="none"/>
  <rect x="0" y="102" width="40" height="24" rx="8" fill="#E5484D"/>
  <text x="20" y="118.5" text-anchor="middle" font-size="12" font-weight="700" fill="#FFF">W2</text>
  <circle cx="150" cy="142" r="27" fill="rgba(255,255,255,.94)" stroke="$A" stroke-width="7"/>
  <path d="M138 142 l8 9 l16-19" stroke="#2F9E6A" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="170" y1="162" x2="192" y2="186" stroke="$A" stroke-width="10" stroke-linecap="round"/>
</svg>
"""

ART_DIAGRAMS = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8z" fill="$A"/></marker>
    <marker id="ar2" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8z" fill="{MUTED}"/></marker>
  </defs>
  <path d="M80 29 H138" stroke="$A" stroke-width="2" marker-end="url(#ar)"/>
  <text x="109" y="22" text-anchor="middle" font-size="9" fill="{MUTED}">login</text>
  <path d="M177 46 C177 70 150 84 132 94" stroke="$A" stroke-width="2" fill="none" marker-end="url(#ar)"/>
  <path d="M126 116 C140 132 162 140 172 152" stroke="$A" stroke-width="2" fill="none" marker-end="url(#ar)"/>
  <text x="162" y="130" font-size="9" fill="{MUTED}">yes</text>
  <path d="M94 116 C80 132 58 140 48 152" stroke="$A" stroke-width="2" fill="none" marker-end="url(#ar)"/>
  <text x="46" y="130" font-size="9" fill="{MUTED}">no</text>
  <path d="M22 156 V50" stroke="{MUTED}" stroke-width="1.6" stroke-dasharray="4 4" marker-end="url(#ar2)"/>
  <text x="28" y="106" font-size="9" fill="{MUTED}">retry</text>
  <rect x="8" y="14" width="72" height="30" rx="8" fill="{PANEL}" stroke="$A" stroke-width="1.5"/>
  <text x="44" y="33" text-anchor="middle" font-size="11" fill="{TEXT}">Client</text>
  <rect x="140" y="14" width="72" height="30" rx="8" fill="{PANEL}" stroke="$A" stroke-width="1.5"/>
  <text x="176" y="33" text-anchor="middle" font-size="11" fill="{TEXT}">Auth</text>
  <path d="M110 76 L138 102 L110 128 L82 102 Z" fill="#1E1A3A" stroke="$B" stroke-width="1.8"/>
  <text x="110" y="106" text-anchor="middle" font-size="11" fill="{TEXT}">ok?</text>
  <rect x="8" y="156" width="72" height="30" rx="8" fill="{PANEL}" stroke="$A" stroke-width="1.5"/>
  <text x="44" y="175" text-anchor="middle" font-size="11" fill="{TEXT}">Retry</text>
  <rect x="140" y="156" width="72" height="30" rx="8" fill="$A"/>
  <text x="176" y="175" text-anchor="middle" font-size="11" font-weight="700" fill="#06202E">Token</text>
</svg>
"""

ART_JARVIS = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="8" width="216" height="184" rx="12" fill="{PANEL}" stroke="{EDGE}"/>
  <circle cx="18" cy="24" r="4" fill="#E5484D"/><circle cx="31" cy="24" r="4" fill="#F5B041"/><circle cx="44" cy="24" r="4" fill="#34D399"/>
  <text x="58" y="27.5" font-size="9" fill="{MUTED}">jarvis shop job.sbatch</text>
  <line x1="2" y1="38" x2="218" y2="38" stroke="{EDGE}"/>
  <line x1="150" y1="48" x2="150" y2="176" stroke="#F5B041" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="150" y="186" text-anchor="middle" font-size="8.5" fill="#F5B041">wait budget</text>
  <text x="12" y="63" font-size="9.5" fill="{TEXT}">h100sxm</text>
  <rect x="70" y="55" width="138" height="10" rx="5" fill="#E5484D" opacity=".75"/>
  <text x="12" y="93" font-size="9.5" fill="{TEXT}">h100</text>
  <rect x="70" y="85" width="112" height="10" rx="5" fill="#E5484D" opacity=".75"/>
  <rect x="6" y="110" width="208" height="26" rx="7" fill="color-mix(in srgb, $A 14%, transparent)" stroke="$A" stroke-width="1.2"/>
  <text x="12" y="127" font-size="9.5" font-weight="700" fill="$A">h200</text>
  <rect x="70" y="118" width="58" height="10" rx="5" fill="$A"/>
  <path d="M136 123 l5 5 l9-10" stroke="$A" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="12" y="157" font-size="9.5" fill="{TEXT}">l40s</text>
  <rect x="70" y="149" width="34" height="10" rx="5" fill="$A" opacity=".55"/>
</svg>
"""

ART_DAYONE = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="8" width="216" height="184" rx="12" fill="{PANEL}" stroke="{EDGE}"/>
  <text x="14" y="30" font-size="9.5" font-weight="700" fill="$A">spec/</text>
  <text x="26" y="48" font-size="9" fill="{TEXT}">INDEX.md</text>
  <text x="26" y="64" font-size="9" fill="{TEXT}">product.md</text>
  <text x="26" y="80" font-size="9" fill="{TEXT}">capabilities/</text>
  <text x="40" y="96" font-size="8.5" fill="{MUTED}">01_add_a_book.md</text>
  <text x="40" y="111" font-size="8.5" fill="{MUTED}">02_mark_it_read.md</text>
  <text x="26" y="127" font-size="9" fill="{TEXT}">data.md  rules.md  access.md</text>
  <text x="26" y="143" font-size="9" fill="{TEXT}">left_to_builder.md</text>
  <text x="26" y="159" font-size="9" fill="{TEXT}">roadmap.md  tasks/</text>
  <text x="26" y="175" font-size="9" fill="{TEXT}">decisions_log.md</text>
  <rect x="124" y="22" width="88" height="30" rx="7" fill="color-mix(in srgb, $A 14%, transparent)" stroke="$A" stroke-width="1.2"/>
  <text x="131" y="35" font-size="7" font-weight="700" fill="$A">P6: what goes wrong?</text>
  <text x="131" y="46" font-size="7.5" fill="{MUTED}">looks good · all set</text>
  <path d="M128 40 L108 60" stroke="$A" stroke-width="1.2" fill="none" stroke-dasharray="3 2"/>
  <rect x="128" y="62" width="82" height="22" rx="7" fill="color-mix(in srgb, $B 12%, transparent)" stroke="$B" stroke-width="1.2"/>
  <text x="136" y="76" font-size="7.5" font-weight="700" fill="$B">[t:02-7]  traced</text>
  <rect x="128" y="150" width="82" height="34" rx="7" fill="{PANEL}" stroke="{EDGE}"/>
  <text x="136" y="164" font-size="7.5" fill="{TEXT}">check_spec.py</text>
  <path d="M136 176 l4 4 l8-9" stroke="#34D399" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="154" y="179" font-size="7.5" fill="{MUTED}">0 findings</text>
</svg>
"""

ART_WSL = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="4" y="66" width="84" height="86" rx="10" fill="{PANEL}" stroke="{EDGE}"/>
  <line x1="4" y1="82" x2="88" y2="82" stroke="{EDGE}"/>
  <circle cx="15" cy="74" r="3" fill="{MUTED}"/><circle cx="25" cy="74" r="3" fill="{MUTED}"/>
  <text x="16" y="114" font-size="22" font-weight="700" fill="$B">&gt;_</text>
  <rect x="16" y="126" width="54" height="4" rx="2" fill="{MUTED}" opacity=".6"/>
  <rect x="16" y="135" width="38" height="4" rx="2" fill="{MUTED}" opacity=".6"/>
  <text x="46" y="170" text-anchor="middle" font-size="10" font-weight="600" fill="{TEXT}">WSL</text>
  <rect x="128" y="44" width="88" height="108" rx="10" fill="#EEF2F7"/>
  <path d="M128 54 a10 10 0 0 1 10-10 h68 a10 10 0 0 1 10 10 v10 h-88z" fill="#D5DCE6"/>
  <circle cx="139" cy="54" r="3" fill="#E5484D"/><circle cx="149" cy="54" r="3" fill="#F5B041"/><circle cx="159" cy="54" r="3" fill="#34D399"/>
  <rect x="136" y="72" width="72" height="9" rx="4.5" fill="#FFFFFF" stroke="#C9D1DD"/>
  <rect x="136" y="90" width="44" height="6" rx="3" fill="#1E2A44"/>
  <rect x="136" y="102" width="72" height="4" rx="2" fill="#B5BECC"/>
  <rect x="136" y="111" width="62" height="4" rx="2" fill="#B5BECC"/>
  <rect x="136" y="124" width="34" height="16" rx="5" fill="$A"/>
  <text x="172" y="170" text-anchor="middle" font-size="10" font-weight="600" fill="{TEXT}">Windows</text>
  <path d="M88 100 C100 50 116 48 128 84" stroke="$A" stroke-width="3.4" fill="none" stroke-dasharray="1 7" stroke-linecap="round"/>
  <rect x="88" y="30" width="44" height="22" rx="11" fill="$A"/>
  <text x="110" y="45" text-anchor="middle" font-size="10" font-weight="700" fill="#2A0808">CDP</text>
</svg>
"""

ART_MISSION = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="8" width="216" height="184" rx="12" fill="{PANEL}" stroke="{EDGE}"/>
  <path d="M14 29 l7 -9 v9 z" fill="$A"/><path d="M23 20 l7 9 h-7 z" fill="$A" opacity=".55"/>
  <text x="36" y="28.5" font-size="9" font-weight="700" fill="{TEXT}">MISSION CONTROL</text>
  <circle cx="204" cy="24" r="3.5" fill="#34D399"/>
  <line x1="2" y1="38" x2="218" y2="38" stroke="{EDGE}"/>
  <rect x="12" y="47" width="42" height="18" rx="4" fill="#15803D"/>
  <text x="33" y="60" text-anchor="middle" font-size="10" font-weight="700" fill="#F8FAFC">GO</text>
  <text x="61" y="59.5" font-size="8" fill="#34D399">ALL NOMINAL</text>
  <rect x="156" y="47" width="52" height="18" rx="4" fill="$B"/>
  <text x="182" y="59.5" text-anchor="middle" font-size="9" font-weight="700" fill="#1A1204">12.4M</text>
  <rect x="12" y="74" width="62" height="32" rx="6" fill="#14532D"/>
  <text x="43" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#F8FAFC">3</text>
  <text x="43" y="101" text-anchor="middle" font-size="6.5" fill="#34D399">ACTIVE</text>
  <rect x="79" y="74" width="62" height="32" rx="6" fill="#161D33"/>
  <text x="110" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="{MUTED}">0</text>
  <text x="110" y="101" text-anchor="middle" font-size="6.5" fill="{MUTED}">HOLD</text>
  <rect x="146" y="74" width="62" height="32" rx="6" fill="#0C4A6E"/>
  <text x="177" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#F8FAFC">2</text>
  <text x="177" y="101" text-anchor="middle" font-size="6.5" fill="#38BDF8">DONE</text>
  <rect x="8" y="114" width="204" height="22" rx="6" fill="color-mix(in srgb, $A 14%, transparent)" stroke="$A" stroke-width="1.2"/>
  <rect x="15" y="119" width="3" height="12" rx="1.5" fill="#34D399"/>
  <text x="24" y="129" font-size="8.5" font-weight="700" fill="{TEXT}">PRICING</text>
  <rect x="76" y="122" width="7" height="5" rx="1" fill="#34D399"/><rect x="85" y="122" width="7" height="5" rx="1" fill="#34D399"/><rect x="94" y="122" width="7" height="5" rx="1" fill="#34D399"/><rect x="103" y="122" width="7" height="5" rx="1" fill="#2A3350"/><rect x="112" y="122" width="7" height="5" rx="1" fill="#2A3350"/>
  <rect x="128" y="122" width="56" height="5" rx="2.5" fill="{MUTED}" opacity=".5"/>
  <rect x="15" y="143" width="3" height="12" rx="1.5" fill="#34D399"/>
  <text x="24" y="153" font-size="8.5" font-weight="700" fill="{TEXT}">REVIEWER</text>
  <rect x="76" y="146" width="7" height="5" rx="1" fill="#34D399"/><rect x="85" y="146" width="7" height="5" rx="1" fill="#34D399"/><rect x="94" y="146" width="7" height="5" rx="1" fill="#2A3350"/><rect x="103" y="146" width="7" height="5" rx="1" fill="#2A3350"/><rect x="112" y="146" width="7" height="5" rx="1" fill="#2A3350"/>
  <rect x="128" y="146" width="72" height="5" rx="2.5" fill="{MUTED}" opacity=".5"/>
  <rect x="15" y="166" width="3" height="12" rx="1.5" fill="#38BDF8"/>
  <text x="24" y="176" font-size="8.5" font-weight="700" fill="{TEXT}">SUMMARY</text>
  <path d="M77 172 l3 3 l6 -7" stroke="#38BDF8" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="92" y="169" width="44" height="5" rx="2.5" fill="{MUTED}" opacity=".5"/>
  <path d="M190 124 l0 17 l4.5 -4 l3.5 8 l3 -1.4 l-3.5 -7.8 l6 -.6 z" fill="#F8FAFC" stroke="#0A0E1C" stroke-width="1"/>
</svg>
"""

ART_PRESENTATION = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="6" y="14" width="180" height="116" rx="12" fill="#17142E" stroke="$A" stroke-width="1.6"/>
  <rect x="22" y="30" width="64" height="7" rx="3.5" fill="rgba(255,255,255,.55)"/>
  <path d="M26 112 C66 108 92 48 124 52 S160 104 172 108" stroke="$A" stroke-width="3.2" fill="none" stroke-linecap="round"/>
  <circle cx="26" cy="112" r="5" fill="$B"/>
  <circle cx="124" cy="52" r="6" fill="$B"/>
  <circle cx="172" cy="108" r="5" fill="$B"/>
  <text x="124" y="40" text-anchor="middle" font-size="8.5" fill="{MUTED}">turn</text>
  <rect x="90" y="130" width="12" height="16" fill="#2A2550"/>
  <rect x="70" y="144" width="52" height="5" rx="2.5" fill="#2A2550"/>
  <rect x="6" y="160" width="118" height="28" rx="9" fill="color-mix(in srgb, $A 16%, transparent)" stroke="$A" stroke-width="1.2"/>
  <text x="16" y="178" font-size="10" fill="{TEXT}"><tspan font-weight="700" fill="$A">F1</tspan> fix + source</text>
  <circle cx="178" cy="162" r="26" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="6"/>
  <circle cx="178" cy="162" r="26" fill="none" stroke="$B" stroke-width="6" stroke-linecap="round"
          stroke-dasharray="118 200" transform="rotate(-90 178 162)"/>
  <line x1="178" y1="162" x2="178" y2="148" stroke="{TEXT}" stroke-width="2.4" stroke-linecap="round"/>
  <line x1="178" y1="162" x2="188" y2="166" stroke="{TEXT}" stroke-width="2.4" stroke-linecap="round"/>
</svg>
"""

ART_SPECIAL_ED = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <path d="M110 176 C88 164 46 160 12 168 V82 C46 74 88 78 110 92 Z" fill="{PAPER}"/>
  <path d="M110 176 C132 164 174 160 208 168 V82 C174 74 132 78 110 92 Z" fill="#E8E3D6"/>
  <line x1="110" y1="92" x2="110" y2="176" stroke="#BFB8A6" stroke-width="1.5"/>
  <g stroke="#B9BFCB" stroke-width="3.5" stroke-linecap="round">
    <path d="M26 104 C50 99 78 100 96 108"/><path d="M26 118 C50 113 78 114 96 122"/>
    <path d="M26 132 C50 127 70 128 84 133"/><path d="M26 146 C50 141 78 142 96 150"/>
    <path d="M124 108 C142 100 170 99 194 104"/><path d="M124 122 C142 114 170 113 194 118"/>
    <path d="M124 136 C142 128 160 127 180 130"/>
  </g>
  <path d="M120 134 C130 129 142 128 152 129" stroke="$A" stroke-width="6" stroke-linecap="round" opacity=".6"/>
  <rect x="104" y="6" width="104" height="50" rx="14" fill="$A"/>
  <path d="M136 56 L130 70 L150 56 Z" fill="$A"/>
  <path d="M118 31 l7 7 l13-15" stroke="#05302A" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="146" y="22" width="50" height="5" rx="2.5" fill="#05302A" opacity=".7"/>
  <rect x="146" y="34" width="36" height="5" rx="2.5" fill="#05302A" opacity=".45"/>
  <rect x="6" y="20" width="40" height="20" rx="6" fill="none" stroke="$B" stroke-width="1.4"/>
  <text x="26" y="34" text-anchor="middle" font-size="10" fill="$B">[12]</text>
  <rect x="40" y="48" width="40" height="20" rx="6" fill="none" stroke="$B" stroke-width="1.4"/>
  <text x="60" y="62" text-anchor="middle" font-size="10" fill="$B">[47]</text>
</svg>
"""

ART_CARUCA = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="4" y="10" width="146" height="44" rx="9" fill="{PANEL}" stroke="{EDGE}"/>
  <text x="16" y="37" font-size="12" fill="{TEXT}"><tspan fill="$A">$</tspan> cut -d, -f2 f</text>
  <rect x="160" y="16" width="54" height="32" rx="9" fill="$B"/>
  <text x="187" y="36.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0B1020">LLM</text>
  <path d="M77 54 V90" stroke="$A" stroke-width="2" stroke-dasharray="3 3"/>
  <path d="M187 48 C187 76 140 84 112 96" stroke="$B" stroke-width="1.6" fill="none" stroke-dasharray="3 3"/>
  <rect x="78" y="94" width="64" height="26" rx="13" fill="$A"/>
  <text x="110" y="111" text-anchor="middle" font-size="11" font-weight="700" fill="#08142A">cut</text>
  <path d="M96 120 L40 152 M110 120 V152 M124 120 L180 152" stroke="{MUTED}" stroke-width="1.6"/>
  <rect x="4" y="152" width="68" height="26" rx="8" fill="{PANEL}" stroke="$A" stroke-width="1.2"/>
  <text x="38" y="169" text-anchor="middle" font-size="10" fill="{TEXT}">-d DELIM</text>
  <rect x="78" y="152" width="64" height="26" rx="8" fill="{PANEL}" stroke="$A" stroke-width="1.2"/>
  <text x="110" y="169" text-anchor="middle" font-size="10" fill="{TEXT}">-f LIST</text>
  <rect x="148" y="152" width="68" height="26" rx="8" fill="{PANEL}" stroke="$A" stroke-width="1.2"/>
  <text x="182" y="169" text-anchor="middle" font-size="10" fill="{TEXT}">FILE…</text>
</svg>
"""

ART_NAIVE = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="4" y="10" width="124" height="70" rx="9" fill="{PANEL}" stroke="{EDGE}"/>
  <circle cx="16" cy="22" r="3" fill="#F87171"/><circle cx="26" cy="22" r="3" fill="#FBBF24"/><circle cx="36" cy="22" r="3" fill="#34D399"/>
  <text x="14" y="46" font-size="11" fill="{TEXT}"><tspan fill="$A">&gt;</tspan> write sort's</text>
  <text x="14" y="62" font-size="11" fill="{TEXT}">  spec files</text>
  <rect x="72" y="66" width="6" height="11" fill="$A"/>
  <path d="M128 30 C150 30 154 22 166 22" stroke="$A" stroke-width="1.8" fill="none" stroke-dasharray="3 3"/>
  <path d="M128 60 C150 60 154 66 166 66" stroke="$A" stroke-width="1.8" fill="none" stroke-dasharray="3 3"/>
  <rect x="166" y="6" width="50" height="34" rx="6" fill="{PAPER}"/>
  <text x="191" y="27" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1E2A44">syntax</text>
  <rect x="166" y="50" width="50" height="34" rx="6" fill="{PAPER}"/>
  <text x="191" y="71" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1E2A44">PaSh</text>
  <g font-size="10" fill="{TEXT}">
    <text x="4" y="118">Caruca</text><text x="4" y="146">agent</text><text x="4" y="174">truth</text>
  </g>
  <rect x="56" y="108" width="160" height="14" rx="7" fill="#1A2440"/>
  <rect x="56" y="108" width="134" height="14" rx="7" fill="$B"/>
  <rect x="56" y="136" width="160" height="14" rx="7" fill="#1A2440"/>
  <rect x="56" y="136" width="134" height="14" rx="7" fill="$A"/>
  <rect x="56" y="164" width="160" height="14" rx="7" fill="#1A2440"/>
  <rect x="56" y="164" width="160" height="14" rx="7" fill="{MUTED}" opacity=".7"/>
</svg>
"""

ART_RESCORE = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <text x="4" y="14" font-size="9.5" fill="{MUTED}">8-bit scan, every row</text>
  <g fill="$B">
    <rect x="4" y="36" width="6" height="44" rx="2" opacity=".35"/><rect x="13" y="40" width="6" height="40" rx="2" opacity=".35"/>
    <rect x="22" y="36" width="6" height="44" rx="2" opacity=".35"/><rect x="31" y="56" width="6" height="24" rx="2" opacity=".35"/>
    <rect x="40" y="20" width="6" height="60" rx="2"/><rect x="49" y="46" width="6" height="34" rx="2" opacity=".35"/>
    <rect x="58" y="36" width="6" height="44" rx="2" opacity=".35"/><rect x="67" y="62" width="6" height="18" rx="2" opacity=".35"/>
    <rect x="76" y="16" width="6" height="64" rx="2"/><rect x="85" y="38" width="6" height="42" rx="2" opacity=".35"/>
    <rect x="94" y="50" width="6" height="30" rx="2" opacity=".35"/><rect x="103" y="18" width="6" height="62" rx="2"/>
    <rect x="112" y="34" width="6" height="46" rx="2" opacity=".35"/><rect x="121" y="58" width="6" height="22" rx="2" opacity=".35"/>
    <rect x="130" y="36" width="6" height="44" rx="2" opacity=".35"/><rect x="139" y="44" width="6" height="36" rx="2" opacity=".35"/>
    <rect x="148" y="14" width="6" height="66" rx="2"/><rect x="157" y="52" width="6" height="28" rx="2" opacity=".35"/>
    <rect x="166" y="36" width="6" height="44" rx="2" opacity=".35"/><rect x="175" y="60" width="6" height="20" rx="2" opacity=".35"/>
    <rect x="184" y="36" width="6" height="44" rx="2" opacity=".35"/><rect x="193" y="36" width="6" height="44" rx="2" opacity=".35"/>
    <rect x="202" y="48" width="6" height="32" rx="2" opacity=".35"/><rect x="211" y="20" width="6" height="60" rx="2"/>
  </g>
  <path d="M2 30 H218" stroke="$A" stroke-width="1.4" stroke-dasharray="4 3"/>
  
  <path d="M110 90 V110" stroke="{MUTED}" stroke-width="2" stroke-linecap="round"/>
  <path d="M104 104 l6 7 l6 -7" stroke="{MUTED}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="24" y="120" width="172" height="30" rx="9" fill="{PANEL}" stroke="$A" stroke-width="1.4"/>
  <text x="110" y="139.5" text-anchor="middle" font-size="11" fill="{TEXT}">certified window <tspan fill="$A" font-weight="700">31 rows</tspan></text>
  <rect x="24" y="160" width="172" height="30" rx="9" fill="$A"/>
  <text x="110" y="179.5" text-anchor="middle" font-size="10" font-weight="700" fill="#08142A">fp32 rescore = exact top 10</text>
</svg>
"""

ART_AUTOMATA = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <defs><marker id="am" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8z" fill="{TEXT}"/></marker></defs>
  <path d="M2 92 H16" stroke="{TEXT}" stroke-width="1.8" marker-end="url(#am)"/>
  <path d="M54 78 C70 56 82 50 92 50" stroke="{TEXT}" stroke-width="1.8" fill="none" marker-end="url(#am)"/>
  <text x="66" y="56" font-size="11" fill="$A">0</text>
  <path d="M132 50 C144 50 156 58 168 76" stroke="{TEXT}" stroke-width="1.8" fill="none" marker-end="url(#am)"/>
  <text x="152" y="54" font-size="11" fill="$A">1</text>
  <path d="M174 110 C150 132 64 132 48 112" stroke="{TEXT}" stroke-width="1.8" fill="none" marker-end="url(#am)"/>
  <text x="110" y="140" text-anchor="middle" font-size="11" fill="$A">0, 1</text>
  <path d="M104 30 C96 6 128 6 120 30" stroke="{TEXT}" stroke-width="1.8" fill="none" marker-end="url(#am)"/>
  <text x="112" y="10" text-anchor="middle" font-size="11" fill="$A">0</text>
  <circle cx="38" cy="92" r="21" fill="{PANEL}" stroke="$A" stroke-width="2"/>
  <text x="38" y="96" text-anchor="middle" font-size="12" fill="{TEXT}">q0</text>
  <circle cx="112" cy="50" r="21" fill="{PANEL}" stroke="$A" stroke-width="2"/>
  <text x="112" y="54" text-anchor="middle" font-size="12" fill="{TEXT}">q1</text>
  <circle cx="186" cy="92" r="23" fill="none" stroke="$A" stroke-width="2"/>
  <circle cx="186" cy="92" r="17" fill="$A"/>
  <text x="186" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#1F1A04">q2</text>
  <g font-size="12" text-anchor="middle">
    <rect x="10" y="160" width="200" height="28" rx="4" fill="{PANEL}" stroke="{EDGE}"/>
    <path d="M35 160 V188 M60 160 V188 M85 160 V188 M110 160 V188 M135 160 V188 M160 160 V188 M185 160 V188" stroke="{EDGE}"/>
    <text x="22.5" y="178" fill="{MUTED}">0</text><text x="47.5" y="178" fill="{MUTED}">1</text>
    <text x="72.5" y="178" fill="{MUTED}">1</text>
    <rect x="85" y="160" width="25" height="28" fill="color-mix(in srgb, $A 22%, transparent)" stroke="$A" stroke-width="1.5"/>
    <text x="97.5" y="178" fill="$A" font-weight="700">0</text>
    <text x="122.5" y="178" fill="{MUTED}">1</text><text x="147.5" y="178" fill="{MUTED}">0</text>
    <text x="172.5" y="178" fill="{MUTED}">␣</text><text x="197.5" y="178" fill="{MUTED}">␣</text>
  </g>
  <path d="M97.5 156 l-6 -9 h12 z" fill="$A"/>
</svg>
"""

ART_COMPLEXITY = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="54" cy="62" rx="50" ry="46" fill="color-mix(in srgb, $A 8%, transparent)" stroke="$A" stroke-width="1.6"/>
  <ellipse cx="50" cy="72" rx="34" ry="30" fill="color-mix(in srgb, $B 10%, transparent)" stroke="$B" stroke-width="1.4"/>
  <ellipse cx="46" cy="82" rx="19" ry="15" fill="{PANEL}" stroke="{TEXT}" stroke-width="1.3"/>
  <text x="54" y="28" text-anchor="middle" font-size="9" fill="$A">DEC</text>
  <text x="50" y="52" text-anchor="middle" font-size="9" fill="$B">CFL</text>
  <text x="46" y="85" text-anchor="middle" font-size="9" fill="{TEXT}">REG</text>
  <g stroke="{EDGE}" stroke-width="1">
    <rect x="118" y="10" width="96" height="96" rx="6" fill="{PANEL}"/>
    <path d="M118 29.2 H214 M118 48.4 H214 M118 67.6 H214 M118 86.8 H214"/>
    <path d="M137.2 10 V106 M156.4 10 V106 M175.6 10 V106 M194.8 10 V106"/>
  </g>
  <g font-size="8.5" text-anchor="middle" fill="{MUTED}">
    <text x="127.6" y="22.6">#</text><text x="146.8" y="22.6">q0</text><text x="166" y="22.6">1</text><text x="185.2" y="22.6">0</text><text x="204.4" y="22.6">#</text>
    <text x="127.6" y="41.8">#</text><text x="146.8" y="41.8">1</text><text x="166" y="41.8">q1</text><text x="185.2" y="41.8">0</text><text x="204.4" y="41.8">#</text>
    <text x="127.6" y="61">#</text><text x="146.8" y="61">1</text><text x="166" y="61">0</text><text x="185.2" y="61">q2</text><text x="204.4" y="61">#</text>
  </g>
  <rect x="137.2" y="29.2" width="57.6" height="38.4" rx="3" fill="color-mix(in srgb, $A 18%, transparent)" stroke="$A" stroke-width="2"/>
  <text x="166" y="122" text-anchor="middle" font-size="8.5" fill="{MUTED}">legal 2×3 window</text>
  <rect x="6" y="132" width="98" height="30" rx="9" fill="color-mix(in srgb, $A 16%, transparent)" stroke="$A" stroke-width="1.2"/>
  <text x="55" y="151" text-anchor="middle" font-size="12" fill="{TEXT}"><tspan font-weight="700" fill="$A">P</tspan> ?= <tspan font-weight="700" fill="$A">NP</tspan></text>
  <rect x="116" y="138" width="98" height="24" rx="7" fill="none" stroke="$B" stroke-width="1.3"/>
  <path d="M126 146 l5 4 l-5 4" stroke="$B" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="140" y="154" font-size="9.5" fill="$B">hint 1 of 3</text>
  <rect x="6" y="172" width="208" height="18" rx="4" fill="{PANEL}" stroke="{EDGE}"/>
  <path d="M32 172 V190 M58 172 V190 M84 172 V190 M110 172 V190 M136 172 V190 M162 172 V190 M188 172 V190" stroke="{EDGE}"/>
  <g font-size="9" text-anchor="middle" fill="{MUTED}"><text x="19" y="185">a</text><text x="45" y="185">a</text><text x="71" y="185">b</text>
    <text x="123" y="185">c</text><text x="149" y="185">c</text><text x="175" y="185">␣</text><text x="201" y="185">␣</text></g>
  <rect x="84" y="172" width="26" height="18" fill="color-mix(in srgb, $B 22%, transparent)" stroke="$B" stroke-width="1.4"/>
  <text x="97" y="185" text-anchor="middle" font-size="9" font-weight="700" fill="$B">b</text>
</svg>
"""

ART_RAG = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <path d="M6 30 h52 l18 18 v92 a6 6 0 0 1-6 6 h-64 a6 6 0 0 1-6-6 v-104 a6 6 0 0 1 6-6z" fill="{PAPER}"/>
  <path d="M58 30 v18 h18z" fill="#D8D2C2"/>
  <rect x="0" y="60" width="44" height="20" rx="4" fill="#E5484D"/>
  <text x="22" y="74.5" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">PDF</text>
  <rect x="12" y="92" width="52" height="5" rx="2.5" fill="#B9BFCB"/>
  <rect x="12" y="104" width="44" height="5" rx="2.5" fill="#B9BFCB"/>
  <rect x="12" y="116" width="52" height="16" rx="3" fill="#CDD5E2"/>
  <path d="M86 92 H112" stroke="$A" stroke-width="2.4" stroke-linecap="round"/>
  <path d="M106 85 l8 7 l-8 7" stroke="$A" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="140" y="18" width="76" height="48" rx="8" fill="{PANEL}" stroke="{EDGE}"/>
  <rect x="132" y="30" width="76" height="48" rx="8" fill="{PANEL}" stroke="{EDGE}"/>
  <rect x="124" y="42" width="78" height="52" rx="8" fill="#1A2238" stroke="$A" stroke-width="1.6"/>
  <rect x="134" y="54" width="40" height="5" rx="2.5" fill="$A"/>
  <rect x="134" y="65" width="58" height="4" rx="2" fill="{MUTED}"/>
  <rect x="134" y="75" width="48" height="4" rx="2" fill="{MUTED}"/>
  <g>
    <rect x="124" y="112" width="14" height="14" rx="3" fill="$A" opacity=".95"/>
    <rect x="140" y="112" width="14" height="14" rx="3" fill="$A" opacity=".35"/>
    <rect x="156" y="112" width="14" height="14" rx="3" fill="$A" opacity=".7"/>
    <rect x="172" y="112" width="14" height="14" rx="3" fill="$A" opacity=".2"/>
    <rect x="188" y="112" width="14" height="14" rx="3" fill="$A" opacity=".55"/>
    <rect x="124" y="128" width="14" height="14" rx="3" fill="$B" opacity=".5"/>
    <rect x="140" y="128" width="14" height="14" rx="3" fill="$B" opacity=".9"/>
    <rect x="156" y="128" width="14" height="14" rx="3" fill="$B" opacity=".25"/>
    <rect x="172" y="128" width="14" height="14" rx="3" fill="$B" opacity=".7"/>
    <rect x="188" y="128" width="14" height="14" rx="3" fill="$B" opacity=".4"/>
  </g>
  <text x="163" y="162" text-anchor="middle" font-size="10" fill="{MUTED}">chunks + JSON</text>
</svg>
"""

ART_WORKFLOW = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <path d="M58 100 H74 M146 100 C160 100 160 46 172 46 M146 100 H172 M146 100 C160 100 160 154 172 154" stroke="{MUTED}" stroke-width="1.8" fill="none"/>
  <rect x="4" y="78" width="54" height="44" rx="10" fill="$A"/>
  <text x="31" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0E1030">API</text>
  <rect x="74" y="84" width="72" height="32" rx="16" fill="{PANEL}" stroke="{EDGE}"/>
  <rect x="84" y="92" width="14" height="16" rx="3" fill="$B"/>
  <rect x="102" y="92" width="14" height="16" rx="3" fill="$B" opacity=".7"/>
  <rect x="120" y="92" width="14" height="16" rx="3" fill="$B" opacity=".4"/>
  <text x="110" y="136" text-anchor="middle" font-size="9.5" fill="{MUTED}">queue</text>
  <g fill="{PANEL}" stroke="$A" stroke-width="1.8">
    <circle cx="192" cy="46" r="20"/><circle cx="192" cy="100" r="20"/><circle cx="192" cy="154" r="20"/>
  </g>
  <g stroke="$A" stroke-width="2.4" stroke-linecap="round">
    <path d="M184 46 h16 M192 38 v16"/>
    <path d="M184 100 h16 M192 92 v16"/>
    <path d="M184 154 h16 M192 146 v16"/>
  </g>
  <text x="192" y="192" text-anchor="middle" font-size="9.5" fill="{MUTED}">workers</text>
</svg>
"""

ART_WHISPER = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="4" y="26" width="92" height="62" rx="9" fill="{PANEL}" stroke="{EDGE}"/>
  <circle cx="50" cy="57" r="17" fill="$A"/>
  <path d="M45 48 L59 57 L45 66 Z" fill="#2A0A1C"/>
  <g fill="$A">
    <rect x="8" y="122" width="5" height="12" rx="2.5"/><rect x="17" y="114" width="5" height="28" rx="2.5"/>
    <rect x="26" y="106" width="5" height="44" rx="2.5"/><rect x="35" y="116" width="5" height="24" rx="2.5"/>
    <rect x="44" y="102" width="5" height="52" rx="2.5"/><rect x="53" y="112" width="5" height="32" rx="2.5"/>
    <rect x="62" y="120" width="5" height="16" rx="2.5"/><rect x="71" y="110" width="5" height="36" rx="2.5"/>
    <rect x="80" y="118" width="5" height="20" rx="2.5"/><rect x="89" y="124" width="5" height="8" rx="2.5"/>
  </g>
  <path d="M104 100 H122" stroke="{MUTED}" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M117 94 l7 6 l-7 6" stroke="{MUTED}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="132" y="18" width="84" height="164" rx="10" fill="{PAPER}"/>
  <rect x="142" y="30" width="54" height="7" rx="3.5" fill="#1E2A44"/>
  <rect x="142" y="46" width="64" height="4" rx="2" fill="#B9BFCB"/>
  <rect x="142" y="56" width="58" height="4" rx="2" fill="#B9BFCB"/>
  <rect x="142" y="66" width="62" height="4" rx="2" fill="#B9BFCB"/>
  <rect x="142" y="76" width="40" height="4" rx="2" fill="#B9BFCB"/>
  <rect x="142" y="92" width="64" height="4" rx="2" fill="#B9BFCB"/>
  <rect x="142" y="102" width="52" height="4" rx="2" fill="#B9BFCB"/>
  <rect x="142" y="122" width="30" height="14" rx="7" fill="$A"/>
  <rect x="176" y="122" width="30" height="14" rx="7" fill="$B"/>
  <rect x="142" y="140" width="38" height="14" rx="7" fill="$B" opacity=".7"/>
  <rect x="142" y="162" width="64" height="10" rx="3" fill="#D7DCE5"/>
</svg>
"""

ART_CALLSIGN = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <g stroke="$A" stroke-width="2" fill="none" stroke-linecap="round">
    <path d="M56 40 L30 190 M56 40 L82 190"/>
    <path d="M51 70 L64 86 L45 104 L70 122 L39 140 L76 158 L34 176"/>
    <path d="M44 70 H68 M40 104 H72 M35 140 H77 M31 176 H81"/>
  </g>
  <circle cx="56" cy="36" r="5" fill="$A"/>
  <g stroke="$A" fill="none" stroke-width="2.2" stroke-linecap="round">
    <path d="M40 22 a20 20 0 0 0 0 28" opacity=".8"/><path d="M72 22 a20 20 0 0 1 0 28" opacity=".8"/>
    <path d="M30 12 a34 34 0 0 0 0 48" opacity=".45"/><path d="M82 12 a34 34 0 0 1 0 48" opacity=".45"/>
  </g>
  <rect x="112" y="22" width="104" height="34" rx="17" fill="{PANEL}" stroke="$A" stroke-width="1.4"/>
  <circle cx="132" cy="38" r="7" fill="none" stroke="$A" stroke-width="2.2"/>
  <path d="M137 43 l5 5" stroke="$A" stroke-width="2.4" stroke-linecap="round"/>
  <text x="182" y="43" text-anchor="middle" font-size="13" font-weight="700" fill="{TEXT}">W1AW</text>
  <g>
    <path d="M126 92 v70 a38 12 0 0 0 76 0 v-70" fill="#152338" stroke="$B" stroke-width="1.6"/>
    <path d="M126 116 a38 12 0 0 0 76 0 M126 140 a38 12 0 0 0 76 0" stroke="$B" stroke-width="1.2" fill="none" opacity=".6"/>
    <ellipse cx="164" cy="92" rx="38" ry="12" fill="#1C2F4A" stroke="$B" stroke-width="1.6"/>
    <text x="164" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="$B">SQLite</text>
  </g>
</svg>
"""

ART_JS8API = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="wf" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="$A" stop-opacity=".95"/><stop offset="1" stop-color="$A" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="4" y="14" width="132" height="176" rx="10" fill="#0B1424" stroke="{EDGE}"/>
  <path d="M14 30 H126" stroke="{EDGE}"/>
  <g stroke="{MUTED}" stroke-width="1"><path d="M24 26 v6 M46 26 v6 M68 26 v6 M90 26 v6 M112 26 v6"/></g>
  <rect x="26" y="36" width="8" height="140" fill="url(#wf)"/>
  <rect x="50" y="36" width="8" height="84" fill="url(#wf)"/>
  <rect x="74" y="36" width="8" height="150" fill="url(#wf)" opacity=".7"/>
  <rect x="96" y="36" width="8" height="60" fill="url(#wf)"/>
  <rect x="112" y="36" width="8" height="118" fill="url(#wf)" opacity=".5"/>
  <path d="M178 22 c-18 0 -30 13 -30 29 c0 22 30 52 30 52 s30 -30 30 -52 c0 -16 -12 -29 -30 -29z" fill="$B"/>
  <circle cx="178" cy="51" r="11" fill="#0B1424"/>
  <rect x="146" y="120" width="64" height="30" rx="9" fill="{PANEL}" stroke="$B" stroke-width="1.4"/>
  <text x="178" y="140" text-anchor="middle" font-size="13" font-weight="700" fill="{TEXT}">FN20</text>
  <text x="178" y="172" text-anchor="middle" font-size="9.5" fill="{MUTED}">grid square</text>
</svg>
"""

ART_JS8VIEW = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="10" width="216" height="180" rx="10" fill="#0C1322" stroke="{EDGE}"/>
  <rect x="2" y="10" width="216" height="20" rx="10" fill="#18223A"/>
  <rect x="2" y="22" width="216" height="8" fill="#18223A"/>
  <text x="110" y="24" text-anchor="middle" font-size="9" fill="{MUTED}">JS8Call.ini</text>
  <line x1="70" y1="30" x2="70" y2="170" stroke="{EDGE}"/>
  <g font-size="9" fill="{TEXT}">
    <text x="10" y="46">Station</text><text x="10" y="82">Audio</text><text x="10" y="100">Radio</text>
    <text x="10" y="118">Reporting</text><text x="10" y="136">Colors</text>
  </g>
  <rect x="5" y="54" width="62" height="16" rx="3" fill="$A"/>
  <text x="10" y="65" font-size="9" font-weight="700" fill="#241A02">Frequencies</text>
  <g font-size="9">
    <text x="80" y="48" fill="$A">dial</text><text x="132" y="48" fill="{TEXT}">7.078 MHz</text>
    <text x="80" y="64" fill="$A">offset</text><text x="132" y="64" fill="{TEXT}">1500 Hz</text>
  </g>
  <rect x="80" y="74" width="128" height="4" rx="2" fill="{MUTED}" opacity=".5"/>
  <rect x="80" y="84" width="106" height="4" rx="2" fill="{MUTED}" opacity=".5"/>
  <rect x="96" y="104" width="114" height="54" rx="6" fill="#18223A" stroke="$A" stroke-width="1.3"/>
  <text x="104" y="119" font-size="8.5" font-weight="700" fill="$A">valid values</text>
  <rect x="104" y="127" width="88" height="4" rx="2" fill="{MUTED}" opacity=".7"/>
  <rect x="104" y="137" width="70" height="4" rx="2" fill="{MUTED}" opacity=".7"/>
  <rect x="104" y="147" width="80" height="4" rx="2" fill="{MUTED}" opacity=".7"/>
  <path d="M2 170 H218 V180 a10 10 0 0 1 -10 10 H12 a10 10 0 0 1 -10 -10 Z" fill="$A"/>
  <text x="10" y="183" font-size="8.5" font-weight="700" fill="#241A02">j/k move  ?  help  q  quit</text>
</svg>
"""


ART_VOICE = f"""
<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
  <!-- speaker -->
  <circle cx="44" cy="62" r="22" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/>
  <path d="M8 150 C8 116 26 100 44 100 C62 100 80 116 80 150 Z" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/>
  <ellipse cx="60" cy="68" rx="4.5" ry="3" fill="$A"/>
  <!-- sound waves -->
  <path d="M74 56 a14 14 0 0 1 0 24" stroke="$A" stroke-width="2.6" fill="none" stroke-linecap="round"/>
  <path d="M84 48 a26 26 0 0 1 0 40" stroke="$A" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".7"/>
  <path d="M94 40 a38 38 0 0 1 0 56" stroke="$A" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".4"/>
  <!-- fn key -->
  <rect x="14" y="160" width="52" height="30" rx="7" fill="#1A2238" stroke="$A" stroke-width="1.6"/>
  <rect x="14" y="160" width="52" height="26" rx="7" fill="{PANEL}" stroke="$A" stroke-width="1.6"/>
  <text x="40" y="178" text-anchor="middle" font-size="11" font-weight="700" fill="$A">fn</text>
  <text x="72" y="178" font-size="8" fill="{MUTED}">hold</text>
  <!-- terminal -->
  <rect x="104" y="18" width="112" height="124" rx="10" fill="{PANEL}" stroke="{EDGE}"/>
  <circle cx="116" cy="30" r="3" fill="#E5484D"/><circle cx="126" cy="30" r="3" fill="#F5B041"/><circle cx="136" cy="30" r="3" fill="#34D399"/>
  <text x="146" y="33" font-size="8" fill="{MUTED}">claude</text>
  <line x1="104" y1="40" x2="216" y2="40" stroke="{EDGE}"/>
  <!-- waveform being heard -->
  <g fill="$A">
    <rect x="114" y="56" width="3" height="8" rx="1.5"/><rect x="120" y="50" width="3" height="20" rx="1.5"/>
    <rect x="126" y="44" width="3" height="32" rx="1.5"/><rect x="132" y="52" width="3" height="16" rx="1.5"/>
    <rect x="138" y="47" width="3" height="26" rx="1.5"/><rect x="144" y="54" width="3" height="12" rx="1.5"/>
    <rect x="150" y="49" width="3" height="22" rx="1.5"/><rect x="156" y="57" width="3" height="6" rx="1.5"/>
  </g>
  <text x="168" y="64" font-size="8" fill="{MUTED}">0.1 s</text>
  <path d="M160 82 l0 0" stroke="none"/>
  <!-- cleaned text -->
  <text x="114" y="94" font-size="9" fill="{TEXT}"><tspan fill="$B" font-weight="700">&gt;</tspan> Refactor the</text>
  <text x="114" y="107" font-size="9" fill="{TEXT}">login handler:</text>
  <text x="114" y="121" font-size="9" fill="{TEXT}"><tspan fill="$B">1.</tspan> add types</text>
  <text x="114" y="134" font-size="9" fill="{TEXT}"><tspan fill="$B">2.</tspan> unit tests<tspan fill="$B">▌</tspan></text>
  <!-- local badge -->
  <rect x="110" y="156" width="104" height="30" rx="9" fill="color-mix(in srgb, $B 14%, transparent)" stroke="$B" stroke-width="1.2"/>
  <path d="M121 177 v-8 a5 5 0 0 1 10 0 v8 z" fill="$B"/>
  <rect x="119" y="175" width="14" height="8" rx="2" fill="$B"/>
  <text x="140" y="175" font-size="8.5" font-weight="700" fill="$B">100% on-device</text>
</svg>
"""

# ---------------------------------------------------------------- the cards

CARDS = [
    dict(slug="agentic-paper-reviewer", kind="standard", a="#F5B041", b="#34D399",
         kicker="Claude Code plugin", title="Agentic Paper Reviewer",
         tag="A grounded referee report on your draft, before the real reviewers.",
         chips=[("ρ 0.66–0.74", "vs ICLR reviewers"), ("", "arXiv novelty check")], art=ART_REVIEWER),
    dict(slug="claude-diagram-generator", kind="standard", a="#38BDF8", b="#A78BFA",
         kicker="Claude Code plugin", title="Diagram Generator",
         tag="Describe it in a sentence. Get a rendered, editable diagram.",
         chips=[("20+", "diagram types"), ("", "self-fixing renders")], art=ART_DIAGRAMS),
    dict(slug="stevens-jarvis", kind="standard", a="#34D399", b="#38BDF8",
         kicker="Claude Code skill · SLURM", title="Jarvis",
         tag="Gets your GPU job running on Stevens' cluster within your wait budget.",
         chips=[("", "H100 · H200 · L40S"), ("", "shops alternatives")], art=ART_JARVIS),
    dict(slug="day-one-spec", kind="standard", a="#60A5FA", b="#2DD4BF",
         kicker="Claude Code skill", title="Day-one spec",
         tag="The spec you could have written on day one, as a wiki a coding agent reads on demand.",
         chips=[("8", "prompts, in order"), ("", "every sentence traced")], art=ART_DAYONE),
    dict(slug="wsl-browser-bridge", kind="standard", a="#F87171", b="#60A5FA",
         kicker="Claude Code plugin", title="WSL Browser Bridge",
         tag="Claude Code inside WSL, driving the Chrome on your Windows desktop.",
         chips=[("", "VS Code · Cursor"), ("", "DevTools Protocol")], art=ART_WSL),
    dict(slug="herdr-mission-control", kind="standard", a="#2DD4BF", b="#F5B041",
         kicker="Claude Code skill · Herdr", title="Mission Control",
         tag="A live board for the agents you run in parallel. One clean tab.",
         chips=[("", "click to jump"), ("", "token total")], art=ART_MISSION),
    dict(slug="dixi-transcriber", kind="standard", a="#FB923C", b="#2DD4BF",
         kicker="Desktop app + Claude Code skill", title="Dixi",
         tag="Hold fn, speak, release. Dictation into Claude Code with local models, no subscription.",
         chips=[("0.5 s", "speech to text"), ("", "learns your words")], art=ART_VOICE),
    dict(slug="presentation-brain", kind="standard", a="#A78BFA", b="#F5B041",
         kicker="Knowledge brain for agents", title="Presentation Brain",
         tag="A talk coach: story first, then the slides, then the clock.",
         chips=[("185", "dated sources"), ("", "every finding cited")], art=ART_PRESENTATION),
    dict(slug="special-ed-teaching-brain", kind="standard", a="#2DD4BF", b="#F5B041",
         kicker="Knowledge brain for agents", title="Special Ed Teaching Brain",
         tag="Research, not folklore, for teaching autistic and ADHD students.",
         chips=[("459", "verified sources"), ("78", "teacher notes")], art=ART_SPECIAL_ED),
    dict(slug="algorithmic-complexity-brain", kind="standard", a="#FB7185", b="#FACC15",
         kicker="Knowledge brain for agents", title="Algorithmic Complexity Brain",
         tag="A PhD theory course as a story: pictures, labs, hints, never answers.",
         chips=[("22", "lectures"), ("16", "labs")], art=ART_COMPLEXITY),
    dict(slug="caruca-v2", kind="standard", a="#60A5FA", b="#F5B041",
         kicker="PhD research · Stevens", title="Caruca v2",
         tag="How much of a spec-mining pipeline for shell commands can an LLM run?",
         chips=[("", "LLM vs hand-written code"), ("6", "dimensions")], art=ART_CARUCA),
    dict(slug="caruca-naive-llm", kind="standard", a="#34D399", b="#60A5FA",
         kicker="PhD research · control arm", title="Naive LLM vs Caruca",
         tag="One prompt, one Claude Code session: how close does it get to Caruca?",
         chips=[("79", "shell commands"), ("", "PaSh benchmark suite")], art=ART_NAIVE),
    dict(slug="certified-rescore", kind="standard", a="#38BDF8", b="#FB923C",
         kicker="HPC research · IEEE BigData '26", title="Certified Rescore Windows",
         tag="Exact embedding search on one H100, from 8-bit codes with an error bound.",
         chips=[("1.12 ms", "exact, 1M rows"), ("4×", "less GPU memory")], art=ART_RESCORE),
    dict(slug="automata", kind="standard", a="#FACC15", b="#38BDF8",
         kicker="Interactive course · live", title="Automata",
         tag="Sipser's theory of computation, as machines you draw and run.",
         chips=[("", "Next.js"), ("", "hand-rolled engines")], art=ART_AUTOMATA),
    dict(slug="advanced-rag-ingest", kind="compact", a="#FB923C", b="#A78BFA",
         kicker="RAG pipeline", title="Advanced RAG Ingest",
         chips=[("", "Unstructured.io")], art=ART_RAG),
    dict(slug="llm-workflow-server", kind="compact", a="#818CF8", b="#F472B6",
         kicker="Microservice", title="LLM Workflow Server",
         chips=[("", "FastAPI · Celery")], art=ART_WORKFLOW),
    dict(slug="whisper-media-catalog", kind="compact", a="#F472B6", b="#818CF8",
         kicker="Media + AI", title="Whisper Media Catalog",
         chips=[("", "Whisper · GPT-4o")], art=ART_WHISPER),
    dict(slug="offline-callsign-lookup", kind="compact", a="#22D3EE", b="#F5B041",
         kicker="Ham radio", title="Offline Callsign Lookup",
         chips=[("", "CLI + web")], art=ART_CALLSIGN),
    dict(slug="js8call-api", kind="compact", a="#A3E635", b="#F472B6",
         kicker="Ham radio", title="JS8Call API Client",
         chips=[("", "Python · GPS")], art=ART_JS8API),
    dict(slug="js8call-settings-viewer", kind="compact", a="#FBBF24", b="#22D3EE",
         kicker="Ham radio", title="JS8Call Settings Viewer",
         chips=[("", "Terminal UI")], art=ART_JS8VIEW),
]


def chip_html(chips):
    out = []
    for bold, text in chips:
        b = f"<b>{bold}</b> " if bold else ""
        out.append(f'<span class="chip">{b}{text}</span>')
    return "".join(out)


def card_page(c):
    compact = c["kind"] == "compact"
    css = BASE_CSS + (COMPACT_CSS if compact else STANDARD_CSS)
    title_max = 2 * (44 if compact else 36) * 1.04 + 2
    tag = "" if compact else f'<div class="tag" data-fit="44">{c["tag"]}</div>'
    art = c["art"].replace("$A", c["a"]).replace("$B", c["b"])
    return f"""<!doctype html><html><head><meta charset="utf-8">{FONTS}
<style>:root {{ --a: {c['a']}; --b: {c['b']}; }}{css}</style></head>
<body><div class="card"><div class="grid"></div><div class="topline"></div>
<div class="txt"><div class="kicker">{c['kicker']}</div>
<div class="title" data-fit="{title_max:.0f}">{c['title']}</div>{tag}</div>
<div class="chips">{chip_html(c['chips'])}</div>
<div class="art">{art}</div></div>{FIT_JS}</body></html>"""


HERO_CSS = """
html, body { margin: 0; background: transparent; }
* { box-sizing: border-box; }
.hero {
  position: relative; width: 1000px; height: 340px; overflow: hidden; border-radius: 20px;
  background:
    radial-gradient(360px 260px at 70% 18%, rgba(245,176,65,.20), transparent 70%),
    radial-gradient(420px 260px at 92% 86%, rgba(167,139,250,.22), transparent 70%),
    radial-gradient(300px 220px at 60% 96%, rgba(56,189,248,.14), transparent 70%),
    linear-gradient(160deg, #121A33 0%, #0A0E1C 70%);
  box-shadow: inset 0 0 0 1px rgba(255,255,255,.09);
}
.grid {
  position: absolute; inset: 0;
  background-image:
    linear-gradient(rgba(255,255,255,.045) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,.045) 1px, transparent 1px);
  background-size: 28px 28px;
  -webkit-mask-image: linear-gradient(90deg, transparent 20%, #000 70%);
}
.topline {
  position: absolute; left: 0; right: 0; top: 0; height: 3px;
  background: linear-gradient(90deg, #F5B041, #38BDF8 30%, #34D399 55%, #A78BFA 80%, #F87171);
}
.left { position: absolute; left: 56px; top: 54px; width: 500px; }
.kicker { font: 600 13px/1 'JetBrains Mono', monospace; letter-spacing: .22em; color: #F5B041; }
.name {
  font: 700 92px/1 'Space Grotesk', sans-serif; letter-spacing: -.04em; color: #F8FAFC;
  margin-top: 18px;
}
.line { font: 500 20px/1.45 'Inter', sans-serif; color: #B3BDD3; margin-top: 18px; width: 470px; }
.cats { position: absolute; left: 56px; bottom: 40px; display: flex; gap: 16px; }
.cat { font: 500 12px/1 'JetBrains Mono', monospace; color: #CBD5E1; display: flex; align-items: center; gap: 8px; }
.cat i { width: 9px; height: 9px; border-radius: 50%; display: inline-block; }
.term {
  position: absolute; left: 590px; top: 46px; width: 374px; border-radius: 12px;
  background: rgba(11,16,32,.92); border: 1px solid rgba(255,255,255,.14);
  box-shadow: 0 18px 40px rgba(0,0,0,.45);
  font: 500 13px/1.75 'JetBrains Mono', monospace; color: #E2E8F0;
}
.bar { height: 28px; border-bottom: 1px solid rgba(255,255,255,.1); display: flex; align-items: center; gap: 7px; padding: 0 12px; }
.bar i { width: 10px; height: 10px; border-radius: 50%; display: inline-block; }
.bar span { margin-left: 8px; font-size: 11px; color: #8B96AE; }
.body { padding: 10px 16px 12px; white-space: nowrap; }
.p { color: #F5B041; } .ok { color: #34D399; } .dim { color: #8B96AE; }
.cur { display: inline-block; width: 8px; height: 15px; background: #E2E8F0; vertical-align: -2px; }
.sticker {
  position: absolute; font: 700 15px/1 'JetBrains Mono', monospace; padding: 10px 14px;
  border-radius: 10px; border: 2.5px solid #F8FAFC; box-shadow: 0 10px 24px rgba(0,0,0,.4);
}
"""


def hero_page():
    stickers = [
        ("agentic-paper-reviewer", "#F5B041", "#1A1206", 596, 208, -3),
        ("jarvis", "#34D399", "#05261A", 868, 204, 4),
        ("presentation-brain", "#A78BFA", "#170F33", 764, 266, 2),
        ("caruca_v2", "#60A5FA", "#08142A", 616, 270, -4),
    ]
    st = "".join(
        f'<div class="sticker" style="left:{x}px;top:{y}px;background:{bg};color:{fg};'
        f'transform:rotate({r}deg)">{t}</div>'
        for t, bg, fg, x, y, r in stickers
    )
    cats = [("#F5B041", "Claude Code plugins"), ("#A78BFA", "Knowledge brains"),
            ("#60A5FA", "LLM research"), ("#A3E635", "Ham radio")]
    cat = "".join(f'<span class="cat"><i style="background:{c}"></i>{t}</span>' for c, t in cats)
    return f"""<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{HERO_CSS}</style></head>
<body><div class="hero"><div class="grid"></div><div class="topline"></div>
<div class="left">
  <div class="kicker">AI · HACKER · MAKER · PHD CANDIDATE</div>
  <div class="name">Tiran Dagan</div>
  <div class="line">I build AI agents that do careful work, and the tools that let you check it.</div>
</div>
<div class="cats">{cat}</div>
<div class="term">
  <div class="bar"><i style="background:#E5484D"></i><i style="background:#F5B041"></i><i style="background:#34D399"></i><span>claude</span></div>
  <div class="body">
    <div><span class="p">&gt;</span> /diagrams:diagram OAuth2 login flow</div>
    <div class="ok">✓ diagrams/oauth2-login-flow.svg</div>
    <div><span class="p">&gt;</span> review paper.pdf before I submit</div>
    <div class="dim">● reading the closest related work<span class="cur" style="margin-left:6px"></span></div>
  </div>
</div>
{st}
</div></body></html>"""


# LinkedIn banner, 1584 x 396. LinkedIn lays the profile photo over the bottom-left
# corner, so the left ~30% stays decorative and the message sits to its right.
LINKEDIN_CSS = HERO_CSS.replace("border-radius: 20px;", "border-radius: 0;") + """
.hero { width: 1584px; height: 396px; box-shadow: none; }
.grid { -webkit-mask-image: linear-gradient(90deg, #000 0%, transparent 28%, transparent 34%, #000 80%); }
.msg { position: absolute; left: 470px; top: 64px; width: 700px; }
.kicker { font-size: 14px; }
.big { font: 700 46px/1.12 'Space Grotesk', sans-serif; letter-spacing: -.03em; color: #F8FAFC; margin-top: 18px; }
.creds { position: absolute; left: 470px; bottom: 54px; display: flex; gap: 10px; }
.cred {
  font: 500 14px/1 'JetBrains Mono', monospace; color: #E2E8F0; white-space: nowrap;
  padding: 9px 13px; border-radius: 999px; border: 1px solid rgba(255,255,255,.18);
  background: rgba(255,255,255,.06);
}
.cred b { color: #F5B041; font-weight: 700; }
.sticker { font-size: 17px; }
"""


def linkedin_banner_page():
    stickers = [
        ("agentic-paper-reviewer", "#F5B041", "#1A1206", 1224, 88, -3),
        ("jarvis", "#34D399", "#05261A", 1214, 170, 4),
        ("presentation-brain", "#A78BFA", "#170F33", 1330, 166, 2),
        ("caruca_v2", "#60A5FA", "#08142A", 1244, 248, -4),
        ("diagrams", "#38BDF8", "#06202E", 1404, 246, 3),
    ]
    st = "".join(
        f'<div class="sticker" style="left:{x}px;top:{y}px;background:{bg};color:{fg};'
        f'transform:rotate({r}deg)">{t}</div>'
        for t, bg, fg, x, y, r in stickers
    )
    creds = [("ex-", "Cognizant Chief Digital Officer"), ("ex-", "IBM Partner"),
             ("ex-", "Ernst &amp; Young"), ("", "github.com/tirandagan")]
    cr = "".join(f'<span class="cred"><b>{b}</b>{t}</span>' for b, t in creds)
    return f"""<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{LINKEDIN_CSS}</style></head>
<body><div class="hero"><div class="grid"></div><div class="topline"></div>
<div class="msg">
  <div class="kicker">AI ADVISOR FOR ENTERPRISE TEAMS · PHD CANDIDATE IN AI</div>
  <div class="big">I build AI agents that do careful work, and the tools that let you check it.</div>
</div>
<div class="creds">{cr}</div>
{st}
</div></body></html>"""


def render(html, width, height, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        page = pathlib.Path(tmp) / "page.html"
        png = pathlib.Path(tmp) / "shot.png"
        page.write_text(html, encoding="utf-8")
        subprocess.run(
            [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
             "--force-device-scale-factor=2", f"--window-size={width},{height}",
             "--default-background-color=00000000", "--virtual-time-budget=6000",
             f"--screenshot={png}", page.as_uri()],
            check=True, capture_output=True,
        )
        if out.suffix == ".png":
            shutil.copyfile(png, out)
        else:
            subprocess.run(["cwebp", "-quiet", "-q", "90", "-alpha_q", "100", str(png), "-o", str(out)],
                           check=True)
    print(f"  {out.relative_to(ROOT)}  {out.stat().st_size // 1024} KB")


def main(filters):
    def wanted(slug):
        return not filters or any(f in slug for f in filters)

    if wanted("hero"):
        render(hero_page(), 1000, 340, ASSETS / "hero.webp")
    if wanted("linkedin-banner"):
        render(linkedin_banner_page(), 1584, 396, ROOT / "linkedin" / "linkedin-banner.png")
    for c in CARDS:
        if wanted(c["slug"]):
            h = 300 if c["kind"] == "compact" else 240
            render(card_page(c), 600, h, ASSETS / "covers" / f"{c['slug']}.webp")


if __name__ == "__main__":
    main(sys.argv[1:])
