#!/usr/bin/env python3
\"\"\"Generate a decorative animated SVG scene (separate from the contribution snake).\"\"\"
from pathlib import Path
import sys

out = Path(sys.argv[1] if len(sys.argv) > 1 else "dist/aot-levi-eren.svg")
out.parent.mkdir(parents=True, exist_ok=True)

svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 300" role="img">
<title>Pixel-inspired Levi Ackerman and Attack Titan scene</title>
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#09090b"/><stop offset=".58" stop-color="#1c1013"/><stop offset="1" stop-color="#450a0a"/>
  </linearGradient>
  <linearGradient id="titan" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#b45353"/><stop offset="1" stop-color="#450a0a"/>
  </linearGradient>
</defs>
<rect width="900" height="300" rx="14" fill="url(#sky)"/>
<g opacity=".3" fill="#fca5a5"><circle cx="80" cy="55" r="2"/><circle cx="210" cy="90" r="1.5"/><circle cx="770" cy="50" r="2"/><circle cx="680" cy="110" r="1.5"/></g>
<path d="M0 235V195H85V182H160V205H245V188H330V300H0Z" fill="#18181b"/>
<path d="M620 300V205H700V188H790V202H900V300Z" fill="#18181b"/>
<!-- Stylized Attack Titan silhouette -->
<g transform="translate(575 22)">
  <path d="M93 32L72 7L63 38L42 18L49 61L31 84L40 122L22 155L38 244H65L76 171L93 145L109 174L119 244H150L164 151L145 119L157 78L135 57L130 20L111 40Z" fill="url(#titan)" stroke="#f87171" stroke-width="3"/>
  <path d="M62 86L83 76L96 91L112 76L137 88L126 111L108 121L88 117L69 108Z" fill="#171717"/>
  <path d="M77 95L91 91L88 101L75 104ZM111 91L126 95L128 104L112 101Z" fill="#fca5a5"/>
  <path d="M88 130H111L103 144H94Z" fill="#fecaca"/>
  <path d="M48 150L24 208M145 150L173 210" stroke="#7f1d1d" stroke-width="13" stroke-linecap="round"/>
  <path d="M68 244L61 270M126 244L139 270" stroke="#991b1b" stroke-width="17" stroke-linecap="round"/>
</g>
<!-- ODM cable and pixel Levi -->
<path id="flightPath" d="M90 235Q210 65 360 105T620 90" fill="none"/>
<path d="M90 235Q210 65 360 105T620 90" fill="none" stroke="#d4d4d8" stroke-width="1.4" stroke-dasharray="5 5" opacity=".8"/>
<g shape-rendering="crispEdges">
  <g id="levi">
    <rect x="0" y="15" width="18" height="22" fill="#365b45"/><rect x="-5" y="20" width="8" height="18" fill="#365b45"/>
    <rect x="5" y="0" width="16" height="8" fill="#1f2937"/><rect x="2" y="5" width="21" height="7" fill="#374151"/>
    <rect x="7" y="9" width="13" height="10" fill="#f1c7a5"/><rect x="17" y="12" width="4" height="2" fill="#111827"/>
    <rect x="7" y="19" width="16" height="15" fill="#d6d3d1"/><rect x="9" y="20" width="4" height="14" fill="#57534e"/>
    <rect x="20" y="22" width="5" height="12" fill="#57534e"/>
    <rect x="8" y="33" width="6" height="12" fill="#27272a"/><rect x="18" y="33" width="6" height="12" fill="#27272a"/>
    <rect x="25" y="20" width="3" height="23" fill="#e5e7eb"/><rect x="-2" y="22" width="3" height="20" fill="#e5e7eb"/>
  </g>
  <animateMotion dur="7s" repeatCount="indefinite" rotate="auto"><mpath href="#flightPath"/></animateMotion>
</g>
<g font-family="monospace" fill="#f4f4f5">
  <text x="28" y="42" font-size="16" font-weight="700" letter-spacing="3">SURVEY CORPS</text>
  <text x="28" y="64" font-size="10" fill="#fca5a5" letter-spacing="2">HUMANITY'S STRONGEST DEBUGGER</text>
  <text x="28" y="278" font-size="10" fill="#a1a1aa">LEVI ACKERMAN // ODM GEAR DEPLOYED</text>
  <text x="872" y="278" font-size="10" text-anchor="end" fill="#fca5a5">進め</text>
</g>
<rect x="1" y="1" width="898" height="298" rx="14" fill="none" stroke="#7f1d1d" stroke-width="2"/>
</svg>'''
out.write_text(svg, encoding="utf-8")
print(f"Wrote {out}")
