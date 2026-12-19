import json, os, itertools, math
from collections import Counter, defaultdict
from pathlib import Path
from sqids import Sqids

ROOT = Path(__file__).resolve().parent.parent
BASE = str(ROOT / 'data' / 'db')
OUT_JSON = str(ROOT / 'data' / 'optimized_data.json')

sq = Sqids(alphabet='h1tiFLYU5eO6rSEfg_JdlVHvMz0NToujK9-ncwXp7P24axkRWsAG3bBImyD8CZQq')

WEAPONS = json.load(open(f'{BASE}/weapons.json', encoding='utf-8'))
ARMOURS = json.load(open(f'{BASE}/armours.json', encoding='utf-8'))
PERKS = json.load(open(f'{BASE}/perks.json', encoding='utf-8'))
CELLS = json.load(open(f'{BASE}/cells.json', encoding='utf-8'))
PARTS = json.load(open(f'{BASE}/parts.json', encoding='utf-8'))
LANTERNS = json.load(open(f'{BASE}/lanterns.json', encoding='utf-8'))
OMNICELLS = json.load(open(f'{BASE}/omnicells.json', encoding='utf-8'))

PERK_BY_EN = {v['name']['en']: int(k) for k, v in PERKS.items()}
PERK_INFO = {int(k): {'en': v['name']['en'], 'es': v['name'].get('es', v['name']['en']), 'type': v['type']} for k, v in PERKS.items()}

CELL3_BY_PERK = {}
for k, v in CELLS.items():
    if v['value'] == 3:
        CELL3_BY_PERK[v['perk']] = (int(k), v['slot'])

AV_112 = {
    "Acidic", "Adrenaline", "Aegis", "Aetherborne", "Aetherhunter", "Aetheric Attunement",
    "Aetheric Evasion", "Agility", "Assassin's Frenzy", "Assassin's Vigour", "Barbed",
    "Berserker", "Bladestorm", "Bloodless", "Cascade", "Catalyst", "Conditioning",
    "Conduit", "Cunning", "Deconstruction", "Endurance", "Energized", "Engineer",
    "Evasion", "Evasive Fury", "Fireproof", "Fleet Footed", "Fortress", "Galvanized",
    "Grace", "Guardian", "Insulated", "Invigorated", "Knockout King", "Lucent", "Medic",
    "Mender", "Merciless", "Molten", "Nimble", "Nine Lives", "Omnisurge", "Overpower",
    "Pacifier", "Parasitic", "Predator", "Pulse", "Rage", "Ragehunter", "Relentless",
    "Rushdown", "Savagery", "Sharpened", "Shellshock Resist", "Sprinter", "Strategist",
    "Stunning Vigour", "Sturdy", "Swift", "Tactician", "Tenacious", "Tough", "Vampiric",
    "Warmth", "Weighted Strikes", "Zeal"
}

EXCLUDED_WEAPONS_112 = {"Silver Sword", "The Silver Sword", "Golden Claws", "The Golden Claws"}

# Dynamic Special + Mod options per weapon (verified from parts.json!)
WEAPON_PART_OPTS = {
    'war_pike': [
        {'id': 'wellspring', 'parts': [5, 8, 0], 'es': ['Manantial salvaje (+30% prob. crít.)', 'Cabeza de lanza de verdugo (+40% daño)'], 'mult': 1.0, 'raw': 0.28, 'cc': 0.165, 'ms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0},
        {'id': 'leap', 'parts': [7, 8, 0], 'es': ['Salto imprudente (1500 daño)', 'Cabeza de lanza de verdugo (+40% daño)'], 'mult': 1.12, 'raw': 0.28, 'cc': 0.0, 'ms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0},
    ],
    'chain_blades': [
        {'id': 'hurricane', 'parts': [5, 1, 0], 'es': ['Danza del segador', 'Hojas de huracán'], 'mult': 1.20, 'raw': 0.0, 'cc': 0.0, 'ms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0},
    ],
    'aether_strikers': [
        {'id': 'cyclonic', 'parts': [1, 2, 0], 'es': ['Rayo adamante (1800 daño)', 'Placa de golpe ciclónica (+15% daño)'], 'mult': 1.18, 'raw': 0.0, 'cc': 0.0, 'ms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0},
        {'id': 'inertial', 'parts': [1, 5, 0], 'es': ['Rayo adamante (1800 daño)', 'Guardamanos de Inercia (+15% vel. mov.)'], 'mult': 1.08, 'raw': 0.0, 'cc': 0.0, 'ms': 0.135, 'as': 0.0, 'tonic_bonus': 0.0},
    ],
    'hammer': [
        {'id': 'antique', 'parts': [5, 6, 0], 'es': ['Rompetierras poderoso', 'Cargador antiguo (+300% bono éter)'], 'mult': 1.0, 'raw': 0.45, 'cc': 0.0, 'ms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0},
    ],
    'axe': [
        {'id': 'overcharged', 'parts': [5, 2, 0], 'es': ['Embate siniestro', 'Cilindro sobrecargado (4× Determinación)'], 'mult': 1.05, 'raw': 0.48, 'cc': 0.0, 'ms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0},
        {'id': 'railsplitter', 'parts': [5, 6, 0], 'es': ['Embate siniestro', 'Cantimplora de leñador (+50% tónicos)'], 'mult': 1.05, 'raw': 0.34, 'cc': 0.0, 'ms': 0.0, 'as': 0.0, 'tonic_bonus': 0.50},
    ],
    'sword': [
        {'id': 'dynamic', 'parts': [7, 9, 0], 'es': ['Sobrecarga vengadora (+20% AS)', 'Núcleo de hoja dinámico (+30% Valor)'], 'mult': 1.18, 'raw': 0.0, 'cc': 0.0, 'ms': 0.0, 'as': 0.12, 'tonic_bonus': 0.0},
        {'id': 'keen_edge', 'parts': [7, 10, 0], 'es': ['Sobrecarga vengadora (+20% AS)', 'Filo afilado (+25% vel. mov. 10 s)'], 'mult': 1.10, 'raw': 0.0, 'cc': 0.0, 'ms': 0.21, 'as': 0.12, 'tonic_bonus': 0.0},
    ],
    'ostian_repeaters': [
        {'id': 'tactician', 'parts': [7, 9, 25], 'es': ['Cámara de tirador (+60% daño)', 'Empuñadura de capitán (+15% AS)', 'Cargador táctico (-4 s CD)'], 'mult': 1.32, 'raw': 0.0, 'cc': 0.0, 'ms': 0.0, 'as': 0.12, 'tonic_bonus': 0.0},
        {'id': 'lucky', 'parts': [7, 9, 14], 'es': ['Cámara de tirador (+60% daño)', 'Empuñadura de capitán (+15% AS)', 'Cargador afortunado (+11% prob. crít.)'], 'mult': 1.24, 'raw': 0.0, 'cc': 0.11, 'ms': 0.0, 'as': 0.095, 'tonic_bonus': 0.0},
    ]
}

WEAPON_PROFILES = {
    'war_pike': {'es': 'Pica de Guerra', 'short': 'Pica', 'dmg_type': 'Perforación (Herida 1.33×) + Corte (1.50×)', 'can_wound': True, 'base_dps': 520, 'hit_rate': 'fast', 'berserker_up': 0.95, 'stagger_up': 0.35, 'adren_stam': 70, 'recycle_up': 0.72, 'wound_up': 0.55, 'aether_rush_up': 0.80, 'pulse_nuke_bonus': 1.02, 'energized_val': 0.04},
    'chain_blades': {'es': 'Cuchillas', 'short': 'Cuchillas', 'dmg_type': 'Corte (1.50×) + Perforación en pesados (Herida 1.33×)', 'can_wound': True, 'base_dps': 510, 'hit_rate': 'fast', 'berserker_up': 0.96, 'stagger_up': 0.30, 'adren_stam': 75, 'recycle_up': 0.45, 'wound_up': 0.45, 'aether_rush_up': 0.70, 'pulse_nuke_bonus': 1.04, 'energized_val': 0.03},
    'aether_strikers': {'es': 'Golpeadores de Éter', 'short': 'A-Strikers', 'dmg_type': 'Aplastamiento (Aturdimiento 1.33×) · Sin Herida', 'can_wound': False, 'base_dps': 545, 'hit_rate': 'fast', 'berserker_up': 0.96, 'stagger_up': 0.48, 'adren_stam': 55, 'recycle_up': 0.74, 'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.08, 'energized_val': 0.02},
    'hammer': {'es': 'Martillo', 'short': 'Martillo', 'dmg_type': 'Aplastamiento (Aturdimiento 1.33×) · Sin Herida', 'can_wound': False, 'base_dps': 535, 'hit_rate': 'slow', 'berserker_up': 0.75, 'stagger_up': 0.52, 'adren_stam': 55, 'recycle_up': 0.38, 'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.06, 'energized_val': 0.0},
    'axe': {'es': 'Hacha', 'short': 'Hacha', 'dmg_type': 'Corte (1.50× partes) · Sin Herida', 'can_wound': False, 'base_dps': 515, 'hit_rate': 'slow', 'berserker_up': 0.58, 'stagger_up': 0.42, 'adren_stam': 82, 'recycle_up': 0.42, 'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.11, 'energized_val': 0.05},
    'sword': {'es': 'Espada', 'short': 'Espada', 'dmg_type': 'Corte (1.50× partes) · Sin Herida', 'can_wound': False, 'base_dps': 525, 'hit_rate': 'fast', 'berserker_up': 0.92, 'stagger_up': 0.36, 'adren_stam': 72, 'recycle_up': 0.68, 'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.03, 'energized_val': 0.09},
    'ostian_repeaters': {'es': 'Repetidoras Ostianas', 'short': 'Repetidoras', 'dmg_type': 'Disparo (Precisión pura · 0 Herida · 0 Aturdimiento)', 'can_wound': False, 'base_dps': 530, 'hit_rate': 'fast', 'berserker_up': 0.98, 'stagger_up': 0.18, 'adren_stam': 10, 'recycle_up': 0.92, 'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.01, 'energized_val': 0.0},
}

LANTERN_META = {
    6: {'en': "Shrike's Zeal", 'es': 'Fervor de Shrike', 'as': 0.15, 'ms': 0.15, 'dur': 10, 'dmg': 0, 'shield': 0, 'role': 'Velocidad de ataque y movimiento (+15% AS / +15% MS)'},
    7: {'en': "Skarn's Defiance", 'es': 'Rebeldía de Skarn', 'as': 0.0, 'ms': 0.0, 'dur': 10, 'dmg': 2500, 'shield': 300, 'max_shield': 600, 'role': 'Escudos (300–600) + 2500 daño Terra · ideal Bastión/Revenant'},
    1: {'en': "Drask's Eye", 'es': 'Ojo de Drask', 'as': 0.0, 'ms': 0.0, 'dur': 1, 'dmg': 2400, 'shield': 0, 'role': 'Rayo instantáneo multi-impacto (~2400 daño eléctrico + proc)'},
    4: {'en': "Pangar's Shine", 'es': 'Brillo de Pangar', 'as': 0.0, 'ms': 0.0, 'dur': 10, 'dmg': 2500, 'shield': 0, 'role': 'Área gélida (2500 daño + ralentización)'},
    2: {'en': "Embermane's Rapture", 'es': 'Bravura de Embermane', 'as': 0.0, 'ms': 0.0, 'dur': 4, 'dmg': 2275, 'shield': 0, 'role': 'Bola de fuego (3250 tras 4 s; ~70% acierto real si el behemoth se mueve)'},
    3: {'en': "Koshai's Bloom", 'es': 'Florecimiento de Koshai', 'as': 0.0, 'ms': 0.0, 'dur': 10, 'dmg': 2250, 'shield': 0, 'role': 'Desplazamiento + 15% robo de vida (bloqueado durante Revenant)'},
    8: {'en': "Broadsides Lantern", 'es': 'Farol de andanada', 'as': 0.0, 'ms': 0.0, 'dur': 1, 'dmg': 2750, 'shield': 0, 'role': 'Bomba (2750 daño tras 1 s) + Interrupción'},
}

OMNICELL_META = {
    5: {'en': 'Revenant', 'es': 'Aparición (Revenant)'},
    2: {'en': 'Discipline', 'es': 'Disciplina'},
    4: {'en': 'Tempest', 'es': 'Tempestad'},
    1: {'en': 'Bastion', 'es': 'Bastión'},
    6: {'en': 'Artificer', 'es': 'Artificiero'},
    3: {'en': 'Iceborne', 'es': 'Glacial (Iceborne)'},
}

# Element counter map: Behemoth element -> Weapon element that gets +80 Power (~+12% real damage!)
ELEMENT_COUNTERS = {
    'blaze': {'es': 'Behemoth Ígneo', 'use_el': 'frost', 'use_es': 'Arma Gélida (Urska)'},
    'frost': {'es': 'Behemoth Gélido', 'use_el': 'blaze', 'use_es': 'Arma Ígnea (Torgadoro)'},
    'shock': {'es': 'Behemoth Eléctrico', 'use_el': 'terra', 'use_es': 'Arma Terra (Agarus)'},
    'terra': {'es': 'Behemoth Terra', 'use_el': 'shock', 'use_es': 'Arma Eléctrica (Malkarion)'},
    'radiant': {'es': 'Behemoth Radiante', 'use_el': 'umbral', 'use_es': 'Arma Umbría (Thrax)'},
    'umbral': {'es': 'Behemoth Umbrío', 'use_el': 'radiant', 'use_es': 'Arma Radiante (Cronóvoro)'},
}

BOND_UE_DESC = {
    'shrowd': {'tier': 'S', 'el': 'Umbrío', 'perk': 'Astucia +3', 'ue': '+50 % daño por debajo del 20 % de vida', 'verdict': 'Techo #1 en 1.14.6 con Fuego +6 (~88 % uptime). Baja a Tier B en 1.12.0 sin Fuego.'},
    'rezakiri': {'tier': 'S', 'el': 'Radiante', 'perk': 'Astucia +3', 'ue': '12 % probabilidad de golpe doble (×1,12 multiplicativo real)', 'verdict': 'Top #1–#2 universal en 1.12.0 y 1.14.6 (escala con todo tu daño bruto y crítico).'},
    'riftstalker': {'tier': 'S', 'el': 'Umbrío', 'perk': 'Frenesí asesino +3', 'ue': 'Orbes de sombra (+2,25 % daño c/u; se duplica con ≥5 orbes → +22–31 %)', 'verdict': 'Top #1–#2 en armas rápidas; además ahorra ranura de Frenesí asesino +3.'},
    'silver_sword': {'tier': 'S', 'el': 'Gélido (Evento 1.12.x)', 'perk': 'Guardián +3 y Galvanizada +3', 'ue': '+50 % Escudos, +30 % Curación, +300 Vida máx. + Duendes gélidos (+60 daño)', 'verdict': 'Solo Espada (1.14.6). BIS absoluto para Espada con Bastión + Galvanizada (39 pts totales).'},
    'frostwulf': {'tier': 'S', 'el': 'Gélido', 'perk': 'Galvanizada +3', 'ue': 'Géiser tras farol (70 daño) + 125 escudos acumulables (máx. 600)', 'verdict': 'Tier S en Bastión + Galvanizada (todas las armas); Tier B en otras omnicélulas.'},
    'sahvyt': {'tier': 'A', 'el': 'Eléctrico', 'perk': 'Pulso +3', 'ue': 'Proyectil bumerán de 325 daño eléctrico multi-impacto (esquivar reduce CD)', 'verdict': 'Muy sólido con Pulso +3; mejor vínculo Eléctrico contra Behemoths Terra.'},
    'hellion': {'tier': 'A', 'el': 'Ígneo', 'perk': 'Dominación +3', 'ue': 'Cada 5.º–15.º golpe inflige +225 daño plano + gran daño ígneo', 'verdict': 'Mejor vínculo Ígneo contra Behemoths Gélidos en armas rápidas.'},
    'drask': {'tier': 'A', 'el': 'Eléctrico', 'perk': 'Afinación / Evasión aethérica +3', 'ue': '+30 % daño a Cabezas (Hacha/Martillo) o Colas (Espada/Cuchillas)', 'verdict': 'Tier A en Hacha/Martillo golpeando cabeza (>65 %); Tier C en otras armas.'},
    'alyra': {'tier': 'A', 'el': 'Radiante', 'perk': 'Afinación aethérica +3', 'ue': 'Al usar farol: Glifo rojo (1500 daño radiante) o azul (150 escudos, máx. 600)', 'verdict': 'Versátil (daño o escudos), cede ante Rezakiri (×1,12) y Frostwülf.'},
    'pangar': {'tier': 'B', 'el': 'Gélido', 'perk': 'Noqueador / Golpes pesados +3', 'ue': 'Marca gélida cada 90 s: 2500 daño (3750 al detonarla)', 'verdict': 'Buen burst en peleas cortas; bajo DPS sostenido.'},
    'phaelanx': {'tier': 'B', 'el': 'Ígneo', 'perk': 'Evasión aethérica +3', 'ue': 'Carga hasta 4 misiles (175→700 c/u) al golpear y los dispara al esquivar (45 s CD)', 'verdict': 'Burst decente (~1750/45 s), superado por Hellion en Ígneo.'},
    'valomyr': {'tier': 'B', 'el': 'Radiante', 'perk': 'Cazadora de aether +3', 'ue': 'Carga periódica de +700 daño radiante (más rápida a vida alta)', 'verdict': 'Decente a vida llena (Glacial/Tenaz), incompatible con Fuego/Revenant.'},
    'skarn': {'tier': 'B', 'el': 'Terra', 'perk': 'Noqueador / Golpes pesados +3', 'ue': 'Al usar farol: +250 escudos acumulables (máx. 600)', 'verdict': 'Mejor opción de escudos Terra (útil contra Behemoths Eléctricos con Bastión).'},
    'kharabak': {'tier': 'B', 'el': 'Terra', 'perk': 'Tormenta de espadas / Deconstrucción +3', 'ue': 'Hojas giratorias Terra (75 daño) que aceleran y explotan', 'verdict': 'Mejor opción Terra de daño directo contra Behemoths Eléctricos.'},
    'embermane': {'tier': 'C', 'el': 'Ígneo', 'perk': 'Furia Evasiva +3', 'ue': 'Cada 3.º–9.º golpe inflige +250 % daño a partes / +150 % aturdimiento / +300 herida', 'verdict': 'Furia Evasiva +3 es útil, pero su UE no añade daño de núcleo.'},
    'stormclaw': {'tier': 'C', 'el': 'Eléctrico', 'perk': 'Energizada / Afinación aethérica +3', 'ue': 'Tras esquivar: +100 % carga de medidor / recarga potenciada / munición', 'verdict': 'Utilidad pura, sin daño directo.'},
    'boreus': {'tier': 'C', 'el': 'Gélido', 'perk': 'Acondicionamiento +3', 'ue': 'Genera Duendes gélidos (+60 daño plano por golpe, máx. 4)', 'verdict': 'Daño plano modesto y Acondicionamiento +3 no aporta DPS.'},
    'golden_claws': {'tier': 'C', 'el': 'Radiante (Evento 1.13.x)', 'perk': 'Tormenta de espadas +3 y Ágil +3', 'ue': '+30 % daño a partes, -200 vida máx., +150 % daño a partes tras esquivar', 'verdict': 'Solo Golpeadores (1.14.6). Farmeo de partes, no sube daño de núcleo.'},
    'fenroar': {'tier': 'C', 'el': 'Terra', 'perk': 'Parasitaria +3', 'ue': 'Plataforma aérea al saltar (250 daño Terra + interrupción)', 'verdict': 'Utilidad y Parasitaria +3, sin escalado de DPS.'},
    'skraev': {'tier': 'C', 'el': 'Gélido', 'perk': 'Ágil +3', 'ue': 'Al esquivar deja 3 minas de hielo de 300 daño (30 s CD)', 'verdict': 'Daño bajo (~30 DPS) y ventaja defensiva.'},
    'koshai': {'tier': 'D', 'el': 'Terra', 'perk': 'Afilado +3', 'ue': 'Tras 4 s sin atacar, siguientes 2–4 golpes infligen +50 % daño', 'verdict': 'Solo memes de un golpe con Hacha; pésimo en DPS sostenido.'},
    'charrogg': {'tier': 'D', 'el': 'Ígneo', 'perk': 'Cazadora de aether +3', 'ue': 'Tras gastar 50–150 de resistencia, cono de fuego (+200 daño ígneo)', 'verdict': 'Daño plano muy bajo frente a Hellion.'},
    'nayzaga': {'tier': 'D', 'el': 'Eléctrico', 'perk': 'Espinoso / Crueldad +3', 'ue': 'Curación al romper parte / aturdir / herir (0 daño directo)', 'verdict': 'Solo supervivencia; sin aporte ofensivo en UE.'},
}

BOND_TAG_BY_ID = {}
for wid, w in WEAPONS.items():
    if w.get('bond') == 'legendary' or w.get('exotic'): continue
    effs = w.get('effects', [])
    parts_txt = []
    if effs:
        for e in effs[-1].get('effects', []):
            d = e.get('description', {}).get('en', '')
            vals = {x['name']: x['value'] for x in e.get('values', [])} if isinstance(e.get('values'), list) else {}
            try: d = d.format(**vals)
            except: pass
            parts_txt.append(d)
    ul = ' '.join(parts_txt).lower()
    wn = w['name']['en'].lower()
    if 'silver sword' in wn: BOND_TAG_BY_ID[int(wid)] = 'silver_sword'
    elif 'golden claws' in wn: BOND_TAG_BY_ID[int(wid)] = 'golden_claws'
    elif 'under 20% health' in ul or 'under 20%' in ul: BOND_TAG_BY_ID[int(wid)] = 'shrowd'
    elif 'shadow orb' in ul: BOND_TAG_BY_ID[int(wid)] = 'riftstalker'
    elif 'hit twice' in ul: BOND_TAG_BY_ID[int(wid)] = 'rezakiri'
    elif 'major blaze' in ul or ('blaze damage' in ul and 'hit in a row' in ul): BOND_TAG_BY_ID[int(wid)] = 'hellion'
    elif 'boomerang' in ul or 'sahvyt' in wn: BOND_TAG_BY_ID[int(wid)] = 'sahvyt'
    elif 'geyser' in ul: BOND_TAG_BY_ID[int(wid)] = 'frostwulf'
    elif 'whirling blades' in ul: BOND_TAG_BY_ID[int(wid)] = 'kharabak'
    elif '250 health shield' in ul or 'skarn' in wn: BOND_TAG_BY_ID[int(wid)] = 'skarn'
    elif 'behemoth heads' in ul or 'behemoth tails' in ul: BOND_TAG_BY_ID[int(wid)] = 'drask'
    elif 'glyph' in ul: BOND_TAG_BY_ID[int(wid)] = 'alyra'
    elif '700 bonus radiant' in ul: BOND_TAG_BY_ID[int(wid)] = 'valomyr'
    elif 'frost brand' in ul: BOND_TAG_BY_ID[int(wid)] = 'pangar'
    elif 'homing missile' in ul: BOND_TAG_BY_ID[int(wid)] = 'phaelanx'
    elif 'frost sprites' in ul: BOND_TAG_BY_ID[int(wid)] = 'boreus'
    elif 'not dealing damage for 4' in ul: BOND_TAG_BY_ID[int(wid)] = 'koshai'
    elif 'cone of flame' in ul: BOND_TAG_BY_ID[int(wid)] = 'charrogg'
    elif 'part damage' in ul or 'stagger damage' in ul or 'wound damage' in ul: BOND_TAG_BY_ID[int(wid)] = 'embermane'
    elif 'ice mines' in ul: BOND_TAG_BY_ID[int(wid)] = 'skraev'
    elif 'bonus meter' in ul or 'mantra timeout' in ul or 'reload 3 aethercharged' in ul or 'empowered reload' in ul: BOND_TAG_BY_ID[int(wid)] = 'stormclaw'
    elif 'heal for' in ul or 'lifesteal vs wounded' in ul: BOND_TAG_BY_ID[int(wid)] = 'nayzaga'
    elif 'platform of stone' in ul: BOND_TAG_BY_ID[int(wid)] = 'fenroar'
    else: BOND_TAG_BY_ID[int(wid)] = w.get('element') or 'other'

def evaluate_build(wtype, perks_dict, omni_id, lantern_id, version='1.14.6', tonics=False, bond_tag='sahvyt', part_opt=None):
    wp = WEAPON_PROFILES[wtype]
    if part_opt is None:
        part_opt = WEAPON_PART_OPTS[wtype][0]
    p = lambda name: perks_dict.get(name, 0)

    # 1. Shields (including Conservation & Silver Sword +50%!)
    shields = 0
    shield_mult = 1.0 + (0.15 if omni_id == 1 else 0.0) + (0.50 if bond_tag == 'silver_sword' else 0.0)
    if omni_id == 1: shields += 500 * shield_mult
    if lantern_id == 7: shields += 450 * shield_mult
    if bond_tag in ('frostwulf', 'skarn', 'alyra'): shields += 350 * shield_mult
    if p('Conservation') >= 3:
        # Losing bonus MS grants 40/100 shields per 5% MS lost every 2s -> strong sustained shield gen with MS sources!
        shields += (280 if p('Conservation') == 3 else 520) * shield_mult

    # 2. Lantern uptime
    lantern_cd = 18.0
    tonic_eff = 1.0 + (0.60 if p('Catalyst') >= 6 else (0.30 if p('Catalyst') >= 3 else 0.0)) + (part_opt['tonic_bonus'] if tonics else 0.0)
    if tonics:
        aether_mult = 1.0 + 1.0 * tonic_eff
        lantern_cd = lantern_cd / (0.65 + 0.35 * aether_mult)
    if p('Aetheric Attunement') == 3: lantern_cd /= 1.15
    elif p('Aetheric Attunement') >= 6: lantern_cd /= 1.35
    if p('Omnisurge') >= 6: lantern_cd *= 0.72
    lantern_up = min(1.0, LANTERN_META[lantern_id]['dur'] / lantern_cd) if LANTERN_META[lantern_id]['dur'] > 1 else 1.0
    zeal_mult = 1.65 if p('Zeal') >= 6 else (1.35 if p('Zeal') >= 3 else 1.0)

    # 3. Wound & Aether Rush
    can_wound = wp['can_wound'] or (p('Acidic') >= 3)
    wound_up = wp['wound_up'] if wp['can_wound'] else (0.30 if p('Acidic') >= 3 else 0.0)
    ar_up = wp['aether_rush_up'] if wp['can_wound'] else (0.45 if p('Acidic') >= 3 else 0.0)
    relentless_mult = 2.0 if p('Relentless') >= 6 else 1.0
    if p('Relentless') >= 3 and ar_up > 0:
        ar_up = min(0.95, ar_up * 1.25)

    # 4. Drop (Afán) interaction: caps regenerated stamina at 25% of max -> 100% Invigorated uptime & >=75% missing stamina!
    has_drop6 = p('Drop') >= 6
    has_drop3 = p('Drop') >= 3
    invig_up = 1.0 if has_drop6 else (0.85 if has_drop3 else (0.75 if wp['adren_stam'] >= 50 else 0.15))

    # 5. Movement Speed (including dynamic Mod MS like Keen Edge +21%, Inertial Fistguard +13.5%!)
    ms = part_opt['ms']
    if p('Impulse') >= 3: ms += 0.10
    if p('Fire') == 3: ms += 0.15
    elif p('Fire') >= 6: ms += 0.30
    if p('Molten') == 3: ms += 0.10 * 0.74
    elif p('Molten') >= 6: ms += 0.10
    if p('Fleet Footed') == 3: ms += 0.20 * 0.85
    elif p('Fleet Footed') >= 6: ms += 0.35 * 0.85
    if p('Invigorated') == 3: ms += 0.20 * invig_up
    elif p('Invigorated') >= 6: ms += 0.50 * invig_up
    if p('Sprinter') == 3: ms += 0.10
    elif p('Sprinter') >= 6: ms += 0.175
    if lantern_id == 6: ms += 0.15 * zeal_mult * lantern_up
    if ar_up > 0: ms += 0.15 * relentless_mult * ar_up
    if omni_id == 4: ms += 0.105

    # 6. Attack Speed (Additive, HARD-CAPPED at +50%!)
    raw_as = part_opt['as']
    if omni_id == 4: raw_as += 0.10
    if p('Evasive Fury') == 3: raw_as += 0.08 * 0.90
    elif p('Evasive Fury') >= 6: raw_as += 0.15 * 0.90
    if p("Assassin's Frenzy") == 3: raw_as += 0.15 * 0.82
    elif p("Assassin's Frenzy") >= 6: raw_as += 0.15 * 0.94
    if p('Reuse') == 3: raw_as += 0.13 * 0.90
    elif p('Reuse') >= 6: raw_as += 0.19 * 0.92
    if p('Fire') == 3: raw_as += 0.10
    elif p('Fire') >= 6: raw_as += 0.20
    if p('Molten') == 3: raw_as += 0.10 * 0.74
    elif p('Molten') >= 6: raw_as += 0.10
    if p('Conduit') == 3: raw_as += 0.08 * lantern_up
    elif p('Conduit') >= 6: raw_as += 0.15 * lantern_up
    if lantern_id == 6: raw_as += 0.15 * zeal_mult * lantern_up
    if ar_up > 0: raw_as += 0.15 * relentless_mult * ar_up
    if tonics:
        raw_as += 0.15 * tonic_eff
    eff_as = min(0.50, raw_as)
    as_overcap = max(0.0, raw_as - 0.50)
    as_mult = 1.0 + eff_as

    # 7. Raw Damage Multiplier (Additive bucket!)
    raw_dmg = 1.0 + part_opt['raw']
    if p('Predator') == 3: raw_dmg += 0.14 * 0.85
    elif p('Predator') >= 6: raw_dmg += 0.35 * 0.85
    if p('Berserker') == 3: raw_dmg += 0.20 * wp['berserker_up']
    elif p('Berserker') >= 6: raw_dmg += 0.35 * wp['berserker_up']
    if p('Overpower') == 3: raw_dmg += 0.20 * wp['stagger_up']
    elif p('Overpower') >= 6: raw_dmg += 0.40 * wp['stagger_up']
    if p('Recycle') == 3: raw_dmg += 0.30 * wp['recycle_up']
    elif p('Recycle') >= 6: raw_dmg += 0.60 * wp['recycle_up']
    max_stam = 100 + (100 if p('Endurance') >= 6 else (40 if p('Endurance') >= 3 else 0))
    base_miss = max(wp['adren_stam'], 78 if has_drop6 else (45 if has_drop3 else 0))
    miss_stam = base_miss * (max_stam / 100.0)
    if p('Adrenaline') == 3: raw_dmg += 0.015 * (miss_stam / 10.0)
    elif p('Adrenaline') >= 6: raw_dmg += 0.030 * (miss_stam / 10.0)
    if can_wound:
        if p('Savagery') == 3: raw_dmg += 0.40 * wound_up
        elif p('Savagery') >= 6: raw_dmg += 1.00 * wound_up
    if ar_up > 0:
        raw_dmg += 0.15 * relentless_mult * ar_up
    if p('Ragehunter') == 3: raw_dmg += 0.15 * 0.35
    elif p('Ragehunter') >= 6: raw_dmg += 0.40 * 0.35
    if p('Aetherhunter') == 3: raw_dmg += 0.20 * 0.25
    elif p('Aetherhunter') >= 6: raw_dmg += 0.50 * 0.25
    if p('Rage') >= 3: raw_dmg += 0.20 * (0.45 if p('Rage') >= 6 else 0.25)
    max_hp = 1100 + (500 if p('Tough') >= 6 else (150 if p('Tough') >= 3 else 0)) + (100 if omni_id == 3 else 0) + (300 if bond_tag == 'silver_sword' else 0)
    max_hp -= (300 if p('Berserker') >= 6 else (150 if p('Berserker') >= 3 else 0))
    cur_hp = 100 if p('Fire') >= 3 else (max_hp * (0.65 if omni_id == 5 else 0.90))
    if p('Tenacious') == 3: raw_dmg += 0.01 * (cur_hp / 100.0)
    elif p('Tenacious') >= 6: raw_dmg += 0.02 * (cur_hp / 100.0)
    if p('Energized') == 3: raw_dmg += wp['energized_val'] * 0.5
    elif p('Energized') >= 6: raw_dmg += wp['energized_val']
    if tonics:
        raw_dmg += 0.2025 * tonic_eff
    if omni_id == 5: raw_dmg += 0.24 * 0.80
    elif omni_id == 6: raw_dmg += 0.15 * 0.75

    # Bond Unique Effect
    ue_mult = 1.0
    ue_flat_dps = 0.0
    if bond_tag == 'shrowd':
        if p('Fire') >= 6: raw_dmg += 0.50 * 0.88
        elif p('Fire') >= 3: raw_dmg += 0.50 * 0.78
        elif omni_id == 5: raw_dmg += 0.50 * 0.35
        else: raw_dmg += 0.50 * 0.10
    elif bond_tag == 'riftstalker':
        raw_dmg += 0.2475 if wp['hit_rate'] == 'fast' else 0.10
    elif bond_tag == 'rezakiri':
        ue_mult = 1.12
    elif bond_tag == 'hellion':
        ue_flat_dps = 68.0 if wp['hit_rate'] == 'fast' else 24.0
    elif bond_tag == 'sahvyt':
        ue_flat_dps = 85.0
    elif bond_tag == 'frostwulf':
        ue_flat_dps = 42.0
    elif bond_tag == 'silver_sword':
        ue_flat_dps = 38.0
    elif bond_tag == 'drask':
        raw_dmg += 0.195 if wtype in ('axe', 'hammer') else 0.075
    elif bond_tag == 'alyra':
        ue_flat_dps = 75.0
    elif bond_tag == 'valomyr':
        ue_flat_dps = 55.0 if p('Fire') == 0 and omni_id != 5 else 25.0
    elif bond_tag == 'pangar':
        ue_flat_dps = 42.0
    elif bond_tag == 'phaelanx':
        ue_flat_dps = 40.0
    elif bond_tag == 'boreus':
        ue_flat_dps = 32.0
    elif bond_tag == 'skraev':
        ue_flat_dps = 30.0
    elif bond_tag == 'charrogg':
        ue_flat_dps = 22.0
    elif bond_tag == 'kharabak':
        ue_flat_dps = 55.0

    # 8. Critical Strike Multiplier
    cc = part_opt['cc']
    cd = 0.50
    if p('Cunning') == 3: cc += 0.04
    elif p('Cunning') >= 6: cc += 0.10; cd += 0.30
    pulse_cc = 0.0
    if p('Pulse') == 3: pulse_cc = 0.125
    elif p('Pulse') >= 6: pulse_cc = 0.20; cd += 0.15
    if p('Galvanized') == 3: cc += (shields / 100.0) * 0.01
    elif p('Galvanized') >= 6: cc += (shields / 50.0) * 0.01; cd += 0.15
    if p('Impulse') == 3: cd += min(0.50, ms) / 0.05 * 0.04
    elif p('Impulse') >= 6: cd += min(0.50, ms) / 0.05 * 0.10
    if omni_id == 2:
        cc += 0.08
        cd += 0.08 + 0.08
        cc += 0.50 * 0.20
    eff_cc = min(1.0, pulse_cc + (1.0 - pulse_cc) * cc)
    crit_mult = 1.0 + eff_cc * cd
    if p('Pulse') >= 6:
        crit_mult *= wp['pulse_nuke_bonus']

    # 9. Weapon + Omnicell + Lantern DPS
    omni_crit = 1.0 + min(1.0, cc) * cd
    weapon_dps = (wp['base_dps'] * part_opt['mult'] * ue_mult * as_mult * raw_dmg * crit_mult) + (ue_flat_dps * raw_dmg * omni_crit)

    omni_cd_mult = 0.80 if p('Omnisurge') >= 6 else (0.89 if p('Omnisurge') >= 3 else 1.0)
    omni_dps = 0.0
    if omni_id == 5:
        if p('Fire') >= 3:
            omni_dps = 0.0
            raw_dmg -= 0.24 * 0.80
            weapon_dps = (wp['base_dps'] * part_opt['mult'] * ue_mult * as_mult * raw_dmg * crit_mult) + (ue_flat_dps * raw_dmg * omni_crit)
        else:
            cycle = 25.0 * (0.88 if p('Omnisurge') >= 6 else 1.0)
            omni_dps = (3500.0 / cycle) * raw_dmg * omni_crit
    elif omni_id == 2:
        omni_dps = (800.0 / (17.0 * omni_cd_mult)) * raw_dmg * omni_crit
    elif omni_id == 4:
        if version == '1.12.0':
            t_mult, t_cd = 1.0 + (ms * 100.0) * 0.05, max(4.0, 5.5) * omni_cd_mult
        else:
            t_mult, t_cd = 1.0 + (ms * 100.0) * 0.03, max(6.0, 7.5) * omni_cd_mult
        omni_dps = (450.0 * t_mult / t_cd) * raw_dmg * omni_crit
    elif omni_id == 1:
        b_mult, b_cd = (1.75, 30.0 * omni_cd_mult) if version == '1.12.0' else (2.00, 20.0 * omni_cd_mult)
        omni_dps = (shields * b_mult / b_cd) * raw_dmg * omni_crit
    elif omni_id == 3:
        omni_dps = (1100.0 / (40.0 * omni_cd_mult)) * raw_dmg * omni_crit

    l_dmg = LANTERN_META[lantern_id]['dmg'] * zeal_mult
    lantern_dps = (l_dmg / lantern_cd) * raw_dmg * omni_crit
    total_dps = weapon_dps + omni_dps + lantern_dps

    return {
        'total_dps': round(total_dps, 1),
        'weapon_dps': round(weapon_dps, 1),
        'omni_dps': round(omni_dps, 1),
        'lantern_dps': round(lantern_dps, 1),
        'raw_pct': round((raw_dmg - 1.0) * 100, 1),
        'as_pct': round(eff_as * 100, 1),
        'as_overcap': round(as_overcap * 100, 1),
        'ms_pct': round(ms * 100, 1),
        'cc_pct': round(eff_cc * 100, 1),
        'cd_pct': round(cd * 100, 1),
        'shields': round(shields),
        'bond_tag': bond_tag,
        'glass_cannon': bool(p('Fire') >= 3 or (bond_tag == 'shrowd')),
    }

# --- EXACT LEGAL GEAR SOLVER (supports 1-perk AND 2-perk bonds like Silver Sword!) ---
ARMOUR_BY_SLOT = defaultdict(list)
for aid, a in ARMOURS.items():
    stat = a['stats'][-1]
    perks_map = stat.get('perks', {})
    if not perks_map: continue
    pid = int(next(iter(perks_map.keys())))
    ARMOUR_BY_SLOT[a['type']].append({
        'id': int(aid), 'en': a['name']['en'], 'es': a['name'].get('es', a['name']['en']),
        'perk': pid, 'cell_slot': a['cell'],
    })

LEGENDARIES = defaultdict(list)
BONDS_BY_WTYPE_EL = defaultdict(list)
for wid, w in WEAPONS.items():
    wt = w['type']
    el = w.get('element')
    if w.get('bond') == 'legendary' or (w.get('cells') == ['prismatic', 'prismatic'] and not w.get('exotic')):
        LEGENDARIES[wt].append({'id': int(wid), 'en': w['name']['en'], 'es': w['name'].get('es', w['name']['en']), 'element': el})
    elif el and not w.get('exotic') and w.get('stats'):
        perks_map = w['stats'][-1].get('perks', {})
        if perks_map:
            BONDS_BY_WTYPE_EL[(wt, el)].append({
                'id': int(wid), 'en': w['name']['en'], 'es': w['name'].get('es', w['name']['en']),
                'perks': {int(pid): val // 3 for pid, val in perks_map.items()},
                'element': el, 'tag': BOND_TAG_BY_ID.get(int(wid), el)
            })

def get_bonds_by_tag(wtype, tag=None, version='1.14.6', force_element=None):
    leg_by_el = {l['element']: l for l in LEGENDARIES[wtype]}
    out = []
    for (wt, el), blist in BONDS_BY_WTYPE_EL.items():
        if wt != wtype or el not in leg_by_el: continue
        if force_element and el != force_element: continue
        for b in blist:
            if version == '1.12.0' and b['en'] in EXCLUDED_WEAPONS_112: continue
            if tag is None or b['tag'] == tag:
                out.append((leg_by_el[el], b, b['tag']))
    return out

def match_cells_to_slots(need_perks, armor_slots):
    items = []
    for pid in need_perks:
        if pid not in CELL3_BY_PERK: return None
        items.append(CELL3_BY_PERK[pid])
    insight_idxs = [i for i, (_, st) in enumerate(items) if st == 'insight']
    if not insight_idxs: return None
    l_idx = insight_idxs[0]
    lantern_cell = items[l_idx][0]
    rem = [items[i] for i in range(len(items)) if i != l_idx]
    used = [False] * 6
    assigned = [0] * 4
    def bt(s_idx):
        if s_idx == 4: return True
        req = armor_slots[s_idx]
        for i in range(6):
            if not used[i] and rem[i][1] == req:
                used[i] = True
                assigned[s_idx] = rem[i][0]
                if bt(s_idx + 1): return True
                used[i] = False
        return False
    if not bt(0): return None
    w_cells = [rem[i][0] for i in range(6) if not used[i]]
    return (w_cells, assigned, lantern_cell)

def solve_legal_build(wtype, target_perks, omni_id, lantern_id, version='1.14.6', force_bond_tag=None, part_opt=None, force_element=None):
    if part_opt is None: part_opt = WEAPON_PART_OPTS[wtype][0]
    if version == '1.12.0':
        for pname in target_perks:
            if pname not in AV_112: return None

    bonds = get_bonds_by_tag(wtype, force_bond_tag, version, force_element)
    if not bonds: return None

    base_counts = Counter()
    for pname, val in target_perks.items():
        if val <= 0: continue
        base_counts[PERK_BY_EN[pname]] = val // 3

    for leg, bond, btag in bonds:
        # Handle 1-perk (36 pts) OR 2-perk bonds (39 pts, e.g. Silver Sword adds Guardian +3!)
        target_counts = base_counts.copy()
        extra_perks = {}
        ok = True
        for bpid, bcnt in bond['perks'].items():
            if target_counts[bpid] >= bcnt:
                pass
            elif len(bond['perks']) == 2 and bpid == PERK_BY_EN['Guardian']:
                # Silver Sword bonus Guardian +3 on top of 36-pt build!
                target_counts[bpid] += bcnt
                extra_perks['Guardian'] = 3
            else:
                ok = False
                break
        if not ok: continue
        if not any(PERK_INFO[pid]['type'] == 'insight' for pid in target_counts): continue

        # Subtract bond perks first
        rem_after_bond = target_counts.copy()
        for bpid, bcnt in bond['perks'].items():
            rem_after_bond[bpid] -= bcnt
        if sum(rem_after_bond.values()) != 11: continue # 4 armour innates + 7 cells = 11!

        cand_armour = {}
        valid_slots = True
        for slot in ('head', 'torso', 'arms', 'legs'):
            cand_armour[slot] = [a for a in ARMOUR_BY_SLOT[slot] if rem_after_bond[a['perk']] > 0]
            if not cand_armour[slot]: valid_slots = False; break
        if not valid_slots: continue

        for h in cand_armour['head']:
            c1 = rem_after_bond.copy(); c1[h['perk']] -= 1
            for t in cand_armour['torso']:
                if c1[t['perk']] <= 0: continue
                c2 = c1.copy(); c2[t['perk']] -= 1
                for ar in cand_armour['arms']:
                    if c2[ar['perk']] <= 0: continue
                    c3 = c2.copy(); c3[ar['perk']] -= 1
                    for lg in cand_armour['legs']:
                        if c3[lg['perk']] <= 0: continue
                        c4 = c3.copy(); c4[lg['perk']] -= 1
                        need = []
                        for pid, cnt in c4.items(): need.extend([pid] * cnt)
                        if len(need) != 7: continue
                        m = match_cells_to_slots(need, [h['cell_slot'], t['cell_slot'], ar['cell_slot'], lg['cell_slot']])
                        if m:
                            w_cells, a_cells, l_cell = m
                            nums = [
                                8, 0,
                                leg['id'], 1, w_cells[0], w_cells[1],
                                part_opt['parts'][0], part_opt['parts'][1], part_opt['parts'][2],
                                bond['id'],
                                h['id'], 1, a_cells[0],
                                t['id'], 1, a_cells[1],
                                ar['id'], 1, a_cells[2],
                                lg['id'], 1, a_cells[3],
                                lantern_id, l_cell,
                                omni_id
                            ]
                            code = sq.encode(nums)
                            final_perks = dict(target_perks)
                            for ek, ev in extra_perks.items():
                                final_perks[ek] = final_perks.get(ek, 0) + ev
                            return {
                                'code': code,
                                'url': f'https://dauntless-builder.com/reforged/b/{code}',
                                'weapon_es': leg['es'],
                                'bond_es': bond['es'],
                                'bond_en': bond['en'],
                                'bond_tag': btag,
                                'bond_ue': BOND_UE_DESC[btag]['ue'] if btag in BOND_UE_DESC else '',
                                'element': leg['element'],
                                'armour': [h['es'], t['es'], ar['es'], lg['es']],
                                'parts_es': part_opt['es'],
                                'part_id': part_opt['id'],
                                'final_perks': final_perks,
                            }
    return None

def generate_candidates(wtype, omni_id, version='1.14.6', tonics=False, safe_mode=False, force_element=None):
    wp = WEAPON_PROFILES[wtype]
    cands = []

    if force_element:
        el_bonds = {
            'frost': ['silver_sword', 'frostwulf', 'pangar', 'boreus'],
            'blaze': ['hellion', 'phaelanx', 'embermane', 'charrogg'],
            'terra': ['kharabak', 'skarn', 'fenroar'],
            'shock': ['sahvyt', 'drask', 'stormclaw'],
            'umbral': ['shrowd', 'riftstalker'],
            'radiant': ['rezakiri', 'alyra', 'valomyr'],
        }[force_element]
        bond_tags = el_bonds
        lanterns = [7] if omni_id == 1 else ([6, 1] if omni_id == 4 else [7, 6, 1])
    elif omni_id == 1:
        lanterns = [7]
        bond_tags = ['silver_sword', 'frostwulf', 'skarn', 'alyra', 'rezakiri']
    elif omni_id == 4:
        lanterns = [6, 1]
        bond_tags = ['shrowd', 'rezakiri', 'riftstalker', 'sahvyt', 'hellion', 'drask', 'alyra']
    elif omni_id == 5:
        lanterns = [7, 6, 1]
        bond_tags = ['rezakiri', 'riftstalker', 'sahvyt', 'hellion', 'shrowd', 'drask']
    else:
        lanterns = [6, 1, 7]
        bond_tags = ['shrowd', 'rezakiri', 'riftstalker', 'sahvyt', 'hellion', 'drask', 'alyra']

    if tonics:
        insight_opts = [{'Catalyst': 6}]
        if version == '1.14.6': insight_opts.append({'Catalyst': 6, 'Reuse': 3})
        else: insight_opts.append({'Catalyst': 6, 'Molten': 3})
    else:
        if version == '1.14.6':
            insight_opts = [{'Reuse': 3, 'Molten': 3}, {'Reuse': 6}, {'Molten': 6}, {'Molten': 3}, {'Reuse': 3}, {'Drop': 6}]
        else:
            insight_opts = [{'Molten': 3}, {'Molten': 6}, {'Aetheric Attunement': 3}, {'Conduit': 3}]

    if version == '1.14.6':
        if omni_id == 1:
            cores = [
                {'Galvanized': 6, 'Cunning': 6, 'Impulse': 6, 'Predator': 6, 'Berserker': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Impulse': 6, 'Conservation': 6, 'Predator': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Impulse': 6, 'Conservation': 6, 'Berserker': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Impulse': 6, 'Overpower': 6, 'Berserker': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Impulse': 6, 'Recycle': 6, 'Predator': 6},
            ]
        elif omni_id == 4:
            cores = [
                {'Impulse': 6, 'Cunning': 6, 'Fire': 6, 'Predator': 6, 'Fleet Footed': 6},
                {'Impulse': 6, 'Cunning': 6, 'Fire': 6, 'Berserker': 6, 'Fleet Footed': 6},
                {'Impulse': 6, 'Cunning': 6, 'Invigorated': 6, 'Adrenaline': 6, 'Predator': 6}, # Drop+Invig+Adren!
                {'Impulse': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Fleet Footed': 6},
                {'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Fleet Footed': 6},
                {'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Invigorated': 6},
            ]
        else:
            cores = [
                {'Fire': 6, 'Impulse': 6, 'Cunning': 6, 'Berserker': 6, 'Overpower': 6},
                {'Fire': 6, 'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6},
                {'Fire': 6, 'Impulse': 6, 'Cunning': 6, 'Berserker': 6, 'Adrenaline': 6},
                {'Fire': 6, 'Impulse': 6, 'Cunning': 6, 'Recycle': 6, 'Berserker': 6},
                {'Fire': 6, 'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Overpower': 6},
                {'Fire': 6, 'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Adrenaline': 6},
                {'Impulse': 6, 'Cunning': 6, 'Invigorated': 6, 'Adrenaline': 6, 'Predator': 6}, # Drop+Invig+Adren!
                {'Impulse': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6},
                {'Impulse': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Recycle': 6},
                {'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Overpower': 6},
                {'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Evasive Fury': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6, 'Overpower': 6},
            ]
            if wp['can_wound']:
                cores += [
                    {'Savagery': 6, 'Relentless': 6, 'Impulse': 6, 'Cunning': 6, 'Fire': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Impulse': 6, 'Cunning': 6, 'Predator': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Impulse': 6, 'Cunning': 6, 'Berserker': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Impulse': 6, 'Cunning': 6, 'Overpower': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6},
                ]
    else:
        if omni_id == 1:
            cores = [
                {'Galvanized': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Evasive Fury': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Overpower': 6, 'Predator': 6, 'Berserker': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Tenacious': 6, 'Overpower': 6, 'Evasive Fury': 6},
            ]
        elif omni_id == 4:
            cores = [
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Fleet Footed': 6, 'Berserker': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Invigorated': 6, 'Berserker': 6},
                {'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Fleet Footed': 6, 'Overpower': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6, 'Evasive Fury': 6},
            ]
            if wp['can_wound']:
                cores += [
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Predator': 6, 'Fleet Footed': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Berserker': 6, 'Fleet Footed': 6},
                ]
        else:
            cores = [
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6, 'Evasive Fury': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6, 'Overpower': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Adrenaline': 6, 'Endurance': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Adrenaline': 6, 'Overpower': 6},
                {'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Overpower': 6, 'Evasive Fury': 6},
                {'Cunning': 6, 'Pulse': 6, 'Tenacious': 6, 'Tough': 6, 'Overpower': 6},
            ]
            if wp['can_wound']:
                cores += [
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Berserker': 6, 'Overpower': 6},
                ]

    fillers_3 = [{"Assassin's Frenzy": 3}, {"Berserker": 3}, {"Evasive Fury": 3}, {"Overpower": 3}, {"Adrenaline": 3}]
    if force_element == 'terra':
        fillers_3 += [{"Bladestorm": 3}, {"Deconstruction": 3}, {"Knockout King": 3}, {"Weighted Strikes": 3}, {"Parasitic": 3}]
    elif force_element == 'frost':
        fillers_3 += [{"Galvanized": 3}, {"Knockout King": 3}, {"Weighted Strikes": 3}]

    part_opts = [po for po in WEAPON_PART_OPTS[wtype] if (po['tonic_bonus'] == 0 or tonics)]
    seen = set()
    for core in cores:
        if safe_mode:
            if 'Fire' in core: continue
            if 'Predator' in core:
                core = dict(core); del core['Predator']
                core['Overpower' if 'Overpower' not in core else 'Tenacious'] = 6
        if omni_id == 5 and 'Fire' in core: continue
        for ins in insight_opts:
            if 'Drop' in ins and 'Invigorated' not in core and 'Adrenaline' not in core: continue
            base = dict(core)
            for k, v in ins.items(): base[k] = max(base.get(k, 0), v)
            tot = sum(base.values())
            variants = []
            if tot == 36: variants.append(base)
            elif tot == 33:
                for f in fillers_3:
                    v = dict(base); fk, fv = next(iter(f.items()))
                    if v.get(fk, 0) + fv <= 6:
                        v[fk] = v.get(fk, 0) + fv
                        if sum(v.values()) == 36: variants.append(v)
            elif tot == 39:
                for k in list(base.keys()):
                    if k in ins or base[k] != 6: continue
                    if k in ('Impulse', 'Cunning', 'Savagery', 'Relentless', 'Galvanized', 'Fire', 'Conservation'): continue
                    v = dict(base); v[k] = 3; variants.append(v)

            for v in variants:
                if wtype == 'ostian_repeaters' and ('Adrenaline' in v or 'Endurance' in v) and 'Drop' not in v: continue
                if not wp['can_wound'] and ('Savagery' in v or 'Relentless' in v): continue
                for btag in bond_tags:
                    if safe_mode and btag == 'shrowd': continue
                    if btag == 'shrowd' and 'Cunning' not in v: continue
                    if btag == 'rezakiri' and 'Cunning' not in v: continue
                    if btag == 'riftstalker' and "Assassin's Frenzy" not in v: continue
                    if btag == 'sahvyt' and 'Pulse' not in v: continue
                    if btag == 'hellion' and 'Overpower' not in v: continue
                    if btag == 'frostwulf' and 'Galvanized' not in v: continue
                    if btag == 'silver_sword' and (wtype != 'sword' or version == '1.12.0' or 'Galvanized' not in v): continue
                    if btag == 'drask' and 'Aetheric Attunement' not in v and 'Aetheric Evasion' not in v: continue
                    if btag == 'alyra' and 'Aetheric Attunement' not in v: continue
                    if btag == 'valomyr' and 'Aetherhunter' not in v: continue
                    if btag == 'phaelanx' and 'Aetheric Evasion' not in v: continue
                    if btag == 'embermane' and 'Evasive Fury' not in v: continue
                    if btag == 'kharabak' and 'Bladestorm' not in v and 'Deconstruction' not in v: continue
                    if btag == 'skarn' and 'Knockout King' not in v and 'Weighted Strikes' not in v: continue
                    if btag == 'pangar' and 'Knockout King' not in v and 'Weighted Strikes' not in v: continue
                    if btag == 'fenroar' and 'Parasitic' not in v: continue
                    for lid in lanterns:
                        for po in part_opts:
                            key = (tuple(sorted(v.items())), lid, btag, po['id'])
                            if key in seen: continue
                            seen.add(key)
                            cands.append((v, lid, btag, po))
    return cands

def format_build(wt, omni_id, lid, gear, ev):
    fp = gear['final_perks']
    perks_es = [[PERK_INFO[PERK_BY_EN[k]]['es'], v, k] for k, v in sorted(fp.items(), key=lambda kv: (-kv[1], kv[0]))]
    g_out = {k: v for k, v in gear.items() if k != 'final_perks'}
    return {
        'omni_id': omni_id,
        'omni_es': OMNICELL_META[omni_id]['es'],
        'lantern_id': lid,
        'lantern_es': LANTERN_META[lid]['es'],
        'perks': perks_es,
        'eval': ev,
        'gear': g_out,
    }

def optimize_all():
    results = {
        'weapons': {wt: {'es': wp['es'], 'short': wp['short'], 'dmg_type': wp['dmg_type'], 'can_wound': wp['can_wound']} for wt, wp in WEAPON_PROFILES.items()},
        'lanterns': {str(k): v for k, v in LANTERN_META.items()},
        'omnicells': {str(k): v for k, v in OMNICELL_META.items()},
        'bond_ues': BOND_UE_DESC,
        'elements': ELEMENT_COUNTERS,
        'av_112': sorted(list(AV_112)),
        'best_by_weapon': {'1.14.6': {}, '1.12.0': {}},
        'best_by_omni': {'1.14.6': {}, '1.12.0': {}},
        'safe_builds': {'1.14.6': {}, '1.12.0': {}},
        'by_element': {'1.14.6': {}, '1.12.0': {}},
    }

    for version in ('1.14.6', '1.12.0'):
        print(f'\n================ OPTIMIZING {version} ================')
        for mode_key, tonics in [('no_tonics', False), ('with_tonics', True)]:
            results['best_by_weapon'][version][mode_key] = {}
            for wt in WEAPON_PROFILES:
                scored = []
                for omni_id in [5, 2, 4, 1, 6, 3]:
                    cands = generate_candidates(wt, omni_id, version, tonics, safe_mode=False)
                    for perks_d, lid, btag, po in cands:
                        ev = evaluate_build(wt, perks_d, omni_id, lid, version, tonics, btag, po)
                        scored.append((ev['total_dps'], perks_d, omni_id, lid, btag, po, ev))
                scored.sort(key=lambda x: x[0], reverse=True)
                picked = []
                seen_sig = set()
                has_non_gc = False
                for dps, perks_d, omni_id, lid, btag, po, ev in scored[:300]:
                    sig = (omni_id, ev['glass_cannon'])
                    if sig in seen_sig: continue
                    gear = solve_legal_build(wt, perks_d, omni_id, lid, version, btag, po)
                    if gear:
                        ev_real = evaluate_build(wt, gear['final_perks'], omni_id, lid, version, tonics, gear['bond_tag'], po)
                        picked.append(format_build(wt, omni_id, lid, gear, ev_real))
                        seen_sig.add(sig)
                        if not ev_real['glass_cannon']: has_non_gc = True
                        if len(picked) >= 3 and has_non_gc: break
                picked.sort(key=lambda x: x['eval']['total_dps'], reverse=True)
                results['best_by_weapon'][version][mode_key][wt] = picked
                top = picked[0]
                gc = ' [FUEGO/SHROWD]' if top['eval']['glass_cannon'] else ''
                print(f"  [{version} {mode_key:11s}] {wt:16s} -> {top['eval']['total_dps']:6.1f} DPS | {top['omni_es']:20s} | {top['gear']['bond_tag']:12s} | mod:{top['gear']['part_id']:11s}{gc}")

        # By Omnicell
        for omni_id in [5, 2, 4, 1, 6, 3]:
            omni_builds = {}
            for wt in WEAPON_PROFILES:
                cands = generate_candidates(wt, omni_id, version, tonics=False, safe_mode=False)
                scored = [(evaluate_build(wt, pd, omni_id, lid, version, False, bt, po)['total_dps'], pd, lid, bt, po) for pd, lid, bt, po in cands]
                scored.sort(key=lambda x: x[0], reverse=True)
                for dps, pd, lid, bt, po in scored[:100]:
                    gear = solve_legal_build(wt, pd, omni_id, lid, version, bt, po)
                    if gear:
                        ev_real = evaluate_build(wt, gear['final_perks'], omni_id, lid, version, False, gear['bond_tag'], po)
                        omni_builds[wt] = format_build(wt, omni_id, lid, gear, ev_real)
                        break
            avg_dps = round(sum(b['eval']['total_dps'] for b in omni_builds.values()) / len(omni_builds), 1)
            results['best_by_omni'][version][str(omni_id)] = {
                'omni_id': omni_id, 'omni_es': OMNICELL_META[omni_id]['es'], 'avg_dps': avg_dps, 'weapons': omni_builds,
            }

        # Safe builds
        for wt in WEAPON_PROFILES:
            scored = []
            for omni_id in [1, 4, 3]:
                cands = generate_candidates(wt, omni_id, version, tonics=False, safe_mode=True)
                for pd, lid, bt, po in cands:
                    ev = evaluate_build(wt, pd, omni_id, lid, version, False, bt, po)
                    scored.append((ev['total_dps'], pd, omni_id, lid, bt, po))
            scored.sort(key=lambda x: x[0], reverse=True)
            for dps, pd, omni_id, lid, bt, po in scored[:80]:
                gear = solve_legal_build(wt, pd, omni_id, lid, version, bt, po)
                if gear:
                    ev_real = evaluate_build(wt, gear['final_perks'], omni_id, lid, version, False, gear['bond_tag'], po)
                    results['safe_builds'][version][wt] = format_build(wt, omni_id, lid, gear, ev_real)
                    break

        # By Behemoth Element (Elemental Advantage: +80 Power ≈ ×1.12 real damage!)
        for beh_el, einfo in ELEMENT_COUNTERS.items():
            use_el = einfo['use_el']
            results['by_element'][version][beh_el] = {}
            for wt in WEAPON_PROFILES:
                scored = []
                for omni_id in [2, 5, 4, 1]:
                    cands = generate_candidates(wt, omni_id, version, tonics=False, safe_mode=False, force_element=use_el)
                    for pd, lid, bt, po in cands:
                        ev = evaluate_build(wt, pd, omni_id, lid, version, False, bt, po)
                        scored.append((ev['total_dps'], pd, omni_id, lid, bt, po))
                scored.sort(key=lambda x: x[0], reverse=True)
                for dps, pd, omni_id, lid, bt, po in scored[:80]:
                    gear = solve_legal_build(wt, pd, omni_id, lid, version, bt, po, force_element=use_el)
                    if gear:
                        ev_real = evaluate_build(wt, gear['final_perks'], omni_id, lid, version, False, gear['bond_tag'], po)
                        ev_real['elem_dps'] = round(ev_real['total_dps'] * 1.12, 1)
                        results['by_element'][version][beh_el][wt] = format_build(wt, omni_id, lid, gear, ev_real)
                        break

    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f'\nSaved {OUT_JSON}!')

if __name__ == '__main__':
    optimize_all()
