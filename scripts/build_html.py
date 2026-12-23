import json

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = str(ROOT / 'data' / 'optimized_data.json')
OUT_HTML = str(ROOT / 'index.html')

data = json.load(open(DATA_PATH, encoding='utf-8'))
data_js = json.dumps(data, ensure_ascii=False)

HTML = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dauntless Reforged · Tier List y Builds Verificadas (1.14.6 y 1.12.0)</title>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root {{
  --bg: #0f131b;
  --bg2: #161c28;
  --card: #1b2230;
  --card2: #222b3c;
  --ink: #ecf0f7;
  --mut: #94a0b8;
  --line: #2d374c;
  --acc: #f0a24a;
  --acc-dim: rgba(240,162,74,0.14);
  --ok: #3ecf8e;
  --warn: #f59e0b;
  --bad: #ef4444;
  --tier-s: #e8590c;
  --tier-a: #d97706;
  --tier-b: #3b82f6;
  --tier-c: #64748b;
  --blue: #60a5fa;
  --purple: #c084fc;
}}
* {{ box-sizing: border-box; min-width: 0; }}
body {{
  margin: 0;
  background: radial-gradient(circle at top right, #1b2336 0%, var(--bg) 55%);
  color: var(--ink);
  font: 15px/1.55 'Inter', system-ui, sans-serif;
  min-height: 100vh;
}}
.wrap {{
  max-width: 1320px;
  margin: 0 auto;
  padding: clamp(18px, 3vw, 36px) max(3vw, 16px) 64px;
}}
header {{
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-end;
  gap: 16px;
  padding-bottom: 18px;
  border-bottom: 1px solid var(--line);
}}
h1 {{
  font: 700 clamp(24px, 3.6vw, 36px)/1.15 'Cinzel', serif;
  margin: 0 0 6px;
  letter-spacing: 0.02em;
}}
.subtitle {{
  margin: 0;
  color: var(--mut);
  max-width: 72ch;
  font-size: 14px;
}}
.ver-switch {{
  display: inline-flex;
  background: var(--bg2);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 4px;
  gap: 4px;
}}
.ver-switch button {{
  font: 600 14px 'Inter', sans-serif;
  padding: 10px 16px;
  border: 0;
  border-radius: 9px;
  background: transparent;
  color: var(--mut);
  cursor: pointer;
  transition: .15s;
}}
.ver-switch button.active {{
  background: var(--acc);
  color: #161108;
}}
.nav {{
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 18px 0 20px;
}}
.nav button {{
  font: 600 14px 'Inter', sans-serif;
  padding: 10px 16px;
  border-radius: 10px;
  border: 1px solid var(--line);
  background: var(--card);
  color: var(--ink);
  cursor: pointer;
  transition: .15s;
}}
.nav button:hover {{ border-color: var(--acc); }}
.nav button.active {{
  background: var(--ink);
  color: var(--bg);
  border-color: var(--ink);
}}
.bar {{
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  align-items: center;
  justify-content: space-between;
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 12px 16px;
  margin-bottom: 18px;
}}
.pills {{
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}}
.pill {{
  font: 600 13px 'Inter', sans-serif;
  padding: 7px 13px;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: var(--bg2);
  color: var(--mut);
  cursor: pointer;
}}
.pill.active {{
  background: var(--acc);
  border-color: var(--acc);
  color: #161108;
}}
.badge {{
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font-size: 12px;
  font-weight: 600;
  padding: 3px 9px;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: var(--bg2);
  color: var(--ink);
}}
.badge.ok {{ border-color: rgba(62,207,142,0.4); color: var(--ok); background: rgba(62,207,142,0.08); }}
.badge.warn {{ border-color: rgba(245,158,11,0.4); color: var(--warn); background: rgba(245,158,11,0.08); }}
.badge.bad {{ border-color: rgba(239,68,68,0.4); color: var(--bad); background: rgba(239,68,68,0.08); }}
.badge.acc {{ border-color: rgba(240,162,74,0.5); color: var(--acc); background: var(--acc-dim); }}
.grid {{
  display: grid;
  gap: 14px;
}}
.card {{
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 16px 18px;
}}
.w-card {{
  display: grid;
  grid-template-columns: 78px minmax(0, 1fr);
  gap: 16px;
  align-items: start;
}}
@media (max-width: 680px) {{
  .w-card {{ grid-template-columns: 1fr; }}
}}
.tier-box {{
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
}}
.tier-letter {{
  width: 62px;
  height: 62px;
  border-radius: 14px;
  display: grid;
  place-items: center;
  font: 700 34px/1 'Cinzel', serif;
  color: #fff;
}}
.tier-S {{ background: linear-gradient(135deg, #ea580c, #c2410c); }}
.tier-A {{ background: linear-gradient(135deg, #eab308, #ca8a04); color: #1a1302; }}
.tier-B {{ background: linear-gradient(135deg, #3b82f6, #1d4ed8); }}
.tier-C {{ background: linear-gradient(135deg, #14b8a6, #0f766e); }}
.tier-D {{ background: linear-gradient(135deg, #64748b, #334155); }}
.tier-group {{
  border: 1px solid var(--line);
  border-left: 5px solid var(--line);
  border-radius: 14px;
  overflow: hidden;
  margin-bottom: 18px;
  background: var(--card);
}}
.tier-group-head {{
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  border-bottom: 1px solid var(--line);
}}
.tier-group-S {{ border-left-color: #ea580c; }}
.tier-group-S .tier-group-head {{ background: rgba(234,88,12,0.14); border-bottom-color: rgba(234,88,12,0.35); }}
.tier-group-A {{ border-left-color: #eab308; }}
.tier-group-A .tier-group-head {{ background: rgba(234,179,8,0.13); border-bottom-color: rgba(234,179,8,0.35); }}
.tier-group-B {{ border-left-color: #3b82f6; }}
.tier-group-B .tier-group-head {{ background: rgba(59,130,246,0.13); border-bottom-color: rgba(59,130,246,0.35); }}
.tier-group-C {{ border-left-color: #14b8a6; }}
.tier-group-C .tier-group-head {{ background: rgba(20,184,166,0.13); border-bottom-color: rgba(20,184,166,0.35); }}
.tier-group-D {{ border-left-color: #64748b; }}
.tier-group-D .tier-group-head {{ background: rgba(100,116,139,0.14); border-bottom-color: rgba(100,116,139,0.35); }}
.w-card.t-S {{ border-left: 5px solid #ea580c; }}
.w-card.t-A {{ border-left: 5px solid #eab308; }}
.w-card.t-B {{ border-left: 5px solid #3b82f6; }}
.w-card.t-C {{ border-left: 5px solid #14b8a6; }}
.tier-divider {{
  display: flex;
  align-items: center;
  gap: 10px;
  margin: 18px 0 8px;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}}
.tier-divider::after {{
  content: '';
  flex: 1;
  height: 2px;
  border-radius: 2px;
  background: currentColor;
  opacity: 0.35;
}}
.td-S {{ color: #fb923c; }}
.td-A {{ color: #facc15; }}
.td-B {{ color: #60a5fa; }}
.td-C {{ color: #2dd4bf; }}
.pct-lbl {{
  font: 700 18px/1 'Inter', sans-serif;
  color: var(--ink);
}}
.dps-lbl {{
  font-size: 12px;
  color: var(--mut);
}}
.w-head {{
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
  margin-bottom: 6px;
}}
.w-head h3 {{
  margin: 0;
  font-size: 20px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}}
.dmg-type {{
  font-size: 13px;
  color: var(--mut);
  margin-bottom: 10px;
}}
.chips {{
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin: 8px 0 10px;
}}
.chip {{
  font-size: 13px;
  padding: 4px 10px;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: var(--bg2);
}}
.chip.full {{
  background: var(--acc-dim);
  border-color: rgba(240,162,74,0.45);
  color: var(--ink);
  font-weight: 600;
}}
.chip.part {{
  border-style: dashed;
  color: var(--mut);
}}
.stats-row {{
  display: flex;
  flex-wrap: wrap;
  gap: 8px 16px;
  font-size: 13px;
  color: var(--mut);
  background: var(--bg2);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 8px 12px;
  margin-bottom: 10px;
}}
.stats-row b {{ color: var(--ink); }}
.gear-row {{
  font-size: 13px;
  color: var(--mut);
  margin-bottom: 10px;
}}
.gear-row b {{ color: var(--ink); }}
.actions {{
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
}}
.btn-open {{
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 8px 14px;
  border-radius: 9px;
  background: var(--acc);
  color: #161108;
  text-decoration: none;
  font-weight: 700;
  font-size: 13px;
}}
.btn-open:hover {{ filter: brightness(1.08); }}
.alt-details {{
  margin-top: 10px;
  border-top: 1px solid var(--line);
  padding-top: 8px;
}}
.alt-details summary {{
  cursor: pointer;
  color: var(--acc);
  font-size: 13px;
  font-weight: 600;
}}
.alt-list {{
  display: grid;
  gap: 8px;
  margin-top: 8px;
}}
.alt-item {{
  background: var(--bg2);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 10px 12px;
  font-size: 13px;
}}
table {{
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
}}
th, td {{
  padding: 10px 12px;
  border-bottom: 1px solid var(--line);
  text-align: left;
  vertical-align: top;
}}
th {{
  color: var(--mut);
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  background: var(--bg2);
}}
.tbl-wrap {{
  overflow-x: auto;
  border: 1px solid var(--line);
  border-radius: 12px;
  background: var(--card);
}}
.callout {{
  background: rgba(240,162,74,0.08);
  border: 1px solid rgba(240,162,74,0.35);
  border-radius: 12px;
  padding: 12px 16px;
  margin-bottom: 16px;
  font-size: 14px;
}}
.bar-bg {{
  height: 10px;
  background: var(--bg2);
  border-radius: 999px;
  overflow: hidden;
  border: 1px solid var(--line);
}}
.bar-fill {{
  height: 100%;
  background: linear-gradient(90deg, #ea580c, #f0a24a);
}}
.two-col {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr));
  gap: 14px;
}}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>Dauntless Reforged · Tier List Verificada</h1>
      <p class="subtitle">Builds optimizadas por arma, omnicélula y elemento del Behemoth con mecánicas verificadas en la Wiki oficial y la base de datos de Dauntless Builder (v1.14.6). 265 builds legales decodificadas y comprobadas, con mods dinámicos, Espada Plateada (2 ventajas) y Reforja 10.</p>
    </div>
    <div class="ver-switch" id="verSwitch">
      <button data-ver="1.14.6" class="active">Definitiva 1.14.6</button>
      <button data-ver="1.12.0">Tu versión 1.12.0 (66 cél.)</button>
    </div>
  </header>

  <nav class="nav" id="mainNav">
    <button data-tab="tier" class="active">🏆 Tier List por Arma</button>
    <button data-tab="elem">🔥 Por Elemento</button>
    <button data-tab="omni">⚡ Por Omnicélula</button>
    <button data-tab="safe">🛡️ Seguras (Sin Depredador)</button>
    <button data-tab="cmp">📊 1.14.6 vs 1.12.0</button>
    <button data-tab="audit">🔬 Auditoría y Mecánicas</button>
  </nav>

  <main id="app"></main>
</div>

<script>
const DATA = {data_js};

let state = {{
  ver: '1.14.6',
  tab: 'tier',
  tonics: 'no_tonics',
  elem: 'radiant',
  reforge10: false,
  team4: false
}};

function adjustEval(ev) {{
  let dps = ev.total_dps;
  let asPct = ev.as_pct;
  let msPct = ev.ms_pct;
  let extra = [];
  if (state.reforge10) {{
    // Slayer's Path Reforge 10: +5% AS (Strikers), +5% Power (Axe), +5% MS (Repeaters)
    const newAs = Math.min(50, +(asPct + 5).toFixed(1));
    const asRatio = (1 + newAs / 100) / (1 + asPct / 100);
    dps = dps * asRatio * 1.05;
    asPct = newAs;
    msPct = +(msPct + 5).toFixed(1);
    extra.push('Reforja 10 (+5% AS, +5% Poder, +5% MS)');
  }}
  if (state.team4) {{
    // 4-player coordinated team: ally Pike wound Aether Rush (+15% AS/+15% dmg) + ally Reuse
    const newAs = Math.min(50, +(asPct + 15).toFixed(1));
    const asRatio = (1 + newAs / 100) / (1 + asPct / 100);
    dps = dps * asRatio * 1.09;
    asPct = newAs;
    extra.push('Equipo 4J (Ataque de Éter aliado)');
  }}
  return {{ ...ev, total_dps: +dps.toFixed(1), as_pct: asPct, ms_pct: msPct, extra }};
}}

const esc = s => String(s).replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));

function tierFromPct(pct) {{
  if (pct >= 90) return 'S';
  if (pct >= 78) return 'A';
  if (pct >= 68) return 'B';
  return 'C';
}}

function renderPerks(perks) {{
  return `<div class="chips">` + perks.map(([es, val]) =>
    `<span class="chip ${{val===6?'full':'part'}}">${{esc(es)}} ${{val}}/6</span>`
  ).join('') + `</div>`;
}}

function renderStats(ev) {{
  const capWarn = ev.as_overcap > 0 ? ` <span class="badge warn">Tope +50% (+${{ev.as_overcap}}% sobrante)</span>` : '';
  return `<div class="stats-row">
    <span>Daño bruto: <b>+${{ev.raw_pct}}%</b></span>
    <span>Vel. ataque: <b>+${{ev.as_pct}}%</b>/50%${{capWarn}}</span>
    <span>Crítico: <b>${{ev.cc_pct}}%</b> × <b>+${{ev.cd_pct}}%</b></span>
    <span>Vel. mov: <b>+${{ev.ms_pct}}%</b></span>
    ${{ev.shields > 0 ? `<span>Escudos: <b>${{ev.shields}}</b></span>` : ''}}
    <span>Desglose DPS: Arma <b>${{ev.weapon_dps}}</b> · Omni <b>${{ev.omni_dps}}</b> · Farol <b>${{ev.lantern_dps}}</b></span>
  </div>`;
}}

function renderTier() {{
  const ver = state.ver;
  const mode = state.tonics;
  const byW = DATA.best_by_weapon[ver][mode];
  const entries = Object.entries(byW).map(([wt, builds]) => ({{
    wt,
    top: {{ ...builds[0], eval: adjustEval(builds[0].eval) }},
    alts: builds.slice(1).map(b => ({{ ...b, eval: adjustEval(b.eval) }}))
  }}));
  entries.sort((a, b) => b.top.eval.total_dps - a.top.eval.total_dps);
  const maxDps = entries[0].top.eval.total_dps;

  let html = `
    <div class="bar">
      <div class="pills">
        <button class="pill ${{mode==='no_tonics'?'active':''}}" onclick="setTonics('no_tonics')">Sin tónicos</button>
        <button class="pill ${{mode==='with_tonics'?'active':''}}" onclick="setTonics('with_tonics')">Con tónicos (Frenesí + Blitz + Éter)</button>
        <button class="pill ${{state.reforge10?'active':''}}" onclick="toggleReforge()">⚡ Reforja 10 (+5% AS/Poder/MS)</button>
        <button class="pill ${{state.team4?'active':''}}" onclick="toggleTeam()">👥 Equipo 4J (con Pica aliada)</button>
      </div>
      <div>
        <span class="badge acc">${{ver === '1.14.6' ? '81 células · Mods dinámicos · Espada Plateada' : '66 células · Tempestad +5%/4s · Bastión 175%/30s'}}</span>
      </div>
    </div>
  `;

  if (ver === '1.12.0') {{
    html += `<div class="callout"><b>Nota de tu versión (1.12.0):</b> En 1.12.0 <b>Tempestad</b> escala al <b>+5% por cada 1% de velocidad de movimiento cada 4 s</b> (mucho más fuerte que en 1.14.6), por lo que en <b>Pica</b> y <b>Cuchillas</b> (que activan Ataque de Éter + Implacable = +30% vel. mov.) Tempestad lidera sin tónicos. Si aún no tienes <b>Disciplina</b>, abre la pestaña de alternativas en cada arma para ver la build de <b>Aparición (Revenant)</b> o <b>Tempestad</b>.</div>`;
  }}

  html += `<div class="grid">`;
  let lastTier = null;
  for (const {{ wt, top, alts }} of entries) {{
    const winfo = DATA.weapons[wt];
    const pct = (top.eval.total_dps / maxDps * 100);
    const tl = tierFromPct(pct);
    if (tl !== lastTier) {{
      lastTier = tl;
      const tLabel = {{S:'Tier S · Meta dominante (≥90 %)', A:'Tier A · Muy fuerte (78–89 %)', B:'Tier B · Competitiva (68–77 %)', C:'Tier C · Situacional'}}[tl];
      html += `<div class="tier-divider td-${{tl}}">${{tLabel}}</div>`;
    }}
    const discNote = (ver === '1.12.0' && top.omni_id === 2) ? `<span class="badge warn">Aún no tienes Disciplina (ver alt. abajo)</span>` : '';
    const gcBadge = top.eval.glass_cannon ? `<span class="badge bad">🔥 Glass Cannon (Fuego / Shrowd &lt;20% vida)</span>` : '';
    const woundBadge = winfo.can_wound
      ? `<span class="badge ok">Causa Herida nativa</span>`
      : `<span class="badge">Sin Herida nativa</span>`;

    html += `
      <article class="card w-card t-${{tl}}">
        <div class="tier-box">
          <div class="tier-letter tier-${{tl}}">${{tl}}</div>
          <div class="pct-lbl">${{pct.toFixed(1)}}%</div>
          <div class="dps-lbl">${{Math.round(top.eval.total_dps)}} DPS</div>
        </div>
        <div>
          <div class="w-head">
            <h3>${{esc(winfo.es)}} ${{woundBadge}} ${{gcBadge}} ${{discNote}}</h3>
            <span class="badge acc">${{esc(top.omni_es)}} · ${{esc(top.lantern_es)}}</span>
          </div>
          <div class="dmg-type">Tipo de daño: <b>${{esc(winfo.dmg_type)}}</b></div>
          ${{renderPerks(top.perks)}}
          ${{renderStats(top.eval)}}
          <div class="gear-row">
            <b>Arma:</b> ${{esc(top.gear.weapon_es)}} + <b>${{esc(top.gear.bond_es)}}</b>${{top.gear.bond_ue ? ` <span class="badge">${{esc(top.gear.bond_ue)}}</span>` : ''}}<br>
            <b>Especial/Mod:</b> ${{top.gear.parts_es.map(esc).join(' + ')}}<br>
            <b>Armadura:</b> ${{top.gear.armour.map(esc).join(' · ')}}
          </div>
          <div class="actions">
            <a class="btn-open" href="${{top.gear.url}}" target="_blank" rel="noopener">Abrir build en Dauntless Builder ↗</a>
          </div>
          ${{alts.length ? `
            <details class="alt-details">
              <summary>Ver ${{alts.length}} alternativas con otras omnicélulas (${{alts.map(a => a.omni_es + ' ' + (a.eval.total_dps/maxDps*100).toFixed(1)+'%').join(' · ')}})</summary>
              <div class="alt-list">
                ${{alts.map(a => `
                  <div class="alt-item">
                    <div class="w-head">
                      <b>${{esc(a.omni_es)}} · ${{esc(a.lantern_es)}}</b>
                      <span><b>${{(a.eval.total_dps/maxDps*100).toFixed(1)}}%</b> (${{Math.round(a.eval.total_dps)}} DPS)</span>
                    </div>
                    ${{renderPerks(a.perks)}}
                    <div class="gear-row" style="margin-bottom:6px">
                      Vel. ataque: <b>+${{a.eval.as_pct}}%</b> · Crítico: <b>${{a.eval.cc_pct}}% × +${{a.eval.cd_pct}}%</b> · Arma: ${{esc(a.gear.weapon_es)}} + ${{esc(a.gear.bond_es)}}
                    </div>
                    <a class="btn-open" style="padding:6px 12px;font-size:12px" href="${{a.gear.url}}" target="_blank" rel="noopener">Abrir en Builder ↗</a>
                  </div>
                `).join('')}}
              </div>
            </details>
          ` : ''}}
        </div>
      </article>
    `;
  }}
  html += `</div>`;
  return html;
}}

function renderOmni() {{
  const ver = state.ver;
  const omnis = Object.values(DATA.best_by_omni[ver]).sort((a,b) => b.avg_dps - a.avg_dps);
  const maxAvg = omnis[0].avg_dps;

  let html = `<div class="callout">Ranking promedio de cada <b>Omnicélula</b> (sin tónicos) calculado sobre las 7 armas con su mejor combinación legal de ventajas y farol en <b>${{ver}}</b>.</div><div class="grid">`;
  for (const om of omnis) {{
    const pct = om.avg_dps / maxAvg * 100;
    const tl = tierFromPct(pct);
    const note112 = (ver === '1.12.0' && om.omni_id === 4) ? '<span class="badge ok">1.12.0: +5%/1% MS · 4 s CD</span>'
      : (ver === '1.12.0' && om.omni_id === 1) ? '<span class="badge warn">1.12.0: 175% escudos · 30 s CD</span>'
      : (ver === '1.12.0' && om.omni_id === 2) ? '<span class="badge warn">Aún no la tienes en 1.12.0</span>' : '';

    html += `
      <article class="card">
        <div class="w-head">
          <h3><span class="tier-letter tier-${{tl}}" style="width:36px;height:36px;font-size:20px;border-radius:8px;display:inline-grid">${{tl}}</span> ${{esc(om.omni_es)}} ${{note112}}</h3>
          <span class="badge acc">Promedio 7 armas: ${{pct.toFixed(1)}}% (${{Math.round(om.avg_dps)}} DPS)</span>
        </div>
        <div class="tbl-wrap" style="margin-top:10px">
          <table>
            <thead><tr><th>Arma</th><th>DPS</th><th>Farol</th><th>Ventajas (36/36)</th><th>Enlace</th></tr></thead>
            <tbody>
              ${{Object.entries(om.weapons).sort((a,b)=>b[1].eval.total_dps-a[1].eval.total_dps).map(([wt, b]) => `
                <tr>
                  <td><b>${{esc(DATA.weapons[wt].short)}}</b></td>
                  <td><b>${{Math.round(b.eval.total_dps)}}</b><br><span style="font-size:12px;color:var(--mut)">AS +${{b.eval.as_pct}}%</span></td>
                  <td>${{esc(b.lantern_es)}}</td>
                  <td>${{b.perks.map(([es,v])=>`<span class="badge" style="margin:2px">${{esc(es)}} ${{v}}</span>`).join('')}}</td>
                  <td><a class="btn-open" style="padding:6px 10px;font-size:12px" href="${{b.gear.url}}" target="_blank" rel="noopener">Builder ↗</a></td>
                </tr>
              `).join('')}}
            </tbody>
          </table>
        </div>
      </article>
    `;
  }}
  html += `</div>`;
  return html;
}}

function renderSafe() {{
  const ver = state.ver;
  const safe = DATA.safe_builds[ver];
  const entries = Object.entries(safe).sort((a,b) => b[1].eval.total_dps - a[1].eval.total_dps);
  const maxDps = entries[0][1].eval.total_dps;

  let html = `<div class="callout"><b>Builds Seguras (Sin Depredador ni Fuego):</b> ideales cuando aún recibes golpes o juegas Escaladas/Pruebas sin perder el 35% de daño por un toque. Usan <b>Bastión + Galvanizada + Skarn</b> o <b>Tempestad / Glacial</b> con 100% de consistencia.</div><div class="grid">`;
  for (const [wt, b] of entries) {{
    const pct = b.eval.total_dps / maxDps * 100;
    html += `
      <article class="card">
        <div class="w-head">
          <h3>${{esc(DATA.weapons[wt].es)}} <span class="badge ok">${{esc(b.omni_es)}}</span> <span class="badge">${{esc(b.lantern_es)}}</span></h3>
          <span class="badge acc">${{Math.round(b.eval.total_dps)}} DPS (${{pct.toFixed(1)}}%)</span>
        </div>
        ${{renderPerks(b.perks)}}
        ${{renderStats(b.eval)}}
        <div class="gear-row">
          <b>Arma:</b> ${{esc(b.gear.weapon_es)}} + <b>${{esc(b.gear.bond_es)}}</b> · <b>Especial/Mod:</b> ${{b.gear.parts_es.map(esc).join(' + ')}}<br>
          <b>Armadura:</b> ${{b.gear.armour.map(esc).join(' · ')}}
        </div>
        <a class="btn-open" href="${{b.gear.url}}" target="_blank" rel="noopener">Abrir build segura en Builder ↗</a>
      </article>
    `;
  }}
  html += `</div>`;
  return html;
}}

function renderCompare() {{
  let html = `
    <div class="callout"><b>Impacto real de jugar en 1.12.0 frente a 1.14.6:</b> compara la mejor build legal de cada arma en 1.14.6 (con Impulso, Reciclaje, Reutilización, Fuego) contra tu mejor build legal en 1.12.0 (66 células + Tempestad +5%/4s).</div>
    <div class="tbl-wrap">
      <table>
        <thead><tr><th>Arma</th><th>1.14.6 Sin Tónicos</th><th>1.12.0 Sin Tónicos</th><th>Retención 1.12.0</th><th>Por qué cambia</th></tr></thead>
        <tbody>
  `;
  const reasons = {{
    war_pike: 'Tempestad +5%/4s + Crueldad + Implacable casi igualan a 1.14.6 (solo pierde Impulso).',
    chain_blades: 'Tempestad +5%/4s + Crueldad + Implacable retienen casi todo el daño.',
    ostian_repeaters: 'Es el arma que MÁS pierde: en 1.14.6 Reciclaje (+60% daño bruto) e Impulso son brutales.',
    aether_strikers: 'Pierde Impulso (+100% daño crítico) y Reutilización; compensa con Astucia + Pulso + Furia Evasiva.',
    hammer: 'Pierde Impulso; Rompetierras poderoso + Cargador antiguo + Dominación mantienen alto DPS.',
    axe: 'Retiene altísimo porcentaje: Embate siniestro + Pulso + Adrenalina + Dominación ya existen en 1.12.0.',
    sword: 'Pierde Impulso y Reutilización; Sobrecarga vengadora + Aparición mantienen el ritmo.'
  }};
  for (const wt of Object.keys(DATA.weapons)) {{
    const d14 = DATA.best_by_weapon['1.14.6']['no_tonics'][wt][0];
    const d12 = DATA.best_by_weapon['1.12.0']['no_tonics'][wt][0];
    const ret = (d12.eval.total_dps / d14.eval.total_dps * 100);
    html += `
      <tr>
        <td><b>${{esc(DATA.weapons[wt].es)}}</b></td>
        <td><b>${{Math.round(d14.eval.total_dps)}} DPS</b><br><span style="font-size:12px;color:var(--mut)">${{esc(d14.omni_es)}}</span></td>
        <td><b>${{Math.round(d12.eval.total_dps)}} DPS</b><br><span style="font-size:12px;color:var(--mut)">${{esc(d12.omni_es)}}</span></td>
        <td>
          <b>${{ret.toFixed(1)}}%</b>
          <div class="bar-bg" style="margin-top:4px;width:120px"><div class="bar-fill" style="width:${{Math.min(100,ret)}}%"></div></div>
        </td>
        <td style="font-size:13px;color:var(--mut)">${{reasons[wt]}}</td>
      </tr>
    `;
  }}
  html += `</tbody></table></div>`;
  return html;
}}

function renderAudit() {{
  return `
    <div class="callout"><b>Auditoría completa de inconsistencias corregidas:</b> cada punto fue verificado contra la <b>Wiki oficial de Dauntless</b> y los archivos JSON reales de <b>Dauntless Builder (Reforged v1.14.6)</b>.</div>
    <div class="tbl-wrap" style="margin-bottom:18px">
      <table>
        <thead><tr><th>Incógnita / Error del artefacto anterior</th><th>Realidad verificada en Wiki + Builder DB</th><th>Corrección aplicada aquí</th></tr></thead>
        <tbody>
          <tr>
            <td><b>Crueldad (+100% vs heridas) puesta en las 7 armas</b></td>
            <td>Solo <b>Pica de Guerra</b> (ligeros) y <b>Cuchillas</b> (pesados) tienen ataques de tipo <b>Perforación</b>. Hacha, Espada, Martillo, Golpeadores y Repetidoras hacen <b>0 daño hiriente</b> en solitario.</td>
            <td>Bloqueo estricto: Crueldad e Implacable dan 0% y se excluyen en las otras 5 armas. En Pica y Cuchillas sí se modelan Herida y Ataque de Éter (+15%→+30% daño/AS/MS).</td>
          </tr>
          <tr>
            <td><b>Bravura de Embermane como farol #1 universal y daño de farol inflado</b></td>
            <td>Tras el rework de faroles (parche 1.7.0), Embermane <b>ya NO da velocidad de ataque</b> (bola de fuego a los 4 s). Además, los faroles comparten <b>30 s de enfriamiento base</b> (~25 s en combate) y su daño directo es daño plano de objeto: <b>no hace crítico ni escala con Depredador/Frenético</b>.</td>
            <td>Física real de faroles (barra de carga 30 s y daño plano que solo escala con Fervor). En DPS puro dominan <b>Fervor de Shrike</b> (+15 % AS/+15 % MS que sí multiplica arma, Impulso y Tempestad) y <b>Farol de andanada</b> (2750 + interrupción); en Bastión/seguras domina <b>Rebeldía de Skarn</b>.</td>
          </tr>
          <tr>
            <td><b>Tónicos estimados como ×1,25 / ×1,45 multiplicativos</b></td>
            <td><b>Tónico de Frenesí</b> (+15%, +30% enfurecido) suma en la cubeta <b>aditiva</b> de daño bruto. <b>Tónico Blitz</b> (+15% AS, +24% con Catalizador +6) suma a velocidad de ataque sujeta al <b>tope duro de +50%</b>.</td>
            <td>Fórmula exacta aditiva por cubeta con Catalizador +6 (+60% efecto y duración) y recorte real al tope +50% de AS (evitando desperdiciar células de velocidad).</td>
          </tr>
          <tr>
            <td><b>Frenesí asesino +6 en builds con tónicos</b></td>
            <td>Frenesí asesino da <b>+15% AS tanto en +3 como en +6</b> (solo cambia duración de 20 s a 40 s). Ponerlo al +6 desperdicia 3 puntos de ventaja sin subir el DPS.</td>
            <td>Priorizado al +3 cuando hace falta AS; los 3 puntos ahorrados van a daño bruto o crítico.</td>
          </tr>
          <tr>
            <td><b>Mismas ventajas para las 7 armas</b></td>
            <td><b>Repetidoras</b> no pueden correr desenfundadas (Adrenalina inútil) y hacen 0 aturdimiento, pero clavan <b>Reciclaje +6 (+60%)</b>. <b>Hacha</b> pierde acumulaciones de Frenético por golpes lentos pero brilla con <b>Adrenalina + Pulso</b>.</td>
            <td>Perfil individual por arma (frecuencia de golpe, gasto de resistencia, precisión por parte, aturdimiento y sinergia de Pulso con ataques pesados).</td>
          </tr>
          <tr>
            <td><b>Especiales y Mods subóptimos en Martillo y Hacha</b></td>
            <td>El artefacto anterior usaba Salva conmocionante en Martillo y Embate incesante en Hacha.</td>
            <td>Corregido al meta verificado: <b>Rompetierras poderoso + Cargador antiguo</b> (Martillo) y <b>Embate siniestro + Cilindro sobrecargado</b> (Hacha).</td>
          </tr>
          <tr>
            <td><b>Diferencias 1.12.0 vs 1.14.6 sin verificar armas de evento</b></td>
            <td>Todos los Behemoths de Reforged (Sahvyt, Frostwülf, Alyra, Fenroar) ya existían antes de 1.12.0, pero <b>Espada Plateada</b> (Frostfall 1.12.x) y <b>Garras Doradas</b> (1.13.x) son posteriores.</td>
            <td>Excluidas Espada Plateada y Garras Doradas en 1.12.0, y aplicadas las cifras exactas de tu juego: <b>Tempestad +5%/4 s</b> y <b>Bastión 175%/30 s</b>.</td>
          </tr>
          <tr>
            <td><b>Efectos únicos de armas (vínculos) y sinergia Fuego + Shrowd</b></td>
            <td><b>Shrowd</b> da <b>+50 % daño por debajo del 20 % de vida</b> (con <b>Fuego +6</b> bajas a 1 HP sin morir ni romper Depredador, logrando ~88 % de uptime + +20 % AS + +30 % MS para Impulso). Además, <b>Rezakiri</b> (12 % golpe doble = ×1,12 multiplicativo) y <b>Riftstalker</b> (orbes +22–31 %) superan a Sahvyt en la mayoría de armas. Nota: Fuego NO combina con Revenant (a 1 HP no puedes drenar 500 HP para invocar zarcillos).</td>
            <td>Todos los vínculos clave (Shrowd, Rezakiri, Riftstalker, Hellion, Sahvyt, Frostwülf, Skarn) se evalúan con su efecto real de <code>weapons.json</code>. En 1.14.6 se muestran tanto el techo con <b>Fuego + Shrowd</b> como las alternativas estándar sin Fuego; en 1.12.0 (sin Fuego) lideran <b>Rezakiri</b> y <b>Riftstalker</b>.</td>
          </tr>
          <tr>
            <td><b>Búsqueda por plantillas manuales (repartos +3/+6, especiales, mods y vínculos)</b></td>
            <td>Probar solo plantillas de 5 células a +6 deja fuera repartos híbridos muy superiores (ej. <code>6/6/6/6/3/3/3/3</code> con <b>Reciclaje +3</b>, <b>Frenético +3</b>, <b>Reutilización +3</b>, <b>Omnioleada +6</b>), mods como <b>Hojas dentadas</b> (Cuchillas) o <b>Cargador extendido</b> (Martillo), y vínculos de subespecie como <b>Drask Truenoprofundo</b> (+30 % a Cabezas en Golpeadores y Repetidoras con Evasión aethérica +3).</td>
            <td>Reemplazado por un <b>buscador combinatorio exhaustivo</b> (Beam Search + optimización local legal 1-opt/2-opt) sobre las 42 células con impacto en DPS (34 en 1.12.0), los 7 faroles, todos los especiales/mods viables y todas las familias de vínculos de <code>weapons.json</code>.</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="card" style="margin-bottom:14px">
      <h3 style="margin-top:0">Tier List de Efectos Únicos de Armas · S a D (23 familias verificadas en weapons.json)</h3>
      <p style="font-size:13px;color:var(--mut);margin:0 0 12px">Clasificación de mejor a peor según su aporte real al DPS sostenido y su ventaja innata (+3). Las armas <b>Neutrales</b> (Gnasher, Shrike, Quillshot) no pueden vincularse a legendarias, y las <b>Exóticas</b> (El Hambre, La Mano de Dios, Edicto Fundido, Soles Gemelos) no aceptan vínculos ni especiales estándar.</p>
      ${{['S','A','B','C','D'].map(tl => {{
        const rows = Object.entries(DATA.bond_ues || {{}}).filter(([_, info]) => info.tier === tl);
        if (!rows.length) return '';
        const tierDesc = {{
          S: 'Meta absoluto · definen las mejores builds del juego',
          A: 'Muy fuertes · competitivas o meta por arma/elemento',
          B: 'Viables · buen nicho, burst corto o alternativa de escudos',
          C: 'Utilidad o farmeo · bajo aporte al daño de núcleo',
          D: 'No recomendadas para DPS sostenido'
        }}[tl];
        return `
          <div class="tier-group tier-group-${{tl}}">
            <div class="tier-group-head">
              <span class="tier-letter tier-${{tl}}" style="width:38px;height:38px;font-size:21px;border-radius:9px;display:inline-grid;flex:none">${{tl}}</span>
              <div><b style="font-size:16px">Tier ${{tl}}</b> <span style="font-size:13px;color:var(--mut)">· ${{tierDesc}}</span></div>
            </div>
            <div style="overflow-x:auto">
              <table>
                <thead><tr><th style="width:15%">Familia</th><th style="width:13%">Elemento</th><th style="width:18%">Ventaja innata</th><th style="width:28%">Efecto único real (weapons.json)</th><th style="width:26%">Veredicto</th></tr></thead>
                <tbody>
                  ${{rows.map(([k, info]) => `
                    <tr>
                      <td><b>${{esc(k.replace('_',' ').toUpperCase())}}</b></td>
                      <td>${{esc(info.el)}}</td>
                      <td><span class="badge">${{esc(info.perk)}}</span></td>
                      <td style="font-size:13px">${{esc(info.ue)}}</td>
                      <td style="font-size:13px;color:var(--mut)">${{esc(info.verdict)}}</td>
                    </tr>
                  `).join('')}}
                </tbody>
              </table>
            </div>
          </div>
        `;
      }}).join('')}}
    </div>

    <div class="two-col">
      <div class="card">
        <h3 style="margin-top:0">Tipos de ataque por arma (Wiki)</h3>
        <table>
          <thead><tr><th>Arma</th><th>Tipo de ataque</th><th>Herida</th></tr></thead>
          <tbody>
            ${{Object.values(DATA.weapons).map(w => `
              <tr>
                <td><b>${{esc(w.short)}}</b></td>
                <td style="font-size:13px;color:var(--mut)">${{esc(w.dmg_type)}}</td>
                <td>${{w.can_wound ? '<span class="badge ok">Sí</span>' : '<span class="badge">No</span>'}}</td>
              </tr>
            `).join('')}}
          </tbody>
        </table>
      </div>
      <div class="card">
        <h3 style="margin-top:0">Faroles verificados (CD base 30 s, acelerado por golpes)</h3>
        <table>
          <thead><tr><th>Farol</th><th>Efecto real en Reforged</th></tr></thead>
          <tbody>
            ${{Object.values(DATA.lanterns).map(l => `
              <tr>
                <td><b>${{esc(l.es)}}</b></td>
                <td style="font-size:13px;color:var(--mut)">${{esc(l.role)}}</td>
              </tr>
            `).join('')}}
          </tbody>
        </table>
      </div>
    </div>
  `;
}}

function renderElem() {{
  const ver = state.ver;
  const el = state.elem;
  const einfo = DATA.elements[el];
  const byEl = DATA.by_element[ver][el];
  const entries = Object.entries(byEl).sort((a,b) => b[1].eval.elem_dps - a[1].eval.elem_dps);
  const maxDps = entries[0][1].eval.elem_dps;

  let html = `
    <div class="bar">
      <div class="pills">
        ${{Object.entries(DATA.elements).map(([k, info]) =>
          `<button class="pill ${{el===k?'active':''}}" onclick="setElem('${{k}}')">vs ${{esc(info.es.replace('Behemoth ',''))}}</button>`
        ).join('')}}
      </div>
      <span class="badge acc">Ventaja Elemental (+80 Poder ≈ +12 % daño real) · Usa ${{esc(einfo.use_es)}}</span>
    </div>
    <div class="callout"><b>Contra ${{esc(einfo.es)}}:</b> equipar <b>${{esc(einfo.use_es)}}</b> otorga ventaja elemental (+80 Poder ≈ <b>×1,12</b> de daño real). Aquí tienes la mejor build legal de cada arma con ese elemento exacto en <b>${{ver}}</b>.</div>
    <div class="grid">
  `;
  for (const [wt, b] of entries) {{
    const pct = b.eval.elem_dps / maxDps * 100;
    const tl = tierFromPct(pct);
    const gcBadge = b.eval.glass_cannon ? `<span class="badge bad">🔥 Glass Cannon</span>` : '';
    html += `
      <article class="card w-card t-${{tl}}">
        <div class="tier-box">
          <div class="tier-letter tier-${{tl}}">${{tl}}</div>
          <div class="pct-lbl">${{pct.toFixed(1)}}%</div>
          <div class="dps-lbl">${{Math.round(b.eval.elem_dps)}} DPS</div>
        </div>
        <div>
          <div class="w-head">
            <h3>${{esc(DATA.weapons[wt].es)}} ${{gcBadge}}</h3>
            <span class="badge acc">${{esc(b.omni_es)}} · ${{esc(b.lantern_es)}}</span>
          </div>
          ${{renderPerks(b.perks)}}
          ${{renderStats(b.eval)}}
          <div class="gear-row">
            <b>Arma:</b> ${{esc(b.gear.weapon_es)}} + <b>${{esc(b.gear.bond_es)}}</b>${{b.gear.bond_ue ? ` <span class="badge">${{esc(b.gear.bond_ue)}}</span>` : ''}}<br>
            <b>Especial/Mod:</b> ${{b.gear.parts_es.map(esc).join(' + ')}}<br>
            <b>Armadura:</b> ${{b.gear.armour.map(esc).join(' · ')}}
          </div>
          <a class="btn-open" href="${{b.gear.url}}" target="_blank" rel="noopener">Abrir build elemental en Builder ↗</a>
        </div>
      </article>
    `;
  }}
  html += `</div>`;
  return html;
}}

function render() {{
  const app = document.getElementById('app');
  if (state.tab === 'tier') app.innerHTML = renderTier();
  else if (state.tab === 'elem') app.innerHTML = renderElem();
  else if (state.tab === 'omni') app.innerHTML = renderOmni();
  else if (state.tab === 'safe') app.innerHTML = renderSafe();
  else if (state.tab === 'cmp') app.innerHTML = renderCompare();
  else if (state.tab === 'audit') app.innerHTML = renderAudit();
}}

window.setTonics = mode => {{ state.tonics = mode; render(); }};
window.setElem = el => {{ state.elem = el; render(); }};
window.toggleReforge = () => {{ state.reforge10 = !state.reforge10; render(); }};
window.toggleTeam = () => {{ state.team4 = !state.team4; render(); }};

document.querySelectorAll('#verSwitch button').forEach(btn => {{
  btn.addEventListener('click', () => {{
    document.querySelectorAll('#verSwitch button').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    state.ver = btn.dataset.ver;
    render();
  }});
}});

document.querySelectorAll('#mainNav button').forEach(btn => {{
  btn.addEventListener('click', () => {{
    document.querySelectorAll('#mainNav button').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    state.tab = btn.dataset.tab;
    render();
  }});
}});

render();
</script>
</body>
</html>
"""

with open(OUT_HTML, 'w', encoding='utf-8') as f:
    f.write(HTML)
print(f'Wrote {OUT_HTML} ({len(HTML)} bytes)')
