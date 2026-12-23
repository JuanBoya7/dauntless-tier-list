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
.guide-details {{
  margin-top: 8px;
  border: 1px solid rgba(96,165,250,0.28);
  background: rgba(96,165,250,0.06);
  border-radius: 10px;
  padding: 7px 11px;
}}
.guide-details summary {{
  cursor: pointer;
  color: var(--blue);
  font-size: 13px;
  font-weight: 600;
  list-style: none;
  display: flex;
  align-items: center;
  gap: 6px;
}}
.guide-details summary::-webkit-details-marker {{ display: none; }}
.guide-details summary::before {{
  content: '▸';
  display: inline-block;
  transition: transform .15s;
}}
.guide-details[open] summary::before {{ transform: rotate(90deg); }}
.guide-body {{
  margin-top: 8px;
  padding-top: 8px;
  border-top: 1px solid rgba(96,165,250,0.2);
  display: grid;
  gap: 6px;
  font-size: 13px;
  color: var(--ink);
  line-height: 1.5;
}}
.guide-body ul {{
  margin: 0;
  padding-left: 18px;
  display: grid;
  gap: 5px;
}}
.guide-body li b {{ color: var(--acc); }}
.guide-sub {{
  font-size: 12px;
  color: var(--mut);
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
.map-layout {{
  display: grid;
  grid-template-columns: minmax(0, 1.45fr) minmax(260px, 1fr);
  gap: 14px;
  align-items: start;
}}
@media (max-width: 900px) {{
  .map-layout {{ grid-template-columns: 1fr; }}
}}
.map-wrap {{
  background: #0b0f17;
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 10px;
  overflow: hidden;
}}
.map-wrap svg {{
  width: 100%;
  height: auto;
  display: block;
}}
.chest-pin {{
  cursor: pointer;
  transition: transform .15s;
}}
.chest-pin:hover circle.pin-bg {{
  filter: brightness(1.22);
}}
.chest-step-btn {{
  width: 100%;
  text-align: left;
  background: var(--bg2);
  border: 1px solid var(--line);
  color: var(--ink);
  border-radius: 10px;
  padding: 8px 10px;
  cursor: pointer;
  font: 500 13px/1.4 'Inter', sans-serif;
  display: flex;
  gap: 10px;
  align-items: flex-start;
  transition: .15s;
}}
.chest-step-btn:hover {{ border-color: var(--acc); }}
.chest-step-btn.active {{
  border-color: var(--acc);
  background: var(--acc-dim);
}}
.step-num {{
  flex: none;
  width: 24px;
  height: 24px;
  border-radius: 999px;
  background: var(--acc);
  color: #161108;
  font-weight: 800;
  font-size: 12px;
  display: grid;
  place-items: center;
}}
.xp-pill-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
  gap: 8px;
  margin-top: 10px;
}}
.xp-pill {{
  background: var(--bg2);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 8px 10px;
  text-align: center;
}}
.xp-pill.sweet {{
  border-color: rgba(62,207,142,0.55);
  background: rgba(62,207,142,0.10);
}}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>Dauntless Reforged · Tier List Verificada</h1>
      <p class="subtitle">Builds optimizadas por arma (hasta 6 variantes top organizadas por estilo), omnicélula y elemento con búsqueda combinatoria exhaustiva verificada contra la Wiki oficial y Dauntless Builder (v1.14.6). 344 builds legales decodificadas, guías de combate por build y rutas de EXP y Cofres.</p>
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
    <button data-tab="guides">🗺️ Guías (EXP y Cofres)</button>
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
  guide: 'exp',
  chestStep: 1,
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

function renderPlaybook(wt, b, ver, mode) {{
  const pm = {{}};
  for (const [, val, en] of b.perks) pm[en] = val;
  const ev = b.eval;
  const pid = b.gear.part_id || '';
  const btag = b.gear.bond_tag || '';
  const wPct = Math.round(ev.weapon_dps / Math.max(1, ev.total_dps) * 100);
  const oPct = Math.round(ev.omni_dps / Math.max(1, ev.total_dps) * 100);

  // 1. Estilo de juego general
  let styleTxt = `<b>${{wPct}} %</b> del DPS sale de tus golpes de arma y <b>${{oPct}} %</b> de la omnicélula.`;
  if (ev.glass_cannon) {{
    styleTxt += ' Estilo <b>alto riesgo / máximo techo</b>: busca bajar rápido por debajo del 20 % de vida y mantener presión constante sin recibir golpes.';
  }} else if (b.omni_id === 4 && oPct >= 35) {{
    styleTxt += ' Estilo <b>esquiva + embestida</b>: tu prioridad es esquivar ataques, apilar velocidad de movimiento y lanzar Tempestad en cada enfriamiento sobre partes sin romper.';
  }} else if (!pm['Predator'] && (ev.shields >= 250 || b.omni_id === 1 || b.omni_id === 3)) {{
    styleTxt += ' Estilo <b>consistente y seguro</b>: no dependes de Depredador ni de jugar a 1 HP, así que un golpe ocasional no desploma tu daño.';
  }} else {{
    styleTxt += ' Estilo <b>combos sostenidos y críticos</b>: mantén presión continua sobre la parte objetivo y aprovecha las ventanas de aturdimiento/herida.';
  }}

  // 2. Omnicélula
  const omniTips = {{
    4: ver === '1.12.0'
      ? '<b>Tempestad (1.12.0 · +5 %/1 % MS · 4 s CD):</b> esquiva a través de los ataques para cargar <i>Velocidad</i> (máx. 5) y activa la embestida cada ~4 s <b>apuntando a partes NO rotas</b> (el bono de vel. mov. solo aplica a partes intactas). Dispara justo después de esquivar o con tus picos de velocidad activos.'
      : '<b>Tempestad (1.14.6 · +3 %/1 % MS · 6 s CD):</b> mantén cargas de <i>Velocidad</i> esquivando ataques y usa la activa cada ~6 s sobre <b>partes sin romper</b> cuando tengas activos tus bonos de velocidad de movimiento.',
    2: '<b>Disciplina:</b> usa el puñetazo para <b>parryar</b> ataques y acumular <i>Fuego interior</i> (4 cargas = estado <i>Disciplinado</i>: +50 % prob. crítico por 40 s, pero recibes +100 % daño y -50 % curación). Descarga tus combos más pesados durante esos 40 s y extrema las esquivas.',
    5: '<b>Aparición (Revenant):</b> activa con ≥500 HP cuando el Behemoth quede quieto para clavar los <b>5 zarcillos</b> y <b>recoge los Orbes del Vacío</b> (+4 % daño c/u). Durante ~15–21 s no puedes curarte; evita recibir golpes hasta que termine el estado y te regenere.',
    1: '<b>Bastión:</b> tu DPS viene de <b>mantener la barra de escudos alta</b> para potenciar <i>Galvanizada</i>. <b>No gastes el salto activo en cada enfriamiento</b> (borraría tus escudos y tu prob. crítico); úsalo solo como remate o cuando puedas recuperar escudos al instante.',
    6: '<b>Artificiero:</b> envía el dron directo sobre la parte del Behemoth que vas a golpear para marcarla (+15 % daño durante 15 s cada 20 s). En equipo también revive a distancia o bloquea proyectiles.',
    3: '<b>Glacial (Iceborne):</b> lanza la lanza de hielo preferiblemente <b>a vida llena</b> (1.500 daño, el doble) o justo antes de un ataque difícil para ganar inmunidad a aturdimiento y +10 % robo de vida por 8 s.'
  }}[b.omni_id] || '';

  // 3. Farol
  const lanternTips = {{
    6: '<b>Fervor de Shrike:</b> actívalo al iniciar tu ráfaga de daño o justo antes de embestir con Tempestad / abrir ventana de herida; sus +15 % AS y +15 % MS (hasta +24,7 % con Fervor) multiplican tanto tus combos como Impulso/Tempestad.',
    7: '<b>Rebeldía de Skarn:</b> actívalo apenas recargue mientras estás cuerpo a cuerpo; genera hasta 600 escudos que protegen tu vida, evitan perder Depredador y alimentan Galvanizada.',
    8: '<b>Farol de andanada:</b> suelta la bomba (explota tras 1 s, 2.750 daño) cuando el Behemoth esté quieto o para <b>interrumpir</b> cargas inestables.',
    1: '<b>Ojo de Drask:</b> alinea el rayo a lo largo del cuerpo del Behemoth (cabeza a cola) para lograr múltiples impactos de 400 daño y activar estado eléctrico.',
    4: '<b>Brillo de Pangar:</b> colócalo a los pies del Behemoth cuando esté aturdido o quieto para aprovechar los 10 s de daño gélido y ralentizar sus animaciones.',
    3: '<b>Florecimiento de Koshai:</b> úsalo para reposicionarte pegado al Behemoth o tras recibir daño para recuperar vida con su 15 % de robo de vida (no cura durante Revenant).',
    2: '<b>Bravura de Embermane:</b> lánzalo solo con el Behemoth aturdido o anclado porque la bola tarda 4 s en explotar.'
  }}[b.lantern_id] || '';

  // 4. Arma, Especial y Mod
  let weaponTip = '';
  if (wt === 'war_pike') {{
    weaponTip = '<b>Pica de Guerra:</b> abre siempre con ataques ligeros (<i>Perforación</i>) en una parte hasta <b>herirla</b> (activa Furor Aethérico + Crueldad + Cabeza de lanza de verdugo), y luego castiga esa misma parte herida con golpes pesados/cosecha.';
    if (pid.includes('wellspring')) weaponTip += ' Carga munición y activa <b>Manantial salvaje</b> justo al herir o aturdir para sumar +30 % prob. crítico durante 10 s.';
    else if (pid.includes('leap')) weaponTip += ' Usa <b>Salto imprudente</b> desde media distancia con munición llena para cerrar brechas con burst masivo.';
  }} else if (wt === 'chain_blades') {{
    weaponTip = '<b>Cuchillas:</b> alterna combos rápidos para cargar ímpetu y usa <b>Danza del segador</b> (ataque pesado en el aire con cargas altas) para el golpe fuerte.';
    if (pid.includes('serrated')) weaponTip += ' Con <b>Hojas dentadas</b>, encadena ataques ligeros para potenciar los siguientes 4 ataques pesados de <i>Perforación</i> y abrir heridas rápido antes de rematar.';
    else if (pid.includes('hurricane')) weaponTip += ' Con <b>Hojas de huracán</b>, usa <i>Giro de hojas</i> para acumular daño en el siguiente golpe (cuida el aguante para esquivar).';
  }} else if (wt === 'aether_strikers') {{
    weaponTip = '<b>Golpeadores:</b> mantén activos los dos mantras (<i>Forma Tempestuosa</i> + <i>Rompedor de Karma</i>) antes de disparar <b>Rayo adamante</b> o <b>Choque de titanes</b> (duplica su daño).';
    if (pid.includes('cyclonic')) weaponTip += ' Con <b>Placa ciclónica</b>, deja correr <i>Forma Tempestuosa</i> hasta que le queden &lt;10 s para aprovechar el +15 % daño antes de refrescarla.';
    if (pid.includes('inertial')) weaponTip += ' Con <b>Guardamanos de Inercia</b>, usa <i>Oleada</i> con frecuencia para mantener las 3 cargas de +15 % vel. mov.';
  }} else if (wt === 'hammer') {{
    weaponTip = '<b>Martillo:</b> carga éter en tu munición y coloca el respiradero de <b>Rompetierras poderoso</b> para caminar sobre él y mantener el bono de daño, cerrando combos en la cabeza con <i>Aetherslam</i>.';
    if (pid.includes('extended')) weaponTip += ' Con <b>Cargador extendido</b>, busca descargar <i>Aetherslam</i> con las 6 balas cargadas de éter para máximo burst y aturdimiento.';
    else if (pid.includes('antique')) weaponTip += ' Con <b>Cargador antiguo</b> (2 balas), prioriza mantener siempre munición cargada con éter para exprimir el +300 % de bono en Rompetierras.';
  }} else if (wt === 'axe') {{
    weaponTip = '<b>Hacha:</b> carga ataques hasta nivel 3 para llenar barra y lanza <b>Embate siniestro</b> apenas cargue (recoge el hacha al vuelo para acelerar el siguiente lanzamiento y escalar Determinación).';
    if (pid.includes('railsplitter')) weaponTip += ' <b>Clave de Cantimplora de leñador:</b> bebe tus tónicos <b>mientras el hacha está lanzada en el aire/suelo</b> para recibir el +50 % extra de efectividad.';
    else if (pid.includes('overcharged')) weaponTip += ' Con <b>Cilindro sobrecargado</b>, sube rápido a 4 cargas de Determinación (+75 % daño) y no dejes expirar el medidor.';
  }} else if (wt === 'sword') {{
    weaponTip = '<b>Espada:</b> genera Valor rápido y entra en <b>Sobrecarga vengadora</b> (+20 % AS); aprovecha el parry de Sobrecarga (800 daño + 1 Valor) en cada ataque telegrafiado.';
    if (pid.includes('keen')) weaponTip += ' Con <b>Filo afilado</b>, lanza el proyectil de <i>Oleada de espada</i> cada ≤10 s para mantener permanente el +25 % de vel. mov.';
    else if (pid.includes('dynamic')) weaponTip += ' Con <b>Núcleo dinámico</b>, encadena dos combos de Valor dentro de 5 s para que el segundo pegue +30 % más fuerte.';
  }} else if (wt === 'ostian_repeaters') {{
    weaponTip = '<b>Repetidoras:</b> recarga siempre <b>pegado al Behemoth (recarga potenciada)</b>, marca una parte accesible con <b>Cámara de tirador</b> (+60 % daño 10 s) y recoge la <b>Empuñadura de capitán</b> (+15 % AS).';
    if (pid.includes('tactician')) weaponTip += ' Con <b>Cargador táctico</b>, vacía el cargador hasta exactamente <b>0 balas</b> antes de hacer recarga potenciada para restar 4 s al enfriamiento de ambas habilidades.';
    else if (pid.includes('lucky')) weaponTip += ' Con <b>Cargador afortunado</b>, los últimos disparos del cargador alcanzan máxima prob. crítica: alinea tus ventanas de daño en la segunda mitad del cargador.';
  }}

  // 5. Efecto único del vínculo
  const bondTips = {{
    shrowd: '<b>Vínculo Shrowd:</b> requiere estar <b>por debajo del 20 % de vida</b> para activar +50 % daño; no uses frascos de curación ni fuentes que te suban por encima de ese umbral.',
    rezakiri: '<b>Vínculo Rezakiri:</b> 12 % de golpe doble pasivo (×1,12 real); escala de forma natural con tu velocidad de ataque y críticos sin requisitos extra.',
    riftstalker: '<b>Vínculo Riftstalker:</b> mantén presión continua sin pausas mayores a 5 s para sostener ≥5 orbes de sombra (donde el bono por orbe se duplica).',
    drask: ['axe','hammer','aether_strikers','ostian_repeaters'].includes(wt)
      ? '<b>Vínculo Drask:</b> concéntrate en golpear la <b>Cabeza</b> del Behemoth para aprovechar el +30 % de daño.'
      : '<b>Vínculo Drask:</b> prioriza golpear la <b>Cola</b> cuando esté accesible para activar el +30 % de daño.',
    sahvyt: '<b>Vínculo Sahvyt:</b> esquivar ataques reduce el enfriamiento del bumerán eléctrico (325 daño multi-impacto).',
    hellion: '<b>Vínculo Hellion:</b> mantén cadenas constantes de golpes para detonar el daño ígneo plano cada pocos impactos.',
    frostwulf: '<b>Vínculo Frostwülf:</b> después de activar el farol, <b>pasa sobre el géiser</b> para recoger los +125 escudos acumulables (máx. 600).',
    silver_sword: '<b>La Espada de plata:</b> amplifica todos tus escudos en +50 % y suma +300 vida máx.; prioriza apilar escudos sin desperdiciarlos.',
    kharabak: '<b>Vínculo Kharabak:</b> al invocar las hojas giratorias, ataca sin pausa para acelerarlas al máximo antes de que exploten.',
    alyra: '<b>Vínculo Alyra:</b> usa el glifo rojo para daño (1.500) o salta para cambiar al glifo azul (+150 escudos) según necesites supervivencia.'
  }}[btag] || '';

  // 6. Claves dinámicas de células presentes
  const perkNotes = [];
  if (pm['Savagery'] || pm['Relentless']) perkNotes.push('<b>Heridas (Crueldad/Implacable):</b> abre una herida cuanto antes y concéntrate en esa parte herida; cada 1.500 de daño en parte herida reinicia el <i>Furor Aethérico</i> (+30 % daño/AS/MS con Implacable +6).');
  if (pm['Fire']) perkNotes.push('<b>Fuego:</b> tus golpes drenan vida hasta dejarte en 1 HP sin matarte ni romper Depredador; evita curarte si llevas Shrowd y juega sin recibir golpes.');
  if (pm['Predator']) perkNotes.push('<b>Depredador:</b> prioriza esquivar antes que forzar un golpe extra; recibir un toque te quita el +35 % durante 15 s.');
  if (pm['Pulse']) perkNotes.push('<b>Pulso:</b> vigila el contador (cada 5.º golpe en +6 es crítico garantizado) para alinearlo con tu golpe más pesado o especial.');
  if (pm['Invigorated']) perkNotes.push('<b>Vigor:</b> mantén tu aguante <b>por debajo del 50 %</b> (esquivando, corriendo o atacando) para conservar el +50 % vel. mov. activo.');
  if (pm['Fleet Footed']) perkNotes.push('<b>Paso ligero:</b> esquiva cada ≤10 s (aunque sea para reposicionarte) para mantener el pico de vel. mov. en Impulso y Tempestad.');
  if (pm['Omnisurge']) perkNotes.push('<b>Omniaumento:</b> activa tu omnicélula apenas cargue; en +6 además recorta un 40 % el enfriamiento de tu farol en cada uso.');
  if (pm['Impulse']) perkNotes.push('<b>Impulse:</b> tu daño crítico escala hasta +100 % al alcanzar +50 % de vel. mov.; coordina tus fuentes de velocidad (Fuego, Shrike, Paso ligero, Implacable, Fundido) antes de tu ventana fuerte.');
  if (pm['Recycle']) perkNotes.push('<b>Reciclaje:</b> apunta <b>siempre a la misma parte</b> sin cambiar de objetivo para sostener las cargas (+30 % en +3 / +60 % en +6).');
  if (pm['Adrenaline']) perkNotes.push('<b>Adrenalina:</b> lucha con la barra de aguante baja (sin quedarte sin esquiva de emergencia) para maximizar el bono de daño.');
  if (pm['Drop']) perkNotes.push('<b>Afán (Drop):</b> fija tu regeneración de aguante al 25 %, dejando <i>Vigor</i> y <i>Adrenalina</i> activos casi todo el combate; administra bien el tramo corto de aguante para esquivar.');
  if (pm['Conservation']) perkNotes.push('<b>Conservación:</b> cada vez que expira un bono temporal de vel. mov. (Paso ligero, Shrike, Fundido) ganas escudos automáticamente para Galvanizada.');
  if (pm['Catalyst'] || mode === 'with_tonics') perkNotes.push('<b>Tónicos (Frenesí + Blitz + Éter):</b> tómalos justo al iniciar el encuentro (con Catalizador +6 duran 96 s y rinden +60 % más).');
  if (pm['Molten']) perkNotes.push('<b>Fundido:</b> recoge los corazones que caen cerca del Behemoth para sostener +10 % AS y +10 % MS sin desperdiciar ranuras.');

  return `
    <details class="guide-details">
      <summary>📖 Guía de combate, estilo y rotación para esta build</summary>
      <div class="guide-body">
        <ul>
          <li><b>Estilo y ritmo:</b> ${{styleTxt}}</li>
          <li>${{omniTips}}</li>
          <li>${{lanternTips}}</li>
          <li>${{weaponTip}}</li>
          ${{bondTips ? `<li>${{bondTips}}</li>` : ''}}
          ${{perkNotes.map(n => `<li>${{n}}</li>`).join('')}}
        </ul>
      </div>
    </details>
  `;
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
          ${{top.variant_label ? `<div style="margin:4px 0 6px"><span class="badge" style="background:rgba(96,165,250,0.14);border-color:rgba(96,165,250,0.4);color:var(--blue)">#1 · ${{esc(top.variant_label)}}</span></div>` : ''}}
          <div class="dmg-type">Tipo de daño: <b>${{esc(winfo.dmg_type)}}</b></div>
          ${{renderPerks(top.perks)}}
          ${{renderStats(top.eval)}}
          <div class="gear-row">
            <b>Arma:</b> ${{esc(top.gear.weapon_es)}} + <b>${{esc(top.gear.bond_es)}}</b>${{top.gear.bond_ue ? ` <span class="badge">${{esc(top.gear.bond_ue)}}</span>` : ''}}<br>
            <b>Especial/Mod:</b> ${{top.gear.parts_es.map(esc).join(' + ')}}<br>
            <b>Armadura:</b> ${{top.gear.armour.map(esc).join(' · ')}}
          </div>
          <div class="actions">
            <a class="btn-open" href="${{top.gear.url}}" target="_blank" rel="noopener">Abrir build #1 en Dauntless Builder ↗</a>
          </div>
          ${{renderPlaybook(wt, top, ver, mode)}}
          ${{alts.length ? `
            <details class="alt-details">
              <summary>Ver ${{alts.length}} variantes top organizadas en este tier (${{alts.slice(0,3).map((a, idx) => '#' + (idx+2) + ' ' + a.omni_es + ' ' + (a.eval.total_dps/top.eval.total_dps*100).toFixed(1)+'%').join(' · ')}}${{alts.length > 3 ? ' · …' : ''}})</summary>
              <div class="alt-list">
                ${{alts.map((a, idx) => {{
                  const relPct = (a.eval.total_dps / top.eval.total_dps * 100);
                  const diffTop = a.eval.total_dps - top.eval.total_dps;
                  const diffW = a.eval.weapon_dps - top.eval.weapon_dps;
                  const wTag = diffW >= 150 ? ` · <span style="color:var(--ok)">+${{Math.round(diffW)}} DPS arma</span>` : '';
                  const lbl = a.variant_label ? `<span class="badge" style="margin-left:6px;font-size:11px">${{esc(a.variant_label)}}</span>` : '';
                  return `
                  <div class="alt-item">
                    <div class="w-head">
                      <div><b>#${{idx+2}} · ${{esc(a.omni_es)}} · ${{esc(a.lantern_es)}}</b>${{lbl}}</div>
                      <span><b>${{Math.round(a.eval.total_dps)}} DPS</b> <span style="font-size:12px;color:var(--mut)">(${{relPct.toFixed(1)}}% del #1, ${{diffTop >= 0 ? '+' : ''}}${{Math.round(diffTop)}} DPS)</span></span>
                    </div>
                    ${{renderPerks(a.perks)}}
                    <div class="gear-row" style="margin-bottom:6px">
                      <b>Desglose:</b> Arma <b>${{Math.round(a.eval.weapon_dps)}}</b> · Omni <b>${{Math.round(a.eval.omni_dps)}}</b>${{wTag}} · AS <b>+${{a.eval.as_pct}}%</b> · Crít <b>${{a.eval.cc_pct}}% × +${{a.eval.cd_pct}}%</b>${{a.eval.shields > 0 ? ` · Escudos <b>${{a.eval.shields}}</b>` : ''}}<br>
                      <b>Arma:</b> ${{esc(a.gear.weapon_es)}} + <b>${{esc(a.gear.bond_es)}}</b> · <b>Especial/Mod:</b> ${{a.gear.parts_es.map(esc).join(' + ')}}<br>
                      <b>Armadura:</b> ${{a.gear.armour.map(esc).join(' · ')}}
                    </div>
                    <div class="actions">
                      <a class="btn-open" style="padding:6px 12px;font-size:12px" href="${{a.gear.url}}" target="_blank" rel="noopener">Abrir variante #${{idx+2}} en Builder ↗</a>
                    </div>
                    ${{renderPlaybook(wt, a, ver, mode)}}
                  </div>
                `;}}).join('')}}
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
        ${{renderPlaybook(wt, b, ver, 'no_tonics')}}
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
          ${{renderPlaybook(wt, b, ver, 'no_tonics')}}
        </div>
      </article>
    `;
  }}
  html += `</div>`;
  return html;
}}

const CHEST_NODES = [
  {{ id: 1, x: 205, y: 405, title: 'Sendero NW · Arbustos Rojos', mode: 'A pie (esprint)', desc: 'Desde la plataforma de aparición (Sur), corre hacia el noroeste siguiendo el sendero nevado junto a las rocas oscuras y arbustos rojizos. Primer cofre rápido a ~12 s de empezar.' }},
  {{ id: 2, x: 135, y: 318, title: 'Borde de Acantilado Oeste', mode: 'A pie (esprint)', desc: 'Sigue bordeando la pared de roca y el acantilado hacia el noroeste; el cofre suele descansar pegado al borde nevado cerca de árboles dispersos (zona de Gnasher menor).' }},
  {{ id: 3, x: 185, y: 235, title: 'Puente / Arco de Ruinas', mode: 'A pie (esprint)', desc: 'Cruza el estrecho puente natural hacia la estructura de ruinas de piedra y el arco sobre el barranco. Revisa pegado a la base de las piedras.' }},
  {{ id: 4, x: 280, y: 175, title: 'Pinar Helado (Bajada)', mode: 'A pie / Esquiva', desc: 'Avanza dejando atrás los andamios de madera y baja ligeramente al claro de pinos altos con marcas de escarcha y arbustos rojos pegados a la cornisa.' }},
  {{ id: 5, x: 375, y: 120, title: 'Pilar de Roca Alto', mode: 'A pie (subida) / Doble salto Fenroar', desc: 'Sube hacia el norte sobre la meseta/pilar de roca plano y nevado. El doble salto de Fenroar ahorra varios segundos en esta subida. (Punto de corte si haces la ruta ultrarrápida de 5 cofres + reiniciar).' }},
  {{ id: 6, x: 470, y: 155, title: 'Cornisa Rocosa Norte', mode: 'Caída / Esprint corto', desc: 'Déjate caer o cruza la cresta hacia el saliente rocoso inferior junto a los pinos antes del gran barranco norte.' }},
  {{ id: 7, x: 605, y: 118, title: 'Pico Norte Alto · Cofre A', mode: 'Planeador (cian)', desc: 'Despliega el planeador desde la Cornisa Norte para cruzar el abismo hasta el pico más alto del norte. Aquí se agrupan 3 puntos muy cercanos.' }},
  {{ id: 8, x: 668, y: 148, title: 'Pico Norte Alto · Cofre B', mode: 'A pie (corto)', desc: 'Rodea la cresta del mismo pico norte mirando hacia el mirador sobre las zonas bajas de la isla; escucha el zumbido agudo característico.' }},
  {{ id: 9, x: 642, y: 210, title: 'Pico Norte Alto · Cofre C', mode: 'A pie / Salto corto', desc: 'Desciende un escalón del pico norte hacia el borde oriental antes de acercarte al respiradero de éter.' }},
  {{ id: 10, x: 545, y: 365, title: 'Campamento de Madera Inferior', mode: 'Respiradero de Éter + Planeador', desc: 'Usa el respiradero de éter para lanzarte hacia el sur/suroeste y planea directo al campamento de plataformas y escaleras de madera. Al abrir el #10, recarga la isla (o hazlo en caza privada).' }}
];

function renderGuides() {{
  const g = state.guide;
  let html = `
    <div class="bar">
      <div class="pills">
        <button class="pill ${{g==='exp'?'active':''}}" onclick="setGuide('exp')">📈 Ruta de Farmeo de EXP (Nivel 1 → 20)</button>
        <button class="pill ${{g==='chests'?'active':''}}" onclick="setGuide('chests')">🧰 Ruta de Cofres de Patrulla (Mapa Táctico)</button>
      </div>
      <span class="badge acc">Mecánicas verificadas · Reforged 1.12.0 y 1.14.6</span>
    </div>
  `;

  if (g === 'exp') {{
    html += `
      <div class="callout">
        <b>Regla de oro de EXP en Reforged:</b> tu XP por Behemoth depende estrictamente de <b>(Nivel Behemoth − Nivel de tu Arma)</b>. El tope máximo es <b>225 XP base</b> al pelear con Behemoths <b>+5 niveles por encima</b> (pelear a +6 o +10 NO da más XP, solo alarga la pelea). <b>TTK (tiempo por muerte) manda sobre el +5:</b> matar 2 Behemoths de +3 niveles (350 XP) en el tiempo que te toma 1 de +5 niveles (225 XP) siempre gana.
      </div>

      <div class="card" style="margin-bottom:14px">
        <h3 style="margin:0 0 6px">Fórmula exacta de XP por Behemoth (Wiki oficial)</h3>
        <div class="xp-pill-grid">
          <div class="xp-pill"><div style="font-size:12px;color:var(--mut)">−6 o menos</div><b style="color:var(--bad)">0 XP</b></div>
          <div class="xp-pill"><div style="font-size:12px;color:var(--mut)">−5 a −1</div><b>25–85 XP</b></div>
          <div class="xp-pill"><div style="font-size:12px;color:var(--mut)">0 (igual nivel)</div><b>100 XP</b></div>
          <div class="xp-pill"><div style="font-size:12px;color:var(--mut)">+1 / +2</div><b>125 / 150 XP</b></div>
          <div class="xp-pill sweet"><div style="font-size:12px;color:var(--ok)">+3 / +4 (óptimo rápido)</div><b>175 / 200 XP</b></div>
          <div class="xp-pill sweet"><div style="font-size:12px;color:var(--ok)">+5 o más (TOPE)</div><b>225 XP</b></div>
        </div>
        <div style="margin-top:10px;font-size:13px;color:var(--mut)">
          <b>Escaladas (multiplicador ×0,75):</b> <b>1–13</b> trata todos los Behemoths como <b>Nivel 11</b> (hasta 169 XP c/u) y <b>10–50</b> como <b>Nivel 19</b> (hasta 169 XP c/u), pero sin correr entre arenas y con amplificadores de poder. · <b>Recompensas (Bounties):</b> Bronce <b>250 XP</b>, Plata <b>450 XP</b>, Oro <b>700 XP</b> (fijas; guárdalas para cobrar en <b>Niv. 17–20</b> o justo al reforjar en Niv. 1).
        </div>
      </div>

      <div class="card" style="margin-bottom:14px">
        <h3 style="margin:0 0 10px">Ruta exacta paso a paso (Cuándo moverte de isla)</h3>
        <div class="tbl-wrap">
          <table>
            <thead>
              <tr>
                <th style="width:12%">Tu Nivel</th>
                <th style="width:24%">Dónde ir (y cuándo cambiar)</th>
                <th style="width:16%">Nivel Behemoths</th>
                <th style="width:24%">Presas rápidas prioritarias</th>
                <th style="width:24%">Estrategia de optimización</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><b>Niv. 1 → 5</b></td>
                <td><b>Cala Espinardiente</b> (<i>Emberthorn Cove</i>) → <b>Cascadas de Hierro</b> (<i>Iron Falls</i>)<br><span class="badge ok" style="margin-top:4px">Atajo: Escalada 1–13</span></td>
                <td>Niv. 1–6<br>(Esc. 1–13 = Niv. 11)</td>
                <td><b>Gnasher menor</b>, <b>Embermane menor</b> (si interrumpes), <b>Skarn</b></td>
                <td>Si ya tienes Escaladas subidas al 25, <b>1–2 rondas de Escalada Eléctrica/Gélida 1–13</b> te suben del 1 al 7–8 volando. O cobra Bounties guardadas al reforjar para saltar del 1 al 5 al instante.</td>
              </tr>
              <tr>
                <td><b>Niv. 5 → 9</b></td>
                <td><b>Piedra Hendida</b> (<i>Sunderstone</i>) → <b>Pico de Aulric</b> (<i>Aulric's Peak</i>) / <b>Arenas Inquietas</b></td>
                <td>Niv. 6–11</td>
                <td><b>Embermane</b> (con <i>boops</i>), <b>Quillshot</b>, <b>Charrogg</b></td>
                <td>Trasládate a la siguiente isla en cuanto tu nivel quede a <b>≤2 niveles</b> del Behemoth máximo de la zona. Ignora Boreus si aparece.</td>
              </tr>
              <tr>
                <td><b>Niv. 9 → 14</b></td>
                <td><b>Cayo Frío</b> (<i>Coldrunner Key</i>) → <b>Cabo Furia</b> (<i>Cape Fury</i>)</td>
                <td>Niv. 10–15</td>
                <td><b>Gnasher</b>, <b>Quillshot</b>, <b>Drask</b>, <b>Pangar</b></td>
                <td>Prioriza <b>Eventos de Isla</b> con 3–5 jugadores: encadenan varios Behemoths seguidos en la misma arena sin perder tiempo corriendo.</td>
              </tr>
              <tr>
                <td><b>Niv. 14 → 17</b></td>
                <td><b>Confines de Hades</b> (<i>Hades Reach</i>)<br><span class="badge acc" style="margin-top:4px">Alt: Escalada 10–50</span></td>
                <td>Niv. 14–18<br>(Esc. 10–50 = Niv. 19)</td>
                <td><b>Charrogg</b>, <b>Gnasher ígneo</b>, <b>Embermane</b> (con <i>Fundido</i>)</td>
                <td>El punto dulce clásico de Reforja: eventos muy concurridos y Behemoths predecibles. Con árbol de Escalada 25, <b>Escalada Eléctrica/Gélida 10–50</b> desde nivel 14 es rapidísima y segura.</td>
              </tr>
              <tr>
                <td><b>Niv. 17 → 18</b></td>
                <td><b>Santuario del Crepúsculo</b> (<i>Twilight Sanctuary</i>) o <b>Rocas del Acertijo</b> (<i>Conundrum Rocks</i>)</td>
                <td>Niv. 16–20</td>
                <td><b>Gnasher</b>, <b>Quillshot</b>, <b>Drask</b> (evitar Shrowd / Valomyr en solitario)</td>
                <td>Mantente aquí solo hasta alcanzar <b>Nivel 18</b> (o continúa en Escalada 10–50 hasta 18–19 si juegas solo).</td>
              </tr>
              <tr>
                <td><b>Niv. 18 → 20</b></td>
                <td><b>La Fragua de las Llamas</b> (<i>The Blazeworks</i>)</td>
                <td>Niv. 21–24</td>
                <td><b>Charrogg</b>, <b>Phalanx</b>, <b>Quillshot ígneo</b> (en grupo / eventos)</td>
                <td>A nivel 18–19 vuelves a cobrar los <b>225 XP máximos (+5 niveles)</b>. Aprovecha los eventos públicos y remata los últimos tramos del 19→20 cobrando tus <b>Bounties de Plata (450 XP) y Oro (700 XP)</b>.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <div class="two-col">
        <div class="card">
          <h3 style="margin:0 0 8px;color:var(--ok)">🟢 Presas más rápidas (Máxima XP/minuto)</h3>
          <ul style="margin:0;padding-left:18px;display:grid;gap:6px;font-size:13px">
            <li><b>Gnasher (normal / ígneo):</b> el mejor saco de boxeo del juego. Animaciones lentas, muy telegrafiadas, cero fases invulnerables y poca movilidad.</li>
            <li><b>Charrogg (normal / esporas):</b> cuerpo gigante y muy lento; encadena heridas y aturdimientos rapidísimo (solo esquiva los charcos de lava).</li>
            <li><b>Quillshot (normal / ígneo):</b> hitbox enorme; al romper sus púas cae aturdido una y otra vez.</li>
            <li><b>Embermane (si interrumpes):</b> corre directo a ti; con <i>boops</i> constantes cae en 40–60 s. <i>(Si fallas interrupciones, baja a moderado).</i></li>
            <li><b>Drask / Skarn (con armas de aplastamiento):</b> poca movilidad horizontal y cabezas muy expuestas.</li>
          </ul>
        </div>
        <div class="card">
          <h3 style="margin:0 0 8px;color:var(--bad)">🔴 Behemoths que hunden tu XP/minuto (Evítalos en solitario)</h3>
          <ul style="margin:0;padding-left:18px;display:grid;gap:6px;font-size:13px">
            <li><b>Boreus:</b> activa escudo de hielo invulnerable que te obliga a matar esbirros; puro tiempo muerto.</li>
            <li><b>Valomyr:</b> teletransportes continuos y enjambres de orbes que rompen <i>Depredador</i> y cortan combos.</li>
            <li><b>Rezakiri:</b> pasa media pelea flotando fuera de alcance cuerpo a cuerpo.</li>
            <li><b>Shrowd / Bloodshot Shrowd:</b> mucha vida, clones y fase de oscuridad que alargan la run.</li>
            <li><b>Stormclaw / Riftstalker:</b> carreras largas, vallas eléctricas y portales constantes si no clavas cada interrupción.</li>
          </ul>
        </div>
      </div>
    `;
  }} else {{
    const activeNode = CHEST_NODES.find(n => n.id === state.chestStep) || CHEST_NODES[0];
    html += `
      <div class="callout">
        <b>Mejor isla para Cofres de Patrulla (verificado):</b> <b>Puesto Boreal (<i>Boreal Outpost</i>)</b> lidera con <b>6,13 cofres/minuto</b> y <b>10 cofres garantizados</b> en un mapa compacto (seguida en empate técnico por <b>Cayo Frío / <i>Coldrunner Key</i></b> con <b>6,00 cofres/minuto</b> y 10 cofres). <b>Importante:</b> el botín por llave (Rams, Méritos, Chispas y Fichas) <b>NO escala por nivel de isla</b>, así que farmear Puesto Boreal da exactamente lo mismo pero mucho más rápido.
      </div>

      <div class="card" style="margin-bottom:14px">
        <div class="w-head">
          <h3 style="margin:0">Mapa Táctico Interactivo · Puesto Boreal (10 Cofres en ~70–90 s)</h3>
          <span class="badge ok">Haz clic en cualquier número (1–10) para ver el detalle</span>
        </div>
        <p style="font-size:12px;color:var(--mut);margin:4px 0 12px">
          <i>Nota transparente:</i> Dauntless no cuenta con minimapa oficial en el juego; este plano táctico reconstruye la topografía y el orden óptimo de los 10 hitos reales de Puesto Boreal a partir del recorrido verificado en video (<a href="https://www.youtube.com/watch?v=kF5M1BHeZxs" target="_blank" rel="noopener" style="color:var(--acc)">ver recorrido real en YouTube ↗</a>).
        </p>

        <div class="map-layout">
          <div class="map-wrap">
            <svg viewBox="0 0 800 500" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Mapa táctico de ruta de 10 cofres en Puesto Boreal">
              <defs>
                <radialGradient id="skyBg" cx="50%" cy="45%" r="65%">
                  <stop offset="0%" stop-color="#182236"/>
                  <stop offset="100%" stop-color="#0a0e16"/>
                </radialGradient>
                <linearGradient id="snowIsl" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" stop-color="#283852"/>
                  <stop offset="55%" stop-color="#1e2b40"/>
                  <stop offset="100%" stop-color="#172033"/>
                </linearGradient>
                <marker id="arrAmb" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                  <path d="M 0 1 L 10 5 L 0 9 z" fill="#f0a24a"/>
                </marker>
                <marker id="arrCyn" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                  <path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8"/>
                </marker>
              </defs>

              <rect width="800" height="500" fill="url(#skyBg)"/>

              <!-- Subtle grid -->
              <g stroke="#22304a" stroke-width="0.7" opacity="0.45">
                <line x1="0" y1="125" x2="800" y2="125"/><line x1="0" y1="250" x2="800" y2="250"/><line x1="0" y1="375" x2="800" y2="375"/>
                <line x1="200" y1="0" x2="200" y2="500"/><line x1="400" y1="0" x2="400" y2="500"/><line x1="600" y1="0" x2="600" y2="500"/>
              </g>

              <!-- Floating Island Base Terrain -->
              <path d="M 270 465 C 190 455, 115 415, 92 340 C 75 280, 108 215, 155 170 C 205 122, 295 82, 395 75 C 460 70, 505 112, 535 120 C 575 82, 655 72, 705 118 C 745 155, 738 235, 695 295 C 660 345, 628 410, 545 432 C 460 455, 355 475, 270 465 Z" fill="url(#snowIsl)" stroke="#4c648a" stroke-width="2.5"/>

              <!-- Elevation contours & landmarks -->
              <path d="M 155 248 L 210 218 L 222 232 L 167 262 Z" fill="#475569" stroke="#94a3b8" stroke-width="1.2"/>
              <text x="148" y="205" fill="#94a3b8" font-size="11" font-weight="600">Puente / Ruinas</text>

              <!-- Elevated North Pillar -->
              <ellipse cx="378" cy="122" rx="46" ry="26" fill="#2f4363" stroke="#7dd3fc" stroke-width="1.2" stroke-dasharray="3 2"/>
              <text x="342" y="90" fill="#cbd5e1" font-size="11" font-weight="600">Pilar Alto</text>

              <!-- Gorge between West ridge and North Peak -->
              <path d="M 505 112 C 522 165, 515 215, 535 255" fill="none" stroke="#0a0e16" stroke-width="16" stroke-linecap="round" opacity="0.7"/>
              <text x="515" y="102" fill="#38bdf8" font-size="11" font-weight="700">Planeador →</text>

              <!-- High North Peak -->
              <path d="M 565 112 C 610 86, 688 98, 708 152 C 722 192, 684 242, 632 238 C 585 234, 548 168, 565 112 Z" fill="#334a6e" stroke="#93c5fd" stroke-width="1.6"/>
              <text x="588" y="88" fill="#e2e8f0" font-size="11" font-weight="700">Pico Norte (7-8-9)</text>

              <!-- Lower Wooden Camp -->
              <rect x="505" y="348" width="84" height="44" rx="8" fill="#3b2f26" stroke="#d97706" stroke-width="1.4"/>
              <text x="503" y="408" fill="#fcd34d" font-size="11" font-weight="600">Campamento Madera</text>

              <!-- Pine Trees symbols -->
              <g fill="#1d4d4f" stroke="#2dd4bf" stroke-width="0.7" opacity="0.8">
                <polygon points="258,155 250,172 266,172"/>
                <polygon points="298,150 290,167 306,167"/>
                <polygon points="310,188 302,205 318,205"/>
                <polygon points="445,172 437,189 453,189"/>
                <polygon points="155,348 147,365 163,365"/>
              </g>

              <!-- Aether Vent swirl -->
              <circle cx="628" cy="246" r="11" fill="rgba(56,189,248,0.2)" stroke="#38bdf8" stroke-width="1.8"/>
              <text x="644" y="250" fill="#38bdf8" font-size="11" font-weight="700">Respiradero</text>

              <!-- Running Route Path (Amber: Spawn -> 1 -> 2 -> 3 -> 4 -> 5 -> 6) -->
              <path d="M 332 436 Q 260 434 205 405 Q 152 372 135 318 Q 145 268 185 235 Q 230 198 280 175 Q 332 142 375 120 Q 430 128 470 155" fill="none" stroke="#f0a24a" stroke-width="3.2" stroke-dasharray="8 5" marker-end="url(#arrAmb)"/>

              <!-- Glider Arc (Cyan: 6 -> 7) -->
              <path d="M 484 150 Q 542 104 590 118" fill="none" stroke="#38bdf8" stroke-width="3.2" stroke-dasharray="6 4" marker-end="url(#arrCyn)"/>

              <!-- Peak cluster (Amber: 7 -> 8 -> 9) -->
              <path d="M 605 118 L 668 148 L 642 210" fill="none" stroke="#f0a24a" stroke-width="2.8" stroke-dasharray="6 4"/>

              <!-- Aether Vent + Glide (Cyan: 9 -> Vent -> 10) -->
              <path d="M 638 222 Q 618 292 558 354" fill="none" stroke="#38bdf8" stroke-width="3.2" stroke-dasharray="6 4" marker-end="url(#arrCyn)"/>

              <!-- Reset Loop faint -->
              <path d="M 530 374 Q 445 432 355 436" fill="none" stroke="#64748b" stroke-width="1.6" stroke-dasharray="4 6"/>
              <text x="405" y="424" fill="#94a3b8" font-size="10">Reiniciar isla tras #10 (o #5)</text>

              <!-- Start Spawn Pad -->
              <g>
                <circle cx="332" cy="436" r="14" fill="#14532d" stroke="#3ecf8e" stroke-width="2.5"/>
                <text x="332" y="440" text-anchor="middle" fill="#ecf0f7" font-size="11" font-weight="800">★</text>
                <text x="332" y="463" text-anchor="middle" fill="#3ecf8e" font-size="11" font-weight="700">INICIO (Aparición)</text>
              </g>

              <!-- Compass Rose (Top-Left) -->
              <g transform="translate(46,48)">
                <circle cx="0" cy="0" r="24" fill="#0f131b" stroke="#2d374c" stroke-width="1.5"/>
                <polygon points="0,-16 4,-2 0,-5 -4,-2" fill="#f0a24a"/>
                <polygon points="0,16 4,2 0,5 -4,2" fill="#64748b"/>
                <text x="0" y="-27" text-anchor="middle" fill="#f0a24a" font-size="10" font-weight="800">N</text>
                <text x="0" y="34" text-anchor="middle" fill="#94a3b8" font-size="9">S</text>
                <text x="-31" y="3" text-anchor="middle" fill="#94a3b8" font-size="9">O</text>
                <text x="31" y="3" text-anchor="middle" fill="#94a3b8" font-size="9">E</text>
              </g>

              <!-- Legend (Bottom-Left) -->
              <g transform="translate(14,432)">
                <rect width="225" height="54" rx="8" fill="#0f131b" stroke="#2d374c" opacity="0.92"/>
                <line x1="12" y1="18" x2="36" y2="18" stroke="#f0a24a" stroke-width="3" stroke-dasharray="6 3"/>
                <text x="44" y="22" fill="#ecf0f7" font-size="11">Ruta a pie / esprint</text>
                <line x1="12" y1="38" x2="36" y2="38" stroke="#38bdf8" stroke-width="3" stroke-dasharray="6 3"/>
                <text x="44" y="42" fill="#ecf0f7" font-size="11">Planeador / Respiradero de Éter</text>
              </g>

              <!-- Interactive Numbered Chest Pins -->
              ${{CHEST_NODES.map(n => {{
                const isAct = n.id === state.chestStep;
                return `
                  <g class="chest-pin" onclick="setChestStep(${{n.id}})" transform="translate(${{n.x}},${{n.y}})">
                    ${{isAct ? `<circle r="21" fill="rgba(240,162,74,0.28)" stroke="#f0a24a" stroke-width="2"/>` : ''}}
                    <circle class="pin-bg" r="14" fill="${{isAct ? '#f0a24a' : '#1b2230'}}" stroke="#f0a24a" stroke-width="2.2"/>
                    <text y="4.5" text-anchor="middle" fill="${{isAct ? '#161108' : '#fef3c7'}}" font-size="12" font-weight="800">${{n.id}}</text>
                  </g>
                `;
              }}).join('')}}
            </svg>
          </div>

          <div style="display:grid;gap:8px">
            <div class="card" style="background:var(--bg2);border-color:rgba(240,162,74,0.45)">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:4px">
                <b style="color:var(--acc);font-size:15px">Cofre #${{activeNode.id}} · ${{esc(activeNode.title)}}</b>
                <span class="badge">${{esc(activeNode.mode)}}</span>
              </div>
              <p style="margin:0;font-size:13px;color:var(--ink)">${{esc(activeNode.desc)}}</p>
            </div>

            <div style="display:grid;gap:5px;max-height:310px;overflow-y:auto;padding-right:4px">
              ${{CHEST_NODES.map(n => `
                <button class="chest-step-btn ${{n.id===state.chestStep?'active':''}}" onclick="setChestStep(${{n.id}})">
                  <span class="step-num">${{n.id}}</span>
                  <div>
                    <b>${{esc(n.title)}}</b><br>
                    <span style="font-size:11px;color:var(--mut)">${{esc(n.mode)}}</span>
                  </div>
                </button>
              `).join('')}}
            </div>
          </div>
        </div>
      </div>

      <div class="two-col">
        <div class="card">
          <h3 style="margin:0 0 8px">🏃 Build de Velocidad Máxima para Cofres (100 % legal en 1.12.0 y 1.14.6)</h3>
          <p style="font-size:13px;color:var(--mut);margin:0 0 8px">Suma hasta <b>+119,75 % velocidad de movimiento</b> enfundado + <b>doble salto con plataforma aérea de Fenroar</b> para subir acantilados en 1 segundo.</p>
          <div class="chips">
            <span class="chip full">Rápido 6/6 (+30% enfundado)</span>
            <span class="chip full">Gracia 6/6 (+20% esprint)</span>
            <span class="chip full">Paso ligero 6/6 (+35% esquiva)</span>
            <span class="chip full">Fervor 6/6 (+24,7% Shrike)</span>
            <span class="chip part">Velocista 3/6 (+10% perm.)</span>
            <span class="chip part">Afinación aethérica 3/6</span>
          </div>
          <div class="gear-row">
            <b>Arma:</b> Flores Mortales (Agarus) + <b>Cardos de Fenroar</b> (doble salto aéreo)<br>
            <b>Omnicélula / Farol:</b> Tempestad + <b>Fervor de Shrike</b><br>
            <b>Armadura:</b> Yelmo de ala invernal · Cronocoraza · Agarre electrificante · Grebas de plumón
          </div>
          <a class="btn-open" href="https://dauntless-builder.com/reforged/b/dN4f3WohLMm0m0uXwGOO4TRG4yIqVr5U3dAKTHgH2lyEBYeTe8NQPK4DXY" target="_blank" rel="noopener">Abrir build de cofres en Dauntless Builder ↗</a>
        </div>

        <div class="card">
          <h3 style="margin:0 0 8px">⚡ Consejos clave para quemar llaves rápido</h3>
          <ul style="margin:0;padding-left:18px;display:grid;gap:6px;font-size:13px">
            <li><b>Entra en Caza Privada:</b> así garantizas que los 10 cofres estén intactos y ningún otro jugador los haya abierto antes.</li>
            <li><b>Sube el volumen de efectos:</b> los cofres de patrulla emiten un <b>zumbido agudo direccional</b> cuando te acercas; te guía aunque estén detrás de rocas o niebla.</li>
            <li><b>Dos modos de ciclo:</b> haz la <b>vuelta completa de 10 cofres (~75–90 s)</b> o el <b>ciclo express de los 5 primeros cofres (~40 s)</b> y vuelve a entrar a Puesto Boreal para reiniciar la instancia.</li>
            <li><b>Esquiva cada 10 s y enfunda el arma:</b> mantienes <i>Paso ligero (+35 %)</i> + <i>Rápido (+30 %)</i> + <i>Gracia (+20 %)</i> + <i>Fervor de Shrike (+24,7 %)</i> casi sin frenar.</li>
          </ul>
        </div>
      </div>
    `;
  }}
  return html;
}}

function render() {{
  const app = document.getElementById('app');
  if (state.tab === 'tier') app.innerHTML = renderTier();
  else if (state.tab === 'elem') app.innerHTML = renderElem();
  else if (state.tab === 'omni') app.innerHTML = renderOmni();
  else if (state.tab === 'safe') app.innerHTML = renderSafe();
  else if (state.tab === 'guides') app.innerHTML = renderGuides();
  else if (state.tab === 'cmp') app.innerHTML = renderCompare();
  else if (state.tab === 'audit') app.innerHTML = renderAudit();
}}

window.setTonics = mode => {{ state.tonics = mode; render(); }};
window.setElem = el => {{ state.elem = el; render(); }};
window.setGuide = g => {{ state.guide = g; render(); }};
window.setChestStep = id => {{ state.chestStep = id; render(); }};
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
