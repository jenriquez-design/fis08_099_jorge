# -*- coding: utf-8 -*-
"""
Compilador del Banco Interactivo de Ejercicios de Análisis Dimensional (ejercicios.html).
Diseñado para cubrir una semana completa de clases (4 sesiones, 20 ejercicios)
con soluciones paso a paso, pistas, filtros y modo impresión para guías de estudiantes.
"""

import os
import sys

BASE_DIR = r"C:\Users\Dell\.gemini\antigravity\scratch\analisis_dimensional"
sys.path.insert(0, BASE_DIR)

from styles import CSS_STYLES
from exercises_data import SESSIONS, EXERCISES

EXTRA_CSS = r"""
  body.print-theme {
    background: #ffffff !important;
    background-image: none !important;
    color: #0f172a !important;
  }
  body.print-theme::before { display: none !important; }
  body.print-theme .deck-header {
    background: #f8fafc !important;
    border-bottom: 1px solid #cbd5e1 !important;
  }
  body.print-theme .brand-area { color: #0369a1 !important; }
  body.print-theme .ex-card {
    background: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
    box-shadow: none !important;
    color: #0f172a !important;
  }
  body.print-theme .ex-statement { color: #0f172a !important; }
  body.print-theme .eq-box {
    background: #f8fafc !important;
    color: #0f172a !important;
    border-color: #cbd5e1 !important;
  }
  body.print-theme .btn-ui, body.print-theme .tab-btn {
    background: #f1f5f9 !important;
    color: #0f172a !important;
    border-color: #cbd5e1 !important;
  }
  body.print-theme .tab-btn.active {
    background: #0284c7 !important;
    color: #ffffff !important;
  }

  .workbook-main {
    position: relative;
    z-index: 1;
    max-width: 1120px;
    width: 100%;
    margin: 0 auto;
    padding: 20px 22px 48px;
    display: flex;
    flex-direction: column;
    gap: 16px;
  }

  .toolbar-card {
    background: rgba(11, 20, 42, 0.85);
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-radius: 14px;
    padding: 14px 18px;
    display: flex;
    flex-direction: column;
    gap: 12px;
  }

  .ex-list {
    display: flex;
    flex-direction: column;
    gap: 14px;
  }

  .ex-card {
    background: rgba(15, 26, 52, 0.82);
    border: 1px solid rgba(56, 189, 248, 0.22);
    border-radius: 14px;
    padding: 18px 20px;
    display: flex;
    flex-direction: column;
    gap: 12px;
    transition: border-color 0.2s ease;
  }
  .ex-card:hover { border-color: rgba(56, 189, 248, 0.45); }
  .ex-card.hidden { display: none; }

  .ex-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
  }

  .ex-badges {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }

  .ex-statement {
    font-size: 0.98rem;
    line-height: 1.55;
    color: #f1f5f9;
  }

  .ex-hint {
    display: none;
    background: rgba(245, 158, 11, 0.12);
    border: 1px solid rgba(245, 158, 11, 0.35);
    border-radius: 10px;
    padding: 9px 13px;
    font-size: 0.88rem;
    color: #fef3c7;
  }
  .ex-hint.visible { display: block; }
  body.print-theme .ex-hint { color: #78350f !important; background: #fffbeb !important; }

  .ex-steps {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }

  .ex-step {
    display: none;
    text-align: left;
    font-size: 0.9rem;
    line-height: 1.5;
  }
  .ex-step.visible { display: block; }

  @media print {
    .no-print { display: none !important; }
    body {
      background: #fff !important;
      color: #000 !important;
    }
    body::before { display: none !important; }
    .ex-card {
      break-inside: avoid;
      background: #fff !important;
      border: 1px solid #94a3b8 !important;
      color: #000 !important;
    }
    .ex-statement, .eq-box { color: #000 !important; background: #fff !important; }
  }
"""

session_tabs_html = "\n".join(
    f'<button class="tab-btn{" active" if s["id"] == "all" else ""}" onclick="filterSession(\'{s["id"]}\', this)">{s["label"]}</button>'
    for s in SESSIONS
)

level_colors = {
    "Básico": "dim-N",
    "Intermedio": "dim-L",
    "Avanzado": "dim-I",
    "Rayleigh": "dim-T",
    "Rayleigh + Crítica": "dim-Theta",
    "Reto Integrador": "dim-M"
}

cards_html = []
for ex in EXERCISES:
    n = ex["num"]
    lvl_cls = level_colors.get(ex["level"], "dim-L")
    steps_html = "\n".join(
        f'<div class="eq-box {"ok" if idx == len(ex["steps"]) - 1 else ""} ex-step" id="ex-{n}-step-{idx}"><strong>Paso {idx + 1}:</strong> {st}</div>'
        for idx, st in enumerate(ex["steps"])
    )
    cards_html.append(f"""
    <article class="ex-card" data-session="{ex['session']}" data-total-steps="{len(ex['steps'])}" id="ex-card-{n}">
      <div class="ex-head">
        <div class="ex-badges">
          <span class="dim-badge dim-L">Ejercicio {n:02d}</span>
          <span class="dim-badge {lvl_cls}">{ex['level']}</span>
          <span style="font-size:0.82rem; color:var(--text-muted); font-weight:600;">· {ex['topic']}</span>
        </div>
        <div class="step-controls no-print">
          <button class="btn-ui" onclick="toggleHint({n})">💡 Pista</button>
          <button class="btn-ui primary" onclick="nextExStep({n})">▶ Siguiente paso</button>
          <button class="btn-ui" onclick="showAllExSteps({n})">👁️ Solución</button>
          <button class="btn-ui" onclick="resetEx({n})">↺</button>
        </div>
      </div>

      <div class="ex-statement">{ex['statement']}</div>

      <div class="ex-hint" id="ex-{n}-hint">
        <strong>💡 Pista:</strong> {ex['hint']}
      </div>

      <div class="ex-steps">
        {steps_html}
      </div>
    </article>
    """)

exercises_js = r"""
<script>
  const exProgress = {};

  function renderMath(target) {
    if (!window.renderMathInElement) return;
    renderMathInElement(target || document.body, {
      delimiters: [
        { left: '$$', right: '$$', display: true },
        { left: '$', right: '$', display: false },
        { left: '\\(', right: '\\)', display: false },
        { left: '\\[', right: '\\]', display: true }
      ],
      throwOnError: false
    });
  }

  function filterSession(sessionId, btn) {
    document.querySelectorAll('#session-tabs .tab-btn').forEach(b => b.classList.remove('active'));
    if (btn) btn.classList.add('active');
    let visibleCount = 0;
    document.querySelectorAll('.ex-card').forEach(card => {
      const show = (sessionId === 'all') || (card.getAttribute('data-session') === sessionId);
      card.classList.toggle('hidden', !show);
      if (show) visibleCount++;
    });
    document.getElementById('visible-count').innerText = visibleCount;
  }

  function toggleHint(num) {
    const el = document.getElementById('ex-' + num + '-hint');
    if (el) {
      el.classList.toggle('visible');
      renderMath(el);
    }
  }

  function nextExStep(num) {
    const card = document.getElementById('ex-card-' + num);
    const total = parseInt(card.getAttribute('data-total-steps'), 10);
    const cur = exProgress[num] || 0;
    if (cur < total) {
      const stepEl = document.getElementById('ex-' + num + '-step-' + cur);
      if (stepEl) {
        stepEl.classList.add('visible');
        renderMath(stepEl);
      }
      exProgress[num] = cur + 1;
    }
  }

  function showAllExSteps(num) {
    const card = document.getElementById('ex-card-' + num);
    const total = parseInt(card.getAttribute('data-total-steps'), 10);
    for (let i = 0; i < total; i++) {
      const stepEl = document.getElementById('ex-' + num + '-step-' + i);
      if (stepEl) stepEl.classList.add('visible');
    }
    exProgress[num] = total;
    renderMath(card);
  }

  function resetEx(num) {
    const card = document.getElementById('ex-card-' + num);
    const total = parseInt(card.getAttribute('data-total-steps'), 10);
    for (let i = 0; i < total; i++) {
      const stepEl = document.getElementById('ex-' + num + '-step-' + i);
      if (stepEl) stepEl.classList.remove('visible');
    }
    const hint = document.getElementById('ex-' + num + '-hint');
    if (hint) hint.classList.remove('visible');
    exProgress[num] = 0;
  }

  function globalSolutions(show) {
    document.querySelectorAll('.ex-card').forEach(card => {
      const num = parseInt(card.id.replace('ex-card-', ''), 10);
      if (show) showAllExSteps(num);
      else resetEx(num);
    });
  }

  function togglePrintTheme() {
    document.body.classList.toggle('print-theme');
    const btn = document.getElementById('theme-btn');
    btn.innerText = document.body.classList.contains('print-theme') ? '🌙 Modo Oscuro' : '☀️ Modo Guía / Claro';
  }

  window.addEventListener('DOMContentLoaded', () => {
    setTimeout(() => renderMath(document.body), 200);
  });
</script>
"""

workbook_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Banco de Ejercicios: Análisis Dimensional | Semana de Clases</title>

  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
    onload="if(window.renderMath) renderMath(document.body);"></script>

  <style>
{CSS_STYLES}
{EXTRA_CSS}
  </style>
</head>
<body>
  <header class="deck-header no-print">
    <div class="brand-area">
      <span>📝 BANCO DE EJERCICIOS · ANÁLISIS DIMENSIONAL</span>
      <span class="brand-badge">20 Problemas · 4 Sesiones</span>
    </div>

    <div class="header-controls">
      <a href="index.html" class="btn-ui" style="text-decoration:none;">← Presentación</a>
      <button class="btn-ui" id="theme-btn" onclick="togglePrintTheme()">☀️ Modo Guía / Claro</button>
      <button class="btn-ui primary" onclick="window.print()">🖨️ Imprimir</button>
    </div>
  </header>

  <main class="workbook-main">
    <section class="toolbar-card no-print">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
        <div>
          <h1 style="font-size:1.35rem; font-weight:800; color:#fff;">Guía Semanal de Ejercicios — Nivel Preuniversitario</h1>
          <p style="font-size:0.86rem; color:var(--text-muted);">Mostrando <strong id="visible-count" style="color:var(--dim-L);">20</strong> ejercicios. Usa las pistas y revela soluciones paso a paso en clase o imprime sin respuestas como taller.</p>
        </div>
        <div class="step-controls">
          <button class="btn-ui primary" onclick="globalSolutions(true)">👁️ Mostrar todas las soluciones</button>
          <button class="btn-ui" onclick="globalSolutions(false)">🙈 Ocultar soluciones</button>
        </div>
      </div>

      <div class="tab-bar" id="session-tabs">
        {session_tabs_html}
      </div>
    </section>

    <section class="ex-list">
      {"".join(cards_html)}
    </section>
  </main>

{exercises_js}
</body>
</html>
"""

output_path = os.path.join(BASE_DIR, "ejercicios.html")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(workbook_html)

print(f"Banco de ejercicios generado: {output_path}")
print(f"Total ejercicios: {len(EXERCISES)}")
print(f"Tamaño HTML: {len(workbook_html)} bytes")
