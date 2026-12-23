import json, time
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
CELL3_BY_PERK = {v['perk']: (int(k), v['slot']) for k, v in CELLS.items() if v['value'] == 3}
INSIGHT_PERKS = {v['name']['en'] for v in PERKS.values() if v['type'] == 'insight'}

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

# All viable Special + Mod options per weapon (verified directly from parts.json)
WEAPON_PART_OPTS = {
    'war_pike': [
        {'id': 'wellspring_exec', 'parts': [5, 8, 0], 'es': ['Manantial salvaje (+30% prob. crít.)', 'Cabeza de lanza de verdugo (+40% daño)'], 'mult': 1.00, 'raw': 0.28, 'cc': 0.165, 'ms': 0.0, 'tms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'wellspring_mun',  'parts': [5, 3, 0], 'es': ['Manantial salvaje (+30% prob. crít.)', 'Amplificador de munición (+25% calidad)'], 'mult': 1.00, 'raw': 0.00, 'cc': 0.215, 'ms': 0.0, 'tms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'leap_exec',       'parts': [7, 8, 0], 'es': ['Salto imprudente (1500 daño)', 'Cabeza de lanza de verdugo (+40% daño)'], 'mult': 1.12, 'raw': 0.28, 'cc': 0.00,  'ms': 0.0, 'tms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'payload_exec',    'parts': [4, 8, 0], 'es': ['Carga conmocionante (1200 + interrupción)', 'Cabeza de lanza de verdugo (+40% daño)'], 'mult': 1.09, 'raw': 0.28, 'cc': 0.00,  'ms': 0.0, 'tms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
    ],
    'chain_blades': [
        {'id': 'reaper_hurricane', 'parts': [5, 1, 0], 'es': ['Danza del segador', 'Hojas de huracán'], 'mult': 1.20, 'raw': 0.0, 'cc': 0.0, 'ms': 0.0, 'tms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'reaper_serrated',  'parts': [5, 3, 0], 'es': ['Danza del segador', 'Hojas dentadas (+50% daño herida)'], 'mult': 1.13, 'raw': 0.0, 'cc': 0.0, 'ms': 0.0, 'tms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.12, 'ar_bonus': 0.08, 'full_hp_only': False},
        {'id': 'reaper_momentum',  'parts': [5, 6, 0], 'es': ['Danza del segador', 'Hojas de ímpetu (especial gratis 4 s)'], 'mult': 1.17, 'raw': 0.0, 'cc': 0.0, 'ms': 0.0, 'tms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'insatiable_hurr',  'parts': [7, 1, 0], 'es': ['Danza insaciable (+20% daño a vida llena)', 'Hojas de huracán'], 'mult': 1.12, 'raw': 0.14, 'cc': 0.0, 'ms': 0.0, 'tms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': True},
    ],
    'aether_strikers': [
        {'id': 'adamant_cyclonic', 'parts': [1, 2, 0], 'es': ['Rayo adamante (1800 daño)', 'Placa de golpe ciclónica (+15% daño)'], 'mult': 1.18, 'raw': 0.0, 'cc': 0.0, 'ms': 0.0,   'tms': 0.0,   'as': 0.0, 'tonic_bonus': 0.0, 'stag_bonus': 0.0,  'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'titans_cyclonic',  'parts': [3, 2, 0], 'es': ['Choque de titanes (rápido + aturdimiento)', 'Placa de golpe ciclónica (+15% daño)'], 'mult': 1.16, 'raw': 0.0, 'cc': 0.0, 'ms': 0.0,   'tms': 0.0,   'as': 0.0, 'tonic_bonus': 0.0, 'stag_bonus': 0.06, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'adamant_inertial', 'parts': [1, 5, 0], 'es': ['Rayo adamante (1800 daño)', 'Guardamanos de Inercia (+15% vel. mov.)'], 'mult': 1.08, 'raw': 0.0, 'cc': 0.0, 'ms': 0.135, 'tms': 0.135, 'as': 0.0, 'tonic_bonus': 0.0, 'stag_bonus': 0.0,  'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'titans_inertial',  'parts': [3, 5, 0], 'es': ['Choque de titanes (rápido + aturdimiento)', 'Guardamanos de Inercia (+15% vel. mov.)'], 'mult': 1.06, 'raw': 0.0, 'cc': 0.0, 'ms': 0.135, 'tms': 0.135, 'as': 0.0, 'tonic_bonus': 0.0, 'stag_bonus': 0.06, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
    ],
    'hammer': [
        {'id': 'landbreaker_antique',  'parts': [5, 6, 0], 'es': ['Rompetierras poderoso', 'Cargador antiguo (+300% bono éter)'], 'mult': 1.00, 'raw': 0.45, 'cc': 0.0, 'ms': 0.0, 'tms': 0.0, 'as': 0.0,  'tonic_bonus': 0.0, 'stag_bonus': 0.0,  'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'landbreaker_extended', 'parts': [5, 1, 0], 'es': ['Rompetierras poderoso', 'Cargador extendido (6 municiones · Aetherslam)'], 'mult': 1.11, 'raw': 0.28, 'cc': 0.0, 'ms': 0.0, 'tms': 0.0, 'as': 0.0,  'tonic_bonus': 0.0, 'stag_bonus': 0.04, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'landbreaker_turbine',  'parts': [5, 8, 0], 'es': ['Rompetierras poderoso', 'Gatillo de turbina (+10% AS al cebar)'], 'mult': 0.96, 'raw': 0.28, 'cc': 0.0, 'ms': 0.0, 'tms': 0.0, 'as': 0.14, 'tonic_bonus': 0.0, 'stag_bonus': 0.0,  'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
    ],
    'axe': [
        {'id': 'grim_overcharged',  'parts': [5, 2, 0], 'es': ['Embate siniestro', 'Cilindro sobrecargado (4× Determinación)'], 'mult': 1.05, 'raw': 0.48, 'cc': 0.0, 'ms': 0.0, 'tms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0,  'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'grim_railsplitter', 'parts': [5, 6, 0], 'es': ['Embate siniestro', 'Cantimplora de leñador (+50% tónicos)'], 'mult': 1.05, 'raw': 0.34, 'cc': 0.0, 'ms': 0.0, 'tms': 0.0, 'as': 0.0, 'tonic_bonus': 0.50, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'relentless_over',   'parts': [7, 2, 0], 'es': ['Embate incesante (3 lanzamientos)', 'Cilindro sobrecargado (4× Determinación)'], 'mult': 1.10, 'raw': 0.34, 'cc': 0.0, 'ms': 0.0, 'tms': 0.0, 'as': 0.0, 'tonic_bonus': 0.0,  'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
    ],
    'sword': [
        {'id': 'avenging_dynamic',   'parts': [7, 9,  0], 'es': ['Sobrecarga vengadora (+20% AS)', 'Núcleo de hoja dinámico (+30% Valor)'], 'mult': 1.18, 'raw': 0.0, 'cc': 0.0, 'ms': 0.0,  'tms': 0.0,  'as': 0.12, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'avenging_recursive', 'parts': [7, 13, 0], 'es': ['Sobrecarga vengadora (+20% AS)', 'Empuñadura recursiva (+3 Valor/9 s)'], 'mult': 1.17, 'raw': 0.0, 'cc': 0.0, 'ms': 0.0,  'tms': 0.0,  'as': 0.12, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'avenging_keen',      'parts': [7, 10, 0], 'es': ['Sobrecarga vengadora (+20% AS)', 'Filo afilado (+25% vel. mov. 10 s)'], 'mult': 1.10, 'raw': 0.0, 'cc': 0.0, 'ms': 0.21, 'tms': 0.21, 'as': 0.12, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'avenging_charged',   'parts': [7, 12, 0], 'es': ['Sobrecarga vengadora (+20% AS)', 'Foco de espada cargado (+35% Eco)'], 'mult': 1.15, 'raw': 0.0, 'cc': 0.0, 'ms': 0.0,  'tms': 0.0,  'as': 0.12, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
    ],
    'ostian_repeaters': [
        {'id': 'marksman_tactician',   'parts': [7,  9, 25], 'es': ['Cámara de tirador (+60% daño)', 'Empuñadura de capitán (+15% AS)', 'Cargador táctico (-4 s CD)'], 'mult': 1.32, 'raw': 0.0, 'cc': 0.00, 'ms': 0.0,  'tms': 0.0,  'as': 0.12,  'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'marksman_lucky',       'parts': [7,  9, 14], 'es': ['Cámara de tirador (+60% daño)', 'Empuñadura de capitán (+15% AS)', 'Cargador afortunado (+11% prob. crít.)'], 'mult': 1.24, 'raw': 0.0, 'cc': 0.11, 'ms': 0.0,  'tms': 0.0,  'as': 0.095, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'marksman_precision',   'parts': [7,  9, 15], 'es': ['Cámara de tirador (+60% daño)', 'Empuñadura de capitán (+15% AS)', 'Miras de precisión (+40 daño base)'], 'mult': 1.30, 'raw': 0.0, 'cc': 0.00, 'ms': 0.0,  'tms': 0.0,  'as': 0.095, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'marksman_lightweight', 'parts': [7,  9, 13], 'es': ['Cámara de tirador (+60% daño)', 'Empuñadura de capitán (+15% AS)', 'Armazón ligero (+20% vel. mov. ≤6 balas)'], 'mult': 1.21, 'raw': 0.0, 'cc': 0.00, 'ms': 0.12, 'tms': 0.12, 'as': 0.095, 'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
        {'id': 'fullbore_tactician',   'parts': [24, 9, 25], 'es': ['Cámara de perforación (perforante)', 'Empuñadura de capitán (+15% AS)', 'Cargador táctico (-4 s CD)'], 'mult': 1.26, 'raw': 0.0, 'cc': 0.00, 'ms': 0.0,  'tms': 0.0,  'as': 0.12,  'tonic_bonus': 0.0, 'stag_bonus': 0.0, 'wound_bonus': 0.0, 'ar_bonus': 0.0, 'full_hp_only': False},
    ]
}

WEAPON_PROFILES = {
    'war_pike': {'es': 'Pica de Guerra', 'short': 'Pica', 'dmg_type': 'Perforación (Herida 1.33×) + Corte (1.50×)', 'can_wound': True, 'base_dps': 520, 'hit_rate': 'fast', 'hellion_dps': 55.0, 'drask_head': False, 'berserker_up': 0.95, 'stagger_up': 0.35, 'adren_stam': 70, 'recycle_up': 0.72, 'wound_up': 0.55, 'aether_rush_up': 0.80, 'pulse_nuke_bonus': 1.02, 'energized_val': 0.04},
    'chain_blades': {'es': 'Cuchillas', 'short': 'Cuchillas', 'dmg_type': 'Corte (1.50×) + Perforación en pesados (Herida 1.33×)', 'can_wound': True, 'base_dps': 510, 'hit_rate': 'fast', 'hellion_dps': 62.0, 'drask_head': False, 'berserker_up': 0.96, 'stagger_up': 0.30, 'adren_stam': 75, 'recycle_up': 0.45, 'wound_up': 0.45, 'aether_rush_up': 0.70, 'pulse_nuke_bonus': 1.04, 'energized_val': 0.03},
    'aether_strikers': {'es': 'Golpeadores de Éter', 'short': 'A-Strikers', 'dmg_type': 'Aplastamiento (Aturdimiento 1.33×) · Sin Herida', 'can_wound': False, 'base_dps': 545, 'hit_rate': 'fast', 'hellion_dps': 72.0, 'drask_head': True, 'berserker_up': 0.96, 'stagger_up': 0.48, 'adren_stam': 55, 'recycle_up': 0.74, 'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.08, 'energized_val': 0.02},
    'hammer': {'es': 'Martillo', 'short': 'Martillo', 'dmg_type': 'Aplastamiento (Aturdimiento 1.33×) · Sin Herida', 'can_wound': False, 'base_dps': 535, 'hit_rate': 'slow', 'hellion_dps': 55.0, 'drask_head': True, 'berserker_up': 0.75, 'stagger_up': 0.52, 'adren_stam': 55, 'recycle_up': 0.38, 'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.06, 'energized_val': 0.0},
    'axe': {'es': 'Hacha', 'short': 'Hacha', 'dmg_type': 'Corte (1.50× partes) · Sin Herida', 'can_wound': False, 'base_dps': 515, 'hit_rate': 'slow', 'hellion_dps': 50.0, 'drask_head': True, 'berserker_up': 0.58, 'stagger_up': 0.42, 'adren_stam': 82, 'recycle_up': 0.42, 'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.11, 'energized_val': 0.05},
    'sword': {'es': 'Espada', 'short': 'Espada', 'dmg_type': 'Corte (1.50× partes) · Sin Herida', 'can_wound': False, 'base_dps': 525, 'hit_rate': 'fast', 'hellion_dps': 68.0, 'drask_head': False, 'berserker_up': 0.92, 'stagger_up': 0.36, 'adren_stam': 72, 'recycle_up': 0.68, 'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.03, 'energized_val': 0.09},
    'ostian_repeaters': {'es': 'Repetidoras Ostianas', 'short': 'Repetidoras', 'dmg_type': 'Disparo (Precisión pura · 0 Herida · 0 Aturdimiento)', 'can_wound': False, 'base_dps': 530, 'hit_rate': 'fast', 'hellion_dps': 75.0, 'drask_head': True, 'berserker_up': 0.98, 'stagger_up': 0.18, 'adren_stam': 10, 'recycle_up': 0.92, 'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.01, 'energized_val': 0.0},
}

LANTERN_META = {
    6: {'en': "Shrike's Zeal", 'es': 'Fervor de Shrike', 'as': 0.15, 'ms': 0.15, 'dur': 10, 'dmg': 0, 'shield': 0, 'stag_bonus': 0.0, 'role': 'Aura +15% AS y +15% MS por 10 s (escala con Fervor hasta +24,7%; clave en Impulso y Tempestad)'},
    7: {'en': "Skarn's Defiance", 'es': 'Rebeldía de Skarn', 'as': 0.0, 'ms': 0.0, 'dur': 10, 'dmg': 2200, 'shield': 300, 'max_shield': 600, 'stag_bonus': 0.0, 'role': 'Escudos (30/s, máx. 600) + 2500 daño Terra (~88% acierto) · clave en Bastión/Galvanizada/seguras'},
    8: {'en': "Broadsides Lantern", 'es': 'Farol de andanada', 'as': 0.0, 'ms': 0.0, 'dur': 1, 'dmg': 2530, 'shield': 0, 'stag_bonus': 0.02, 'role': 'Bomba (2750 daño tras 1 s, ~92% acierto) + Interrupción · mayor daño directo de farol'},
    1: {'en': "Drask's Eye", 'es': 'Ojo de Drask', 'as': 0.0, 'ms': 0.0, 'dur': 1, 'dmg': 2400, 'shield': 0, 'stag_bonus': 0.0, 'role': 'Rayo instantáneo multi-impacto (~2400 daño eléctrico + proc eléctrico)'},
    4: {'en': "Pangar's Shine", 'es': 'Brillo de Pangar', 'as': 0.0, 'ms': 0.0, 'dur': 10, 'dmg': 2125, 'shield': 0, 'stag_bonus': 0.04, 'role': 'Pilar gélido (2500 daño ~85% acierto + ralentización gélida)'},
    2: {'en': "Embermane's Rapture", 'es': 'Bravura de Embermane', 'as': 0.0, 'ms': 0.0, 'dur': 4, 'dmg': 2275, 'shield': 0, 'stag_bonus': 0.0, 'role': 'Bola de fuego (3250 daño tras 4 s; ~70% acierto real si el Behemoth se mueve)'},
    3: {'en': "Koshai's Bloom", 'es': 'Florecimiento de Koshai', 'as': 0.0, 'ms': 0.0, 'dur': 10, 'dmg': 2150, 'shield': 0, 'stag_bonus': 0.0, 'role': 'Desplazamiento + 2250 daño Terra + 15% robo de vida 10 s (bloqueado en Revenant)'},
}

OMNICELL_META = {
    5: {'en': 'Revenant', 'es': 'Aparición (Revenant)'},
    2: {'en': 'Discipline', 'es': 'Disciplina'},
    4: {'en': 'Tempest', 'es': 'Tempestad'},
    1: {'en': 'Bastion', 'es': 'Bastión'},
    6: {'en': 'Artificer', 'es': 'Artificiero'},
    3: {'en': 'Iceborne', 'es': 'Glacial (Iceborne)'},
}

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
    'riftstalker': {'tier': 'S', 'el': 'Umbrío', 'perk': 'Frenesí asesino +3', 'ue': 'Orbes de sombra (+2,25 % daño c/u; se duplica con ≥5 orbes → +22–31 %)', 'verdict': 'Top #1–#2 en armas rápidas; ahorra ranura de Frenesí asesino +3.'},
    'silver_sword': {'tier': 'S', 'el': 'Gélido (Evento 1.12.x)', 'perk': 'Guardián +3 y Galvanizada +3', 'ue': '+50 % Escudos, +30 % Curación, +300 Vida máx. + Duendes gélidos (+60 daño)', 'verdict': 'Solo Espada (1.14.6). BIS absoluto para Espada con Bastión + Galvanizada (39 pts totales).'},
    'frostwulf': {'tier': 'S', 'el': 'Gélido', 'perk': 'Galvanizada +3', 'ue': 'Géiser tras farol (70 daño) + 125 escudos acumulables (máx. 600)', 'verdict': 'Tier S en Bastión + Galvanizada (todas las armas); Tier B en otras omnicélulas.'},
    'sahvyt': {'tier': 'A', 'el': 'Eléctrico', 'perk': 'Pulso +3', 'ue': 'Proyectil bumerán de 325 daño eléctrico multi-impacto (esquivar reduce CD)', 'verdict': 'Muy sólido con Pulso +3; top Eléctrico contra Behemoths Terra.'},
    'hellion': {'tier': 'A', 'el': 'Ígneo', 'perk': 'Dominación +3', 'ue': 'Cada 5.º–15.º golpe inflige +225 daño plano + gran daño ígneo', 'verdict': 'Mejor vínculo Ígneo contra Behemoths Gélidos en todas las armas.'},
    'drask': {'tier': 'A', 'el': 'Eléctrico', 'perk': 'Afinación / Evasión aethérica +3', 'ue': '+30 % daño a Cabezas (Hacha, Martillo, Golpeadores, Repetidoras) o Colas (Espada, Cuchillas, Pica)', 'verdict': 'Tier A en armas de Cabeza (>65 % uptime; incluye versión Thunderdeep con Evasión aethérica +3).'},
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

# --- EXACT LEGAL GEAR SOLVER (PRE-INDEXED & CACHED) ---
ARMOUR_BY_SLOT = defaultdict(list)
ARMOUR_PERK_SLOTS = defaultdict(set)
for aid, a in ARMOURS.items():
    stat = a['stats'][-1]
    perks_map = stat.get('perks', {})
    if not perks_map: continue
    pid = int(next(iter(perks_map.keys())))
    ARMOUR_BY_SLOT[a['type']].append({
        'id': int(aid), 'en': a['name']['en'], 'es': a['name'].get('es', a['name']['en']),
        'perk': pid, 'cell_slot': a['cell'],
    })
    ARMOUR_PERK_SLOTS[PERK_INFO[pid]['en']].add(a['type'])
CELL_ONLY_PERKS = {p for p in PERK_BY_EN if not ARMOUR_PERK_SLOTS[p]}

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
    for l_idx in insight_idxs:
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
        if bt(0):
            w_cells = [rem[i][0] for i in range(6) if not used[i]]
            return (w_cells, assigned, lantern_cell)
    return None

SOLVE_CACHE = {}

def solve_gear_core(bond_id, rem_items_tuple):
    key = (bond_id, rem_items_tuple)
    if key in SOLVE_CACHE: return SOLVE_CACHE[key]
    rem_after_bond = Counter(dict(rem_items_tuple))
    cand_armour = {}
    for slot in ('head', 'torso', 'arms', 'legs'):
        cand = [a for a in ARMOUR_BY_SLOT[slot] if rem_after_bond[a['perk']] > 0]
        if not cand: SOLVE_CACHE[key] = None; return None
        cand_armour[slot] = cand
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
                    for pid, cnt in c4.items():
                        if cnt > 0: need.extend([pid] * cnt)
                    if len(need) != 7: continue
                    m = match_cells_to_slots(need, [h['cell_slot'], t['cell_slot'], ar['cell_slot'], lg['cell_slot']])
                    if m:
                        res = (h, t, ar, lg, m[0], m[1], m[2])
                        SOLVE_CACHE[key] = res
                        return res
    SOLVE_CACHE[key] = None
    return None

def solve_legal_build_for_bond(wtype, target_perks, omni_id, lantern_id, bond_tuple, version='1.14.6', part_opt=None):
    leg, bond, btag = bond_tuple
    if part_opt is None: part_opt = WEAPON_PART_OPTS[wtype][0]
    if version == '1.12.0':
        for pname, val in target_perks.items():
            if val > 0 and pname not in AV_112: return None
    target_counts = Counter()
    for pname, val in target_perks.items():
        if val <= 0: continue
        target_counts[PERK_BY_EN[pname]] = val // 3
    extra_perks = {}
    for bpid, bcnt in bond['perks'].items():
        if target_counts[bpid] >= bcnt: pass
        elif len(bond['perks']) == 2 and bpid == PERK_BY_EN['Guardian']:
            target_counts[bpid] += bcnt
            extra_perks['Guardian'] = 3
        else: return None
    if not any(PERK_INFO[pid]['type'] == 'insight' for pid in target_counts): return None
    rem_after_bond = target_counts.copy()
    for bpid, bcnt in bond['perks'].items(): rem_after_bond[bpid] -= bcnt
    rem_clean = tuple(sorted((pid, cnt) for pid, cnt in rem_after_bond.items() if cnt > 0))
    if sum(cnt for _, cnt in rem_clean) != 11: return None
    solved = solve_gear_core(bond['id'], rem_clean)
    if not solved: return None
    h, t, ar, lg, w_cells, a_cells, l_cell = solved
    nums = [
        8, 0, leg['id'], 1, w_cells[0], w_cells[1],
        part_opt['parts'][0], part_opt['parts'][1], part_opt['parts'][2],
        bond['id'], h['id'], 1, a_cells[0], t['id'], 1, a_cells[1],
        ar['id'], 1, a_cells[2], lg['id'], 1, a_cells[3],
        lantern_id, l_cell, omni_id
    ]
    code = sq.encode(nums)
    final_perks = {k: v for k, v in target_perks.items() if v > 0}
    for ek, ev in extra_perks.items(): final_perks[ek] = final_perks.get(ek, 0) + ev
    return {
        'code': code, 'url': f'https://dauntless-builder.com/reforged/b/{code}',
        'weapon_es': leg['es'], 'bond_es': bond['es'], 'bond_en': bond['en'],
        'bond_tag': btag, 'bond_ue': BOND_UE_DESC[btag]['ue'] if btag in BOND_UE_DESC else '',
        'element': leg['element'], 'armour': [h['es'], t['es'], ar['es'], lg['es']],
        'parts_es': part_opt['es'], 'part_id': part_opt['id'], 'final_perks': final_perks,
    }

# --- MECHANICALLY VERIFIED DPS EVALUATOR ---
def evaluate_build(wtype, perks_dict, omni_id, lantern_id, version='1.14.6', tonics=False, bond_tag='sahvyt', part_opt=None, fast_only=False):
    wp = WEAPON_PROFILES[wtype]
    if part_opt is None: part_opt = WEAPON_PART_OPTS[wtype][0]
    g = perks_dict.get
    p_fire = g('Fire', 0)
    part_raw = 0.0 if (part_opt['full_hp_only'] and (p_fire >= 3 or omni_id == 5)) else part_opt['raw']

    p_omni = g('Omnisurge', 0)
    omni_cd_mult = 0.80 if p_omni >= 6 else (0.89 if p_omni >= 3 else 1.0)
    p_zeal = g('Zeal', 0)
    zeal_mult = 1.65 if p_zeal >= 6 else (1.35 if p_zeal >= 3 else 1.0)

    # Verified Reforged Lantern Charge-Bar Physics (30s base passive -> ~25s active combat = 4.0%/s)
    p_cat = g('Catalyst', 0)
    tonic_eff = 1.0 + (0.60 if p_cat >= 6 else (0.30 if p_cat >= 3 else 0.0)) + (part_opt['tonic_bonus'] if tonics else 0.0)
    charge_rate = 4.0
    if tonics: charge_rate += 1.20 * tonic_eff
    p_aa = g('Aetheric Attunement', 0)
    if p_aa == 3: charge_rate += 0.67
    elif p_aa >= 6: charge_rate += 1.67
    p_ae = g('Aetheric Evasion', 0)
    if p_ae == 3: charge_rate += 1.20
    elif p_ae >= 6: charge_rate += 2.80
    if p_omni >= 6:
        charge_rate += (2.40 if omni_id == 4 else (1.50 if omni_id in (1, 2, 6) else (1.00 if omni_id == 5 else 0.70)))
    lantern_cd = max(8.0, 100.0 / charge_rate)
    lmeta = LANTERN_META[lantern_id]
    lantern_up = min(1.0, lmeta['dur'] / lantern_cd) if lmeta['dur'] > 1 else 1.0

    # Wound & Aether Rush (strictly War Pike & Chain Blades)
    can_wound = wp['can_wound']
    p_rel = g('Relentless', 0)
    if can_wound:
        wound_up = min(0.80, wp['wound_up'] + part_opt['wound_bonus'])
        ar_up = min(0.92, wp['aether_rush_up'] + part_opt['ar_bonus'])
        relentless_mult = 2.0 if p_rel >= 6 else 1.0
        if p_rel >= 3: ar_up = min(0.95, ar_up * 1.25)
    else:
        wound_up = 0.0; ar_up = 0.0; relentless_mult = 1.0

    # Drop & Stamina
    p_drop = g('Drop', 0)
    invig_up = 1.0 if p_drop >= 6 else (0.85 if p_drop >= 3 else (0.72 if wp['adren_stam'] >= 50 else 0.15))

    # Movement Speed (static vs transient for Conservation accuracy)
    static_ms = 0.0
    transient_ms = part_opt['tms']
    p_imp = g('Impulse', 0)
    if p_imp >= 3: static_ms += 0.10
    if p_fire == 3: static_ms += 0.15
    elif p_fire >= 6: static_ms += 0.30
    p_spr = g('Sprinter', 0)
    if p_spr == 3: static_ms += 0.10
    elif p_spr >= 6: static_ms += 0.175

    p_mol = g('Molten', 0)
    if p_mol == 3: transient_ms += 0.074
    elif p_mol >= 6: transient_ms += 0.10
    p_ff = g('Fleet Footed', 0)
    if p_ff == 3: transient_ms += 0.17
    elif p_ff >= 6: transient_ms += 0.2975
    p_inv = g('Invigorated', 0)
    if p_inv == 3: transient_ms += 0.20 * invig_up
    elif p_inv >= 6: transient_ms += 0.50 * invig_up
    p_rd = g('Rushdown', 0)
    if p_rd == 3: transient_ms += 0.04
    elif p_rd >= 6: transient_ms += 0.08
    if lantern_id == 6: transient_ms += 0.15 * zeal_mult * lantern_up
    if ar_up > 0.0: transient_ms += 0.15 * relentless_mult * ar_up
    if omni_id == 4: transient_ms += 0.105
    ms = static_ms + transient_ms

    # Shields
    p_aeg = g('Aegis', 0)
    shield_mult = 1.0 + (0.15 if omni_id == 1 else 0.0) + (0.50 if bond_tag == 'silver_sword' else 0.0) + (0.20 if p_aeg >= 6 else (0.11 if p_aeg >= 3 else 0.0))
    max_shields = 0.0; shield_gen_ps = 0.0
    if omni_id == 1:
        max_shields += 500.0 * shield_mult; shield_gen_ps += 20.0 * shield_mult
    if lantern_id == 7:
        max_shields += min(600.0 * shield_mult, 360.0 * zeal_mult * shield_mult)
        shield_gen_ps += 30.0 * zeal_mult * lantern_up * shield_mult
    if bond_tag == 'frostwulf' or bond_tag == 'skarn':
        max_shields += 450.0 * shield_mult; shield_gen_ps += 18.0 * shield_mult
    elif bond_tag == 'alyra':
        max_shields += 250.0 * shield_mult; shield_gen_ps += 10.0 * shield_mult
    p_fort = g('Fortress', 0)
    if p_fort == 3: max_shields += 240.0 * shield_mult; shield_gen_ps += 7.0 * shield_mult
    elif p_fort >= 6: max_shields += 360.0 * shield_mult; shield_gen_ps += 10.0 * shield_mult
    p_strat = g('Strategist', 0)
    if p_strat == 3: max_shields += 250.0 * shield_mult; shield_gen_ps += 10.0 * shield_mult
    elif p_strat >= 6: max_shields += 400.0 * shield_mult; shield_gen_ps += 17.0 * shield_mult
    p_cons = g('Conservation', 0)
    if p_cons >= 3 and transient_ms >= 0.08:
        cs = min(1.0, transient_ms / 0.25) * shield_mult
        max_shields += (280.0 if p_cons == 3 else 520.0) * cs
        shield_gen_ps += (20.0 if p_cons == 3 else 42.0) * cs

    # Earth cell detonates shields > 200 (flat non-crit detonation, wipes held shields to ~150)
    p_earth = g('Earth', 0)
    earth_dps_base = 0.0
    if p_earth >= 3 and shield_gen_ps > 0.0:
        earth_dps_base = ((shield_gen_ps / 120.0) * 600.0) if p_earth >= 6 else ((shield_gen_ps / 210.0) * 400.0)
        if max_shields > 150.0: max_shields = 150.0

    # Attack Speed (Additive, Hard-Capped at +50%; 2-state mix for Jensen realism)
    as_steady = part_opt['as'] + (0.10 if omni_id == 4 else 0.0)
    as_proc = 0.0
    if p_fire == 3: as_steady += 0.10
    elif p_fire >= 6: as_steady += 0.20
    if tonics: as_steady += 0.15 * tonic_eff
    if p_mol >= 6: as_steady += 0.10
    elif p_mol == 3: as_proc += 0.074
    if g('Grace', 0) >= 6: as_steady += 0.085
    p_ef = g('Evasive Fury', 0)
    if p_ef == 3: as_proc += 0.072
    elif p_ef >= 6: as_proc += 0.135
    p_af = g("Assassin's Frenzy", 0)
    if p_af == 3: as_proc += 0.123
    elif p_af >= 6: as_proc += 0.141
    p_re = g('Reuse', 0)
    if p_re == 3: as_proc += 0.117
    elif p_re >= 6: as_proc += 0.1748
    p_con = g('Conduit', 0)
    if p_con == 3: as_proc += 0.08 * lantern_up
    elif p_con >= 6: as_proc += 0.15 * lantern_up
    if lantern_id == 6: as_proc += 0.15 * zeal_mult * lantern_up
    if ar_up > 0.0: as_proc += 0.15 * relentless_mult * ar_up

    p_red = g('Reduce', 0)
    reduce_pen = 0.30 if p_red >= 6 else (0.15 if p_red >= 3 else 0.0)
    raw_as = as_steady + as_proc - reduce_pen
    as_high = min(0.50, max(-0.40, as_steady + as_proc * 1.08 - reduce_pen))
    as_low  = min(0.50, max(-0.40, as_steady + as_proc * 0.45 - reduce_pen))
    eff_as = 0.78 * as_high + 0.22 * as_low
    as_overcap = max(0.0, raw_as - 0.50)
    as_mult = 1.0 + eff_as

    # Raw Damage Multiplier (Additive bucket)
    raw_dmg = 1.0 + part_raw
    stag_up = min(0.65, wp['stagger_up'] + part_opt['stag_bonus'] + lmeta['stag_bonus'])
    p_pred = g('Predator', 0)
    if p_pred == 3: raw_dmg += 0.119
    elif p_pred >= 6: raw_dmg += 0.2975
    p_ber = g('Berserker', 0)
    if p_ber == 3: raw_dmg += 0.20 * wp['berserker_up']
    elif p_ber >= 6: raw_dmg += 0.35 * wp['berserker_up']
    p_op = g('Overpower', 0)
    if p_op == 3: raw_dmg += 0.20 * stag_up
    elif p_op >= 6: raw_dmg += 0.40 * stag_up
    p_rec = g('Recycle', 0)
    if p_rec == 3: raw_dmg += 0.30 * wp['recycle_up']
    elif p_rec >= 6: raw_dmg += 0.60 * wp['recycle_up']
    if p_red == 3: raw_dmg += 0.20
    elif p_red >= 6: raw_dmg += 0.50
    p_adr = g('Adrenaline', 0)
    if p_adr >= 3:
        p_end = g('Endurance', 0)
        max_stam = 200.0 if p_end >= 6 else (140.0 if p_end >= 3 else 100.0)
        base_miss = max(wp['adren_stam'], 78 if p_drop >= 6 else (45 if p_drop >= 3 else 0))
        miss_stam = base_miss * (max_stam / 100.0)
        raw_dmg += (0.030 if p_adr >= 6 else 0.015) * (miss_stam / 10.0)
    if can_wound:
        p_sav = g('Savagery', 0)
        if p_sav == 3: raw_dmg += 0.40 * wound_up
        elif p_sav >= 6: raw_dmg += 1.00 * wound_up
        raw_dmg += 0.15 * relentless_mult * ar_up
    p_rh = g('Ragehunter', 0)
    if p_rh == 3: raw_dmg += 0.0525
    elif p_rh >= 6: raw_dmg += 0.14
    p_ah = g('Aetherhunter', 0)
    if p_ah == 3: raw_dmg += 0.05
    elif p_ah >= 6: raw_dmg += 0.125
    p_cas = g('Cascade', 0)
    if p_cas == 3: raw_dmg += 0.0625 * lantern_up
    elif p_cas >= 6: raw_dmg += 0.1125 * lantern_up
    p_rg = g('Rage', 0)
    if p_rg >= 3 and p_pred == 0:
        raw_dmg += 0.09 if p_rg >= 6 else 0.05
    p_ten = g('Tenacious', 0)
    if p_ten >= 3:
        p_tgh = g('Tough', 0)
        max_hp = 1100.0 + (500.0 if p_tgh >= 6 else (150.0 if p_tgh >= 3 else 0.0)) + (100.0 if omni_id == 3 else 0.0) + (300.0 if bond_tag == 'silver_sword' else 0.0) - (300.0 if p_ber >= 6 else (150.0 if p_ber >= 3 else 0.0))
        cur_hp = 100.0 if p_fire >= 3 else (max_hp * (0.65 if omni_id == 5 else 0.90))
        raw_dmg += (0.02 if p_ten >= 6 else 0.01) * (cur_hp / 100.0)
    p_en = g('Energized', 0)
    if p_en == 3: raw_dmg += wp['energized_val'] * 0.5
    elif p_en >= 6: raw_dmg += wp['energized_val']
    if tonics: raw_dmg += 0.2025 * tonic_eff
    if omni_id == 5 and p_fire == 0: raw_dmg += 0.192
    elif omni_id == 6: raw_dmg += 0.15 * min(1.0, 15.0 / (20.0 * omni_cd_mult))

    # Weapon Unique Effects (verified per weapon class in weapons.json)
    ue_mult = 1.0; ue_flat_dps = 0.0
    if bond_tag == 'shrowd':
        raw_dmg += 0.44 if p_fire >= 6 else (0.39 if p_fire >= 3 else (0.175 if omni_id == 5 else 0.05))
    elif bond_tag == 'riftstalker':
        raw_dmg += 0.2475 if wp['hit_rate'] == 'fast' else 0.15
    elif bond_tag == 'rezakiri': ue_mult = 1.12
    elif bond_tag == 'hellion': ue_flat_dps = wp['hellion_dps']
    elif bond_tag == 'sahvyt': ue_flat_dps = 85.0
    elif bond_tag == 'frostwulf': ue_flat_dps = 42.0
    elif bond_tag == 'silver_sword': ue_flat_dps = 38.0
    elif bond_tag == 'drask': raw_dmg += 0.195 if wp['drask_head'] else 0.075
    elif bond_tag == 'alyra': ue_flat_dps = 75.0
    elif bond_tag == 'valomyr': ue_flat_dps = 55.0 if p_fire == 0 and omni_id != 5 else 25.0
    elif bond_tag == 'pangar': ue_flat_dps = 42.0
    elif bond_tag == 'phaelanx': ue_flat_dps = 40.0
    elif bond_tag == 'boreus': ue_flat_dps = 32.0
    elif bond_tag == 'skraev': ue_flat_dps = 30.0
    elif bond_tag == 'charrogg': ue_flat_dps = 22.0
    elif bond_tag == 'kharabak': ue_flat_dps = 55.0

    # Critical Strike & Omnicell DPS
    p_cun = g('Cunning', 0); p_pul = g('Pulse', 0); p_gal = g('Galvanized', 0)
    base_cc = part_opt['cc'] + (0.10 if p_cun >= 6 else (0.04 if p_cun == 3 else 0.0))
    base_cd = 0.50 + (0.30 if p_cun >= 6 else 0.0) + (0.15 if p_pul >= 6 else 0.0) + (0.15 if p_gal >= 6 else 0.0)
    if p_imp == 3: base_cd += min(0.50, ms) * 0.8
    elif p_imp >= 6: base_cd += min(0.50, ms) * 2.0
    if omni_id == 2:
        base_cc += 0.08 + 0.50 * min(0.42, 0.25 / omni_cd_mult)
        base_cd += 0.16
    pulse_cc = 0.20 if p_pul >= 6 else (0.125 if p_pul == 3 else 0.0)
    pulse_nb = wp['pulse_nuke_bonus'] if p_pul >= 6 else 1.0

    # Active lantern damage is Item-type (scales with Zeal, does NOT crit or multiply with weapon Predator)
    ldps = (lmeta['dmg'] * zeal_mult) / lantern_cd

    def eval_sh(avg_sh, slam_base):
        cc = base_cc + ((avg_sh / 5000.0) if p_gal >= 6 else ((avg_sh / 10000.0) if p_gal == 3 else 0.0))
        eff_cc = min(1.0, pulse_cc + (1.0 - pulse_cc) * cc)
        crit_mult = (1.0 + eff_cc * base_cd) * pulse_nb
        omni_crit = 1.0 + min(1.0, cc) * base_cd
        wdps = (wp['base_dps'] * part_opt['mult'] * ue_mult * as_mult * raw_dmg * crit_mult) + (ue_flat_dps * raw_dmg * omni_crit) + (earth_dps_base * raw_dmg)
        if omni_id == 5:
            odps = 0.0 if p_fire >= 3 else (3500.0 / (25.0 * (0.88 if p_omni >= 6 else (0.94 if p_omni >= 3 else 1.0)))) * raw_dmg * omni_crit
        elif omni_id == 2:
            odps = (800.0 / (17.0 * omni_cd_mult)) * raw_dmg * omni_crit
        elif omni_id == 4:
            if version == '1.12.0': odps = (450.0 * (1.0 + ms * 5.0) / max(4.2, 5.2 * omni_cd_mult)) * raw_dmg * omni_crit
            else: odps = (450.0 * (1.0 + ms * 3.0) / max(5.8, 7.2 * omni_cd_mult)) * raw_dmg * omni_crit
        elif omni_id == 1:
            odps = slam_base * raw_dmg * omni_crit
        elif omni_id == 3:
            odps = (1100.0 / (40.0 * omni_cd_mult)) * raw_dmg * omni_crit
        else: odps = 0.0
        return wdps + odps + ldps, wdps, odps, eff_cc, avg_sh

    if omni_id == 1 and p_earth == 0:
        b_mult, b_cd = (1.75, 30.0 * omni_cd_mult) if version == '1.12.0' else (2.00, 20.0 * omni_cd_mult)
        r1 = eval_sh(max_shields * 0.92, 0.0)
        r2 = eval_sh(max_shields * 0.55, max_shields * 0.88 * b_mult / b_cd)
        best = r1 if r1[0] >= r2[0] else r2
    else:
        best = eval_sh(max_shields * 0.90, 0.0)

    if fast_only:
        return best[0]

    total_dps, wdps, odps, eff_cc, used_sh = best
    return {
        'total_dps': round(total_dps, 1),
        'weapon_dps': round(wdps, 1),
        'omni_dps': round(odps, 1),
        'lantern_dps': round(ldps, 1),
        'raw_pct': round((raw_dmg - 1.0) * 100, 1),
        'as_pct': round(eff_as * 100, 1),
        'as_overcap': round(as_overcap * 100, 1),
        'ms_pct': round(ms * 100, 1),
        'cc_pct': round(eff_cc * 100, 1),
        'cd_pct': round(base_cd * 100, 1),
        'shields': round(used_sh),
        'bond_tag': bond_tag,
        'glass_cannon': bool(p_fire >= 3 or bond_tag == 'shrowd'),
    }

# --- EXHAUSTIVE COMBINATORIAL BEAM + LEGAL 1-OPT/2-OPT OPTIMIZER ---
ALL_DPS_PERKS = [
    'Predator', 'Berserker', 'Overpower', 'Recycle', 'Adrenaline', 'Endurance',
    'Savagery', 'Relentless', 'Ragehunter', 'Aetherhunter', 'Tenacious', 'Tough',
    'Rage', 'Reduce', 'Earth',
    'Cunning', 'Pulse', 'Impulse', 'Galvanized',
    "Assassin's Frenzy", 'Evasive Fury', 'Reuse', 'Fire', 'Molten', 'Conduit', 'Grace',
    'Fleet Footed', 'Invigorated', 'Drop', 'Sprinter', 'Rushdown',
    'Catalyst', 'Zeal', 'Omnisurge', 'Aetheric Attunement', 'Aetheric Evasion',
    'Energized', 'Cascade',
    'Conservation', 'Fortress', 'Strategist', 'Aegis',
]

SYNERGY_SEEDS_114 = [
    {'Cunning': 6, 'Impulse': 6}, {'Fire': 6, 'Impulse': 6}, {'Savagery': 6, 'Relentless': 6},
    {'Drop': 6, 'Invigorated': 6, 'Adrenaline': 6}, {'Galvanized': 6, 'Conservation': 6},
    {'Impulse': 6, 'Fleet Footed': 6}, {'Cunning': 6, 'Pulse': 6}, {'Adrenaline': 6, 'Endurance': 6},
    {'Zeal': 6, 'Fleet Footed': 6}, {'Omnisurge': 6, 'Fleet Footed': 6}, {'Reduce': 6, 'Fire': 6},
]
SYNERGY_SEEDS_112 = [
    {'Cunning': 6, 'Pulse': 6}, {'Savagery': 6, 'Relentless': 6}, {'Adrenaline': 6, 'Endurance': 6},
    {'Galvanized': 6, 'Cunning': 6}, {'Fleet Footed': 6, 'Invigorated': 6}, {'Fleet Footed': 6, 'Sprinter': 6},
    {'Zeal': 6, 'Fleet Footed': 6}, {'Omnisurge': 6, 'Fleet Footed': 6}, {'Tough': 6, 'Tenacious': 6},
]

def get_active_pool(wtype, omni_id, lantern_id, bond_tag, version, tonics, safe_mode, allow_gc=True, ban_perks=None):
    wp = WEAPON_PROFILES[wtype]
    pool = []
    has_shields = (omni_id == 1 or lantern_id == 7 or bond_tag in ('frostwulf', 'skarn', 'alyra', 'silver_sword'))
    for pname in ALL_DPS_PERKS:
        if ban_perks and pname in ban_perks: continue
        if version == '1.12.0' and pname not in AV_112: continue
        if not wp['can_wound'] and pname in ('Savagery', 'Relentless'): continue
        if not tonics and pname == 'Catalyst': continue
        if wtype == 'ostian_repeaters' and version == '1.12.0' and pname in ('Adrenaline', 'Endurance'): continue
        if (omni_id == 5 or safe_mode or not allow_gc) and pname == 'Fire': continue
        if safe_mode and pname == 'Predator': continue
        if not safe_mode and pname == 'Rage': continue
        if wp['energized_val'] == 0 and pname == 'Energized': continue
        if not has_shields and pname in ('Galvanized', 'Fortress', 'Strategist', 'Aegis', 'Earth', 'Conservation'):
            if not (version == '1.14.6' and pname in ('Galvanized', 'Conservation')): continue
        if omni_id != 4 and version == '1.12.0' and pname in ('Fleet Footed', 'Invigorated', 'Sprinter', 'Rushdown'):
            continue
        pool.append(pname)
    return pool

def cell_only_units(pdict):
    return sum(v // 3 for k, v in pdict.items() if k in CELL_ONLY_PERKS)

def optimize_for_bond_and_omni(wtype, omni_id, bond_tuple, version, tonics, safe_mode, allow_gc=True, ban_perks=None, beam_w=14):
    leg, bond, btag = bond_tuple
    if (not allow_gc or safe_mode) and btag == 'shrowd': return None
    req = {}
    for bpid, bcnt in bond['perks'].items():
        en = PERK_INFO[bpid]['en']
        if len(bond['perks']) == 2 and en == 'Guardian': continue
        req[en] = bcnt * 3
    if version == '1.12.0' and any(k not in AV_112 for k in req): return None
    if not WEAPON_PROFILES[wtype]['can_wound'] and any(k in ('Savagery', 'Relentless') for k in req): return None
    if ban_perks and any(k in ban_perks for k in req): return None

    all_parts = [po for po in WEAPON_PART_OPTS[wtype] if (po['tonic_bonus'] == 0 or tonics)]
    all_lanterns = [6, 7, 8, 1, 4, 2] + ([3] if (safe_mode and omni_id != 5) else [])
    if safe_mode and omni_id not in (1, 3):
        all_lanterns = [7] + ([3] if omni_id != 5 else [])

    # Representative beam archetypes (all 7 lanterns & all specials/mods are tested in polish!)
    if omni_id == 1 or (safe_mode and omni_id not in (1, 3)):
        beam_lanterns = [7]
    elif btag in ('frostwulf', 'skarn', 'silver_sword'):
        beam_lanterns = [7, 6]
    else:
        beam_lanterns = [6, 8]

    beam_parts = [all_parts[0]]
    for po in all_parts[1:]:
        if (po['tonic_bonus'] > 0 and tonics) or (po['tms'] > 0 and (omni_id == 4 or version == '1.14.6')) or (po['wound_bonus'] > 0 and WEAPON_PROFILES[wtype]['can_wound']):
            beam_parts.append(po)
            if len(beam_parts) >= 2: break

    best_overall = None
    seeds = SYNERGY_SEEDS_114 if version == '1.14.6' else SYNERGY_SEEDS_112

    for lid in beam_lanterns:
        pool = get_active_pool(wtype, omni_id, lid, btag, version, tonics, safe_mode, allow_gc, ban_perks)
        pool_set = set(pool) | set(req.keys())
        full_pool = sorted(pool_set)
        for po in beam_parts:
            init_states = [dict(req)]
            for sd in seeds:
                if all(k in pool_set for k in sd):
                    st = dict(req)
                    for k, v in sd.items(): st[k] = max(st.get(k, 0), v)
                    if sum(st.values()) <= 36 and cell_only_units(st) <= 7: init_states.append(st)
                    if tonics and 'Catalyst' in pool_set:
                        st2 = dict(st); st2['Catalyst'] = 6
                        if sum(st2.values()) <= 36 and cell_only_units(st2) <= 7: init_states.append(st2)

            by_units = defaultdict(dict)
            for st in init_states:
                u = sum(st.values()) // 3
                k = tuple(sorted((p, v) for p, v in st.items() if v > 0))
                by_units[u][k] = evaluate_build(wtype, st, omni_id, lid, version, tonics, btag, po, fast_only=True)

            BEAM_W = beam_w
            for u in range(1, 12):
                if not by_units[u]: continue
                top_u = sorted(by_units[u].items(), key=lambda x: x[1], reverse=True)[:BEAM_W]
                rem_u = 12 - u
                for st_tup, _ in top_u:
                    st = dict(st_tup)
                    has_ins = any(p in INSIGHT_PERKS for p in st)
                    co = cell_only_units(st)
                    for pname in full_pool:
                        cur = st.get(pname, 0)
                        if cur >= 6: continue
                        if rem_u == 1 and not has_ins and pname not in INSIGHT_PERKS: continue
                        add_co = 1 if pname in CELL_ONLY_PERKS else 0
                        if co + add_co <= 7:
                            nst = dict(st); nst[pname] = cur + 3
                            nk = tuple(sorted(nst.items()))
                            if nk not in by_units[u + 1]:
                                by_units[u + 1][nk] = evaluate_build(wtype, nst, omni_id, lid, version, tonics, btag, po, fast_only=True)
                        if cur == 0 and rem_u >= 2 and co + 2 * add_co <= 7:
                            if rem_u == 2 and not has_ins and pname not in INSIGHT_PERKS: continue
                            nst2 = dict(st); nst2[pname] = 6
                            nk2 = tuple(sorted(nst2.items()))
                            if nk2 not in by_units[u + 2]:
                                by_units[u + 2][nk2] = evaluate_build(wtype, nst2, omni_id, lid, version, tonics, btag, po, fast_only=True)

            final_cands = sorted(by_units[12].items(), key=lambda x: x[1], reverse=True)
            start = None
            for st_tup, _ in final_cands[:150]:
                st = dict(st_tup)
                g = solve_legal_build_for_bond(wtype, st, omni_id, lid, bond_tuple, version, po)
                if g:
                    dps = evaluate_build(wtype, g['final_perks'], omni_id, lid, version, tonics, btag, po, fast_only=True)
                    start = (dps, st, g, lid, po)
                    break
            if not start:
                # Fallback armor-rich legal seed so non-DPS elemental bonds always converge
                fb_cores = [
                    {'Cunning': 6, 'Predator': 6, 'Pulse': 6, 'Overpower': 6, 'Molten': 6, 'Adrenaline': 3},
                    {'Cunning': 6, 'Predator': 6, 'Savagery': 6, 'Relentless': 6, 'Pulse': 6, 'Molten': 3},
                    {'Cunning': 6, 'Overpower': 6, 'Pulse': 6, 'Adrenaline': 6, 'Molten': 6, 'Endurance': 3},
                ]
                for fbc in fb_cores:
                    if not WEAPON_PROFILES[wtype]['can_wound'] and ('Savagery' in fbc or 'Relentless' in fbc): continue
                    if safe_mode and 'Predator' in fbc: continue
                    st = dict(req)
                    for fk, fv in fbc.items():
                        if fk not in pool_set: continue
                        if sum(st.values()) >= 36: break
                        add_v = min(fv, 36 - sum(st.values()), 6 - st.get(fk, 0))
                        if add_v > 0: st[fk] = st.get(fk, 0) + add_v
                    if sum(st.values()) == 36:
                        g = solve_legal_build_for_bond(wtype, st, omni_id, lid, bond_tuple, version, po)
                        if g:
                            dps = evaluate_build(wtype, g['final_perks'], omni_id, lid, version, tonics, btag, po, fast_only=True)
                            start = (dps, st, g, lid, po)
                            break
            if not start: continue

            # Exhaustive Legal 1-opt (-3/+3), 2-opt (-6/+6 & -3,-3/+6), ALL lanterns & ALL specials/mods polish
            bdps, bst, bg, blid, bpo = start
            improved = True
            while improved:
                improved = False
                for tlid in all_lanterns:
                    for tpo in all_parts:
                        tdps = evaluate_build(wtype, bg['final_perks'], omni_id, tlid, version, tonics, btag, tpo, fast_only=True)
                        if tdps > bdps + 0.05:
                            tg = solve_legal_build_for_bond(wtype, bst, omni_id, tlid, bond_tuple, version, tpo)
                            if tg:
                                bdps, bg, blid, bpo = tdps, tg, tlid, tpo
                                improved = True

                p_pool = sorted(set(get_active_pool(wtype, omni_id, blid, btag, version, tonics, safe_mode, allow_gc, ban_perks)) | set(req.keys()))
                cand_moves = []
                removable = [p for p, v in bst.items() if v > req.get(p, 0)]
                for rem_p in removable:
                    for add_p in p_pool:
                        if add_p == rem_p or bst.get(add_p, 0) >= 6: continue
                        nst = dict(bst)
                        nst[rem_p] -= 3
                        if nst[rem_p] == 0: del nst[rem_p]
                        nst[add_p] = nst.get(add_p, 0) + 3
                        if cell_only_units(nst) > 7 or not any(p in INSIGHT_PERKS for p in nst): continue
                        dps = evaluate_build(wtype, nst, omni_id, blid, version, tonics, btag, bpo, fast_only=True)
                        if dps > bdps + 0.05: cand_moves.append((dps, nst))
                rem6 = [p for p, v in bst.items() if v == 6 and req.get(p, 0) == 0]
                add6 = [p for p in p_pool if bst.get(p, 0) == 0]
                for rp in rem6:
                    for ap in add6:
                        nst = dict(bst); del nst[rp]; nst[ap] = 6
                        if cell_only_units(nst) > 7 or not any(p in INSIGHT_PERKS for p in nst): continue
                        dps = evaluate_build(wtype, nst, omni_id, blid, version, tonics, btag, bpo, fast_only=True)
                        if dps > bdps + 0.05: cand_moves.append((dps, nst))
                rem3 = [p for p, v in bst.items() if v == 3 and req.get(p, 0) == 0]
                for i in range(len(rem3)):
                    for j in range(i + 1, len(rem3)):
                        for ap in add6:
                            nst = dict(bst); del nst[rem3[i]]; del nst[rem3[j]]; nst[ap] = 6
                            if cell_only_units(nst) > 7 or not any(p in INSIGHT_PERKS for p in nst): continue
                            dps = evaluate_build(wtype, nst, omni_id, blid, version, tonics, btag, bpo, fast_only=True)
                            if dps > bdps + 0.05: cand_moves.append((dps, nst))

                cand_moves.sort(key=lambda x: x[0], reverse=True)
                for _, nst in cand_moves[:25]:
                    tg = solve_legal_build_for_bond(wtype, nst, omni_id, blid, bond_tuple, version, bpo)
                    if tg:
                        tdps = evaluate_build(wtype, tg['final_perks'], omni_id, blid, version, tonics, btag, bpo, fast_only=True)
                        if tdps > bdps + 0.05:
                            bdps, bst, bg = tdps, nst, tg
                            improved = True
                            break

            if best_overall is None or bdps > best_overall[0]:
                best_overall = (bdps, bg, blid, bpo)
    return best_overall

def classify_variant(omni_id, lid, fp, ev):
    has_pred = fp.get('Predator', 0) > 0
    has_fire = fp.get('Fire', 0) > 0
    w_share = ev['weapon_dps'] / max(1.0, ev['total_dps'])
    o_share = ev['omni_dps'] / max(1.0, ev['total_dps'])
    if ev['glass_cannon']:
        return '🔥 Glass Cannon (Fuego + Shrowd)' if has_fire else '🔥 Glass Cannon (Shrowd <20% HP)'
    if not has_pred and (ev['shields'] >= 250 or omni_id in (1, 3)):
        if omni_id == 1: return '🛡️ Bastión · Segura (Escudos + Galvanizada)'
        if omni_id == 3: return '❄️ Glacial · Segura (Robo de vida)'
        return '🛡️ Segura sin Depredador (Escudos Skarn)'
    if omni_id == 4:
        if o_share >= 0.36:
            return '⚡ Tempestad · Embestida (Vel. mov. / Omniaumento)'
        if w_share >= 0.68:
            return '🗡️ Tempestad · Combos y Críticos (Daño de arma)'
        return '⚡ Tempestad · Híbrida (Arma + Embestida)'
    if omni_id == 5:
        return '🌑 Aparición (Revenant) · Zarcillos'
    if omni_id == 2:
        return '💥 Disciplina · Críticos y Parrys'
    if omni_id == 1:
        return '🛡️ Bastión · Escudos y Galvanizada'
    if omni_id == 6:
        return '🤖 Artificiero · Marca de daño'
    return '❄️ Glacial · Supervivencia'

def format_build(wt, omni_id, lid, gear, ev):
    fp = gear['final_perks']
    perks_es = [[PERK_INFO[PERK_BY_EN[k]]['es'], v, k] for k, v in sorted(fp.items(), key=lambda kv: (-kv[1], kv[0]))]
    g_out = {k: v for k, v in gear.items() if k != 'final_perks'}
    return {
        'omni_id': omni_id,
        'omni_es': OMNICELL_META[omni_id]['es'],
        'lantern_id': lid,
        'lantern_es': LANTERN_META[lid]['es'],
        'variant_label': classify_variant(omni_id, lid, fp, ev),
        'perks': perks_es,
        'eval': ev,
        'gear': g_out,
    }

def perk_diff_points(b1, b2):
    m1 = {en: v for _, v, en in b1['perks']}
    m2 = {en: v for _, v, en in b2['perks']}
    keys = set(m1) | set(m2)
    return sum(abs(m1.get(k, 0) - m2.get(k, 0)) for k in keys)

def best_for_weapon_omni(wt, oid, ver, tonics, safe_mode=False, force_element=None, allow_gc=True, ban_perks=None, return_top_bonds=1, beam_w=14):
    if force_element:
        btuples = get_bonds_by_tag(wt, None, ver, force_element=force_element)
    else:
        open_tags = ['shrowd', 'rezakiri', 'riftstalker', 'sahvyt', 'hellion', 'drask', 'frostwulf', 'silver_sword', 'alyra']
        if oid == 1: open_tags = ['silver_sword', 'frostwulf', 'skarn', 'alyra', 'rezakiri']
        elif ver == '1.12.0' and oid != 5: open_tags = [t for t in open_tags if t != 'shrowd']
        if ban_perks:
            open_tags = [t for t in ('rezakiri', 'riftstalker', 'sahvyt', 'shrowd') if t in open_tags]
        btuples = []
        for t in open_tags:
            btuples.extend(get_bonds_by_tag(wt, t, ver))

    found = []
    for bt in btuples:
        res = optimize_for_bond_and_omni(wt, oid, bt, ver, tonics, safe_mode, allow_gc=allow_gc, ban_perks=ban_perks, beam_w=beam_w)
        if res:
            _, gear, lid, po = res
            ev = evaluate_build(wt, gear['final_perks'], oid, lid, ver, tonics, gear['bond_tag'], po, fast_only=False)
            found.append(format_build(wt, oid, lid, gear, ev))
    if not found:
        return [] if return_top_bonds > 1 else None
    found.sort(key=lambda b: b['eval']['total_dps'], reverse=True)
    if return_top_bonds == 1:
        return found[0]
    out = []
    seen_bt = set()
    for b in found:
        bt = b['gear']['bond_tag']
        if bt in seen_bt: continue
        seen_bt.add(bt)
        out.append(b)
        if len(out) >= return_top_bonds: break
    return out

def pick_top_variants(cands, max_variants=6):
    cands = [b for b in cands if b is not None]
    cands.sort(key=lambda b: b['eval']['total_dps'], reverse=True)
    if not cands: return []
    top_dps = cands[0]['eval']['total_dps']

    picked = []
    def is_duplicate(b):
        for p in picked:
            if b['gear']['code'] == p['gear']['code']: return True
            same_omni = (b['omni_id'] == p['omni_id'])
            same_gc = (b['eval']['glass_cannon'] == p['eval']['glass_cannon'])
            same_lbl = (b['variant_label'] == p['variant_label'])
            same_bond = (b['gear']['bond_tag'] == p['gear']['bond_tag'])
            pdiff = perk_diff_points(b, p)
            if same_omni and same_gc and same_lbl and pdiff < 12 and same_bond:
                return True
            if same_omni and same_gc and pdiff < 6 and b['lantern_id'] == p['lantern_id']:
                return True
        return False

    # Pass 1: Guarantee diverse key archetypes first (while respecting DPS order!)
    picked.append(cands[0])
    # Ensure best non-GC (standard) build is included
    if cands[0]['eval']['glass_cannon']:
        for b in cands:
            if not b['eval']['glass_cannon'] and not is_duplicate(b):
                picked.append(b); break
    # Ensure best Weapon/Combo-focused build (>=68% weapon DPS) if #1 is Tempest-dash heavy
    if cands[0]['omni_id'] == 4 and (cands[0]['eval']['omni_dps'] / max(1.0, cands[0]['eval']['total_dps'])) >= 0.34:
        for b in cands:
            if (b['eval']['weapon_dps'] / max(1.0, b['eval']['total_dps'])) >= 0.68 and not is_duplicate(b):
                picked.append(b); break
    # Ensure best Safe / No-Predator build (if within 85% of top DPS)
    for b in cands:
        has_pred = any(en == 'Predator' for _, _, en in b['perks'])
        if not has_pred and not b['eval']['glass_cannon'] and (b['eval']['shields'] >= 250 or b['omni_id'] in (1, 3)):
            if b['eval']['total_dps'] >= top_dps * 0.72 and not is_duplicate(b):
                picked.append(b); break
    # Ensure distinct top omnicells (Tempest, Revenant, Discipline)
    for target_oid in (4, 5, 2, 1):
        if len(picked) >= max_variants: break
        if any(p['omni_id'] == target_oid for p in picked): continue
        for b in cands:
            if b['omni_id'] == target_oid and not is_duplicate(b):
                picked.append(b); break
    # Fill remaining slots with highest-DPS distinct variants (e.g. different bond/style within 92% of top)
    for b in cands:
        if len(picked) >= max_variants: break
        if b['eval']['total_dps'] >= top_dps * 0.88 and not is_duplicate(b):
            picked.append(b)

    picked.sort(key=lambda b: b['eval']['total_dps'], reverse=True)
    return picked

def optimize_all():
    t0 = time.time()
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
        print(f'\n================ OPTIMIZING {version} ================', flush=True)
        omni_no_tonics = {str(oid): {} for oid in [5, 2, 4, 1, 6, 3]}

        # Safe builds first (so we can include them directly as safe variants in no_tonics!)
        print(f"  [{version}] Optimizing safe builds...", flush=True)
        for wt in WEAPON_PROFILES:
            best_safe = None
            for oid in [1, 4, 3, 6]:
                b = best_for_weapon_omni(wt, oid, version, tonics=False, safe_mode=True, allow_gc=False)
                if b and (best_safe is None or b['eval']['total_dps'] > best_safe['eval']['total_dps']):
                    best_safe = b
            results['safe_builds'][version][wt] = best_safe

        for mode_key, tonics in [('no_tonics', False), ('with_tonics', True)]:
            results['best_by_weapon'][version][mode_key] = {}
            for wt in WEAPON_PROFILES:
                cands = []
                for oid in [5, 2, 4, 1, 6, 3]:
                    b_list = best_for_weapon_omni(wt, oid, version, tonics, safe_mode=False, allow_gc=True, return_top_bonds=2)
                    if b_list:
                        cands.extend(b_list)
                        if not tonics:
                            omni_no_tonics[str(oid)][wt] = b_list[0]
                    if version == '1.14.6' and (not b_list or b_list[0]['eval']['glass_cannon']):
                        b_std_list = best_for_weapon_omni(wt, oid, version, tonics, safe_mode=False, allow_gc=False, return_top_bonds=2)
                        cands.extend(b_std_list)

                # Explicit Weapon-Combo Tempest variant (without Invigorated/Omnisurge — preserves classic Pulse+Predator combos!)
                b_combo = best_for_weapon_omni(wt, 4, version, tonics, safe_mode=False, allow_gc=False, ban_perks={'Invigorated', 'Omnisurge'}, return_top_bonds=2)
                cands.extend(b_combo)

                # Include the weapon's verified safe build in no_tonics variants so all key options live together!
                if not tonics and results['safe_builds'][version].get(wt):
                    cands.append(results['safe_builds'][version][wt])

                picked = pick_top_variants(cands, max_variants=6)
                results['best_by_weapon'][version][mode_key][wt] = picked
                top = picked[0]
                gc = ' [FUEGO/SHROWD]' if top['eval']['glass_cannon'] else ''
                print(f"  [{version} {mode_key:11s}] {wt:16s} -> {top['eval']['total_dps']:6.1f} DPS ({len(picked)} variantes) | {top['omni_es']:19s} | {top['variant_label']}{gc}", flush=True)

        # Populate best_by_omni directly from already-optimized no_tonics builds!
        for oid in [5, 2, 4, 1, 6, 3]:
            omni_builds = omni_no_tonics[str(oid)]
            avg_dps = round(sum(b['eval']['total_dps'] for b in omni_builds.values()) / len(omni_builds), 1)
            results['best_by_omni'][version][str(oid)] = {
                'omni_id': oid, 'omni_es': OMNICELL_META[oid]['es'], 'avg_dps': avg_dps, 'weapons': omni_builds,
            }

        # By Behemoth Element (+80 Power ≈ ×1.12 real damage!)
        print(f"  [{version}] Optimizing by Behemoth element (6 elements × 7 weapons)...", flush=True)
        for beh_el, einfo in ELEMENT_COUNTERS.items():
            use_el = einfo['use_el']
            results['by_element'][version][beh_el] = {}
            for wt in WEAPON_PROFILES:
                best_el = None
                for oid in [2, 5, 4, 1]:
                    b = best_for_weapon_omni(wt, oid, version, tonics=False, safe_mode=False, force_element=use_el, allow_gc=True, beam_w=16)
                    if b and (best_el is None or b['eval']['total_dps'] > best_el['eval']['total_dps']):
                        best_el = b
                best_el['eval']['elem_dps'] = round(best_el['eval']['total_dps'] * 1.12, 1)
                results['by_element'][version][beh_el][wt] = best_el

    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f'\nSaved {OUT_JSON} in {time.time()-t0:.1f}s! (Gear cache entries: {len(SOLVE_CACHE)})', flush=True)

if __name__ == '__main__':
    optimize_all()
