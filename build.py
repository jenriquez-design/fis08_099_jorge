# -*- coding: utf-8 -*-
"""
Compilador de la presentación interactiva: Análisis Dimensional.
Genera index.html autocontenido con las 17 diapositivas, estilos, simulaciones y KaTeX.
"""

import os
import sys

BASE_DIR = r"C:\Users\Dell\.gemini\antigravity\scratch\analisis_dimensional"
sys.path.insert(0, BASE_DIR)

from styles import CSS_STYLES
from slides_part1 import SLIDES_1_TO_8
from slides_part2 import SLIDES_9_TO_15
from slides_part3 import SLIDES_16_TO_17
from scripts import JS_SCRIPTS

all_slides = SLIDES_1_TO_8 + SLIDES_9_TO_15 + SLIDES_16_TO_17
total = len(all_slides)

slides_html_parts = []
drawer_items_parts = []

for s in all_slides:
    sid = s["id"]
    num_str = f"{sid:02d}"
    active_cls = " active" if sid == 1 else ""

    drawer_items_parts.append(f"""
      <button class="drawer-item{active_cls}" id="drawer-item-{sid}" onclick="goToSlide({sid}); closeDrawer();">
        <span class="drawer-num">{num_str}</span>
        <span style="font-size:0.86rem; font-weight:600; color:#f1f5f9;">{s['title']}</span>
      </button>
    """)

    if sid == 1:
        header_html = ""
    else:
        subtitle_html = f'<div class="slide-subtitle">{s["subtitle"]}</div>' if s.get("subtitle") else ""
        header_html = f"""
        <div class="slide-header">
          <div class="slide-title-group">
            <span class="slide-kicker">{s.get("kicker", "Análisis Dimensional")}</span>
            <h2 class="slide-title">{s["title"]}</h2>
            {subtitle_html}
          </div>
          <span class="slide-num-pill">Diap. {num_str} / {total}</span>
        </div>
        """

    slides_html_parts.append(f"""
    <section class="slide-container{active_cls}" id="slide-{sid}" data-slide="{sid}">
      {header_html}
      {s["html"]}
    </section>
    """)

html_document = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Análisis Dimensional | Física Preuniversitaria Interactiva</title>

  <!-- KaTeX para renderizado matemático LaTeX de alta precisión -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
    onload="if(window.renderMath) renderMath(document.body);"></script>

  <style>
{CSS_STYLES}
  </style>
</head>
<body>
  <header class="deck-header">
    <div class="brand-area">
      <span>⚛️ ANÁLISIS DIMENSIONAL</span>
      <span class="brand-badge">Física · SI</span>
    </div>

    <div class="dim-legend-bar" title="Código cromático dimensional del SI">
      <span class="legend-chip"><span class="legend-dot" style="color:var(--dim-L); background:var(--dim-L);"></span>\\(L\\) Longitud</span>
      <span class="legend-chip"><span class="legend-dot" style="color:var(--dim-M); background:var(--dim-M);"></span>\\(M\\) Masa</span>
      <span class="legend-chip"><span class="legend-dot" style="color:var(--dim-T); background:var(--dim-T);"></span>\\(T\\) Tiempo</span>
      <span class="legend-chip"><span class="legend-dot" style="color:var(--dim-I); background:var(--dim-I);"></span>\\(I\\)</span>
      <span class="legend-chip"><span class="legend-dot" style="color:var(--dim-Theta); background:var(--dim-Theta);"></span>\\(\\Theta\\)</span>
      <span class="legend-chip"><span class="legend-dot" style="color:var(--dim-N); background:var(--dim-N);"></span>\\(N\\)</span>
      <span class="legend-chip"><span class="legend-dot" style="color:var(--dim-J); background:var(--dim-J);"></span>\\(J\\)</span>
    </div>

    <div class="header-controls">
      <a href="ejercicios.html" class="btn-ui" style="text-decoration:none;">📝 Ejercicios</a>
      <button class="btn-ui" onclick="openDrawer()">☰ Índice</button>
      <button class="btn-ui" id="fs-btn" onclick="toggleFullScreen()">⛶ Proyector</button>
    </div>
  </header>

  <div class="progress-track">
    <div class="progress-fill" id="progressBar"></div>
  </div>

  <main class="deck-stage">
    {"".join(slides_html_parts)}
  </main>

  <footer class="deck-footer">
    <div class="nav-group">
      <button class="btn-ui" id="btnPrev" onclick="prevSlide()">← Anterior</button>
      <span class="slide-counter-mono" id="slideCounter">01 / {total}</span>
      <button class="btn-ui primary" id="btnNext" onclick="nextSlide()">Siguiente →</button>
    </div>
    <div class="kbd-hint">
      Atajos: ← / → navegar · <strong>O</strong> índice · <strong>F</strong> pantalla completa
    </div>
  </footer>

  <!-- Modal / Índice de contenidos -->
  <div class="drawer-backdrop" id="drawerBackdrop" onclick="closeDrawer()">
    <div class="drawer-modal" onclick="event.stopPropagation()">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <h3 style="font-size:1.15rem; font-weight:800; color:#fff;">Índice de Contenidos ({total} Diapositivas)</h3>
        <button class="btn-ui" onclick="closeDrawer()">✕ Cerrar</button>
      </div>
      <div class="drawer-grid">
        {"".join(drawer_items_parts)}
      </div>
    </div>
  </div>

{JS_SCRIPTS}
</body>
</html>
"""

output_path = os.path.join(BASE_DIR, "index.html")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_document)

print(f"Presentación generada: {output_path}")
print(f"Total de diapositivas: {total}")
print(f"Tamaño HTML: {len(html_document)} bytes")
