import json, os, itertools, math
from collections import Counter, defaultdict
from sqids import Sqids

from pathlib import Path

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

# Perk name -> id, id -> info
PERK_BY_EN = {v['name']['en']: int(k) for k, v in PERKS.items()}
PERK_INFO = {int(k): {'en': v['name']['en'], 'es': v['name'].get('es', v['name']['en']), 'type': v['type']} for k, v in PERKS.items()}

# +3 Cell id by perk_id
CELL3_BY_PERK = {}
for k, v in CELLS.items():
    if v['value'] == 3:
        CELL3_BY_PERK[v['perk']] = (int(k), v['slot'])

# Juan's exact 66 available cells in 1.12.0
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

# Excluded event weapons in 1.12.0
EXCLUDED_WEAPONS_112 = {"Silver Sword", "The Silver Sword", "Golden Claws", "The Golden Claws"}

# Weapon profiles (Wiki-verified attack types, hit rates, stamina use, precision, stagger)
WEAPON_PROFILES = {
    'war_pike': {
        'es': 'Pica de Guerra', 'short': 'Pica', 'dmg_type': 'Perforación (Herida 1.33×) + Corte (1.50×)',
        'can_wound': True, 'base_dps': 520,
        'berserker_up': 0.95, 'stagger_up': 0.35, 'adren_stam': 70, 'recycle_up': 0.72,
        'wound_up': 0.55, 'aether_rush_up': 0.80, 'pulse_nuke_bonus': 1.02, 'energized_val': 0.04,
        'parts': [7, 8, 0], # Reckless Leap + Executioner's Spearhead
        'parts_es': ['Salto imprudente', 'Cabeza de lanza de verdugo'],
        'parts_mult': 1.24, # Executioner's Spearhead +6% per wound (avg ~4 wounds = +24%)
    },
    'chain_blades': {
        'es': 'Cuchillas', 'short': 'Cuchillas', 'dmg_type': 'Corte (1.50×) + Perforación en pesados (Herida 1.33×)',
        'can_wound': True, 'base_dps': 510,
        'berserker_up': 0.96, 'stagger_up': 0.30, 'adren_stam': 75, 'recycle_up': 0.45,
        'wound_up': 0.45, 'aether_rush_up': 0.70, 'pulse_nuke_bonus': 1.04, 'energized_val': 0.03,
        'parts': [5, 1, 0], # Reaper's Dance + Hurricane Blades
        'parts_es': ['Danza del segador', 'Hojas de huracán'],
        'parts_mult': 1.18,
    },
    'aether_strikers': {
        'es': 'Golpeadores de Éter', 'short': 'A-Strikers', 'dmg_type': 'Aplastamiento (Aturdimiento 1.33×) · Sin Herida',
        'can_wound': False, 'base_dps': 545,
        'berserker_up': 0.96, 'stagger_up': 0.48, 'adren_stam': 55, 'recycle_up': 0.74,
        'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.07, 'energized_val': 0.02,
        'parts': [3, 2, 0], # Titan's Crash + Cyclonic Strikeplate
        'parts_es': ['Choque del titán', 'Placa de golpe ciclónica'],
        'parts_mult': 1.15,
    },
    'hammer': {
        'es': 'Martillo', 'short': 'Martillo', 'dmg_type': 'Aplastamiento (Aturdimiento 1.33×) · Sin Herida',
        'can_wound': False, 'base_dps': 535,
        'berserker_up': 0.75, 'stagger_up': 0.52, 'adren_stam': 55, 'recycle_up': 0.38,
        'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.06, 'energized_val': 0.0,
        'parts': [5, 6, 0], # Mighty Landbreaker + Antique Clip
        'parts_es': ['Rompetierras poderoso', 'Cargador antiguo'],
        'parts_mult': 1.32, # Mighty Landbreaker (+35% dmg buff with Antique Clip aethercharged!)
    },
    'axe': {
        'es': 'Hacha', 'short': 'Hacha', 'dmg_type': 'Corte (1.50× partes) · Sin Herida',
        'can_wound': False, 'base_dps': 515,
        'berserker_up': 0.58, 'stagger_up': 0.42, 'adren_stam': 82, 'recycle_up': 0.42,
        'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.11, 'energized_val': 0.05,
        'parts': [5, 2, 0], # Grim Onslaught + Overcharged Cylinder
        'parts_es': ['Embate siniestro', 'Cilindro sobrecargado'],
        'parts_mult': 1.25, # 4th Determination stack (+75% vs +50% base)
    },
    'sword': {
        'es': 'Espada', 'short': 'Espada', 'dmg_type': 'Corte (1.50× partes) · Sin Herida',
        'can_wound': False, 'base_dps': 525,
        'berserker_up': 0.92, 'stagger_up': 0.36, 'adren_stam': 72, 'recycle_up': 0.68,
        'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.03, 'energized_val': 0.09,
        'parts': [7, 9, 0], # Avenging Overdrive + Dynamic Bladecore
        'parts_es': ['Sobrecarga vengadora', 'Núcleo de hoja dinámico'],
        'parts_mult': 1.22,
    },
    'ostian_repeaters': {
        'es': 'Repetidoras Ostianas', 'short': 'Repetidoras', 'dmg_type': 'Disparo (Precisión pura · 0 Herida · 0 Aturdimiento)',
        'can_wound': False, 'base_dps': 530,
        'berserker_up': 0.98, 'stagger_up': 0.18, 'adren_stam': 10, 'recycle_up': 0.92,
        'wound_up': 0.0, 'aether_rush_up': 0.0, 'pulse_nuke_bonus': 1.01, 'energized_val': 0.0,
        'parts': [7, 9, 15], # Marksman Chamber + Captain's Grip + Precision Sights
        'parts_es': ['Cámara de tirador', 'Empuñadura de capitán', 'Miras de precisión'],
        'parts_mult': 1.26, # Marksman mark + Captain's Grip AS + Precision Sights
        'innate_as': 0.1125, # Captain's Grip +15% AS (~75% uptime)
    }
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

def evaluate_build(wtype, perks_dict, omni_id, lantern_id, version='1.14.6', tonics=False, bond_bonus=None):
    """
    Exact Dauntless Reforged DPS model grounded in Wiki formulas + Builder DB numbers.
    Returns dict with total DPS and full breakdown.
    """
    wp = WEAPON_PROFILES[wtype]
    p = lambda name: perks_dict.get(name, 0)

    # 1. Shields (for Bastion & Galvanized)
    shields = 0
    if omni_id == 1: # Bastion
        shields += 500 * 1.15
    if lantern_id == 7: # Skarn's Defiance
        shields += 450 * (1.15 if omni_id == 1 else 1.0)
    if bond_bonus == 'frostwulf':
        shields += 250 * (1.15 if omni_id == 1 else 1.0)
    elif bond_bonus == 'skarn':
        shields += 300 * (1.15 if omni_id == 1 else 1.0)
    if p('Conservation') >= 3:
        shields += 200 if p('Conservation') == 3 else 400

    # 2. Lantern uptime
    # Base CD 30s, accelerated by weapon hits to ~18s effective
    lantern_cd = 18.0
    if tonics:
        # Aetherdrive Tonic (+100% recharge -> +160% with Catalyst +6)
        aether_mult = 1.0 + (1.60 if p('Catalyst') >= 6 else (1.30 if p('Catalyst') >= 3 else 1.0))
        lantern_cd = lantern_cd / (0.65 + 0.35 * aether_mult)
    if p('Aetheric Attunement') == 3:
        lantern_cd /= 1.15
    elif p('Aetheric Attunement') >= 6:
        lantern_cd /= 1.35
    if p('Omnisurge') >= 6:
        lantern_cd *= 0.72
    lantern_up = min(1.0, LANTERN_META[lantern_id]['dur'] / lantern_cd) if LANTERN_META[lantern_id]['dur'] > 1 else 1.0
    zeal_mult = 1.65 if p('Zeal') >= 6 else (1.35 if p('Zeal') >= 3 else 1.0)

    # 3. Wound & Aether Rush (STRICTLY ONLY War Pike & Chain Blades, unless Acidic >= 3!)
    can_wound = wp['can_wound'] or (p('Acidic') >= 3)
    wound_up = wp['wound_up'] if wp['can_wound'] else (0.30 if p('Acidic') >= 3 else 0.0)
    ar_up = wp['aether_rush_up'] if wp['can_wound'] else (0.45 if p('Acidic') >= 3 else 0.0)
    relentless_mult = 2.0 if p('Relentless') >= 6 else 1.0
    if p('Relentless') >= 3 and ar_up > 0:
        ar_up = min(0.95, ar_up * 1.25)

    # 4. Movement Speed (for Impulse & Tempest!)
    ms = 0.0
    if p('Impulse') >= 3: ms += 0.10
    if p('Fire') == 3: ms += 0.15
    elif p('Fire') >= 6: ms += 0.30
    if p('Molten') == 3: ms += 0.10 * 0.74
    elif p('Molten') >= 6: ms += 0.10
    if p('Fleet Footed') == 3: ms += 0.20 * 0.85
    elif p('Fleet Footed') >= 6: ms += 0.35 * 0.85
    if p('Invigorated') == 3: ms += 0.20 * (0.75 if wp['adren_stam'] >= 50 else 0.15)
    elif p('Invigorated') >= 6: ms += 0.50 * (0.75 if wp['adren_stam'] >= 50 else 0.15)
    if p('Sprinter') == 3: ms += 0.10
    elif p('Sprinter') >= 6: ms += 0.175
    if lantern_id == 6: # Shrike's Zeal
        ms += 0.15 * zeal_mult * lantern_up
    if ar_up > 0:
        ms += 0.15 * relentless_mult * ar_up
    if omni_id == 4: # Tempest Velocity stacks (avg ~3.5 stacks × 3%)
        ms += 0.105

    # 5. Attack Speed (Additive, HARD-CAPPED at +50%!)
    raw_as = wp.get('innate_as', 0.0)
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
    if lantern_id == 6:
        raw_as += 0.15 * zeal_mult * lantern_up
    if ar_up > 0:
        raw_as += 0.15 * relentless_mult * ar_up
    if tonics:
        # Blitz Tonic: +15% AS (+24% with Catalyst +6, +19.5% with Catalyst +3)
        blitz = 0.15 * (1.60 if p('Catalyst') >= 6 else (1.30 if p('Catalyst') >= 3 else 1.0))
        raw_as += blitz
    eff_as = min(0.50, raw_as)
    as_overcap = max(0.0, raw_as - 0.50)
    as_mult = 1.0 + eff_as

    # 6. Raw Damage Multiplier (Additive bucket!)
    raw_dmg = 1.0
    if p('Predator') == 3: raw_dmg += 0.14 * 0.85
    elif p('Predator') >= 6: raw_dmg += 0.35 * 0.85
    if p('Berserker') == 3: raw_dmg += 0.20 * wp['berserker_up']
    elif p('Berserker') >= 6: raw_dmg += 0.35 * wp['berserker_up']
    if p('Overpower') == 3: raw_dmg += 0.20 * wp['stagger_up']
    elif p('Overpower') >= 6: raw_dmg += 0.40 * wp['stagger_up']
    if p('Recycle') == 3: raw_dmg += 0.30 * wp['recycle_up']
    elif p('Recycle') >= 6: raw_dmg += 0.60 * wp['recycle_up']
    # Adrenaline + Endurance
    max_stam = 100 + (100 if p('Endurance') >= 6 else (40 if p('Endurance') >= 3 else 0))
    miss_stam = wp['adren_stam'] * (max_stam / 100.0)
    if p('Adrenaline') == 3: raw_dmg += 0.015 * (miss_stam / 10.0)
    elif p('Adrenaline') >= 6: raw_dmg += 0.030 * (miss_stam / 10.0)
    # Savagery (STRICTLY gated by can_wound!)
    if can_wound:
        if p('Savagery') == 3: raw_dmg += 0.40 * wound_up
        elif p('Savagery') >= 6: raw_dmg += 1.00 * wound_up
    # Aether Rush raw dmg
    if ar_up > 0:
        raw_dmg += 0.15 * relentless_mult * ar_up
    if p('Ragehunter') == 3: raw_dmg += 0.15 * 0.35
    elif p('Ragehunter') >= 6: raw_dmg += 0.40 * 0.35
    if p('Aetherhunter') == 3: raw_dmg += 0.20 * 0.25
    elif p('Aetherhunter') >= 6: raw_dmg += 0.50 * 0.25
    if p('Rage') >= 3: raw_dmg += 0.20 * (0.45 if p('Rage') >= 6 else 0.25)
    # Tenacious
    max_hp = 1100 + (500 if p('Tough') >= 6 else (150 if p('Tough') >= 3 else 0)) + (100 if omni_id == 3 else 0)
    max_hp -= (300 if p('Berserker') >= 6 else (150 if p('Berserker') >= 3 else 0))
    cur_hp = max_hp * (0.65 if omni_id == 5 else 0.90)
    if p('Tenacious') == 3: raw_dmg += 0.01 * (cur_hp / 100.0)
    elif p('Tenacious') >= 6: raw_dmg += 0.02 * (cur_hp / 100.0)
    # Energized (Sword/Axe/Pike meter speed)
    if p('Energized') == 3: raw_dmg += wp['energized_val'] * 0.5
    elif p('Energized') >= 6: raw_dmg += wp['energized_val']
    # Tonics: Frenzy Tonic (+15% base, +30% enraged -> ~20.25% avg)
    if tonics:
        frenzy = 0.2025 * (1.60 if p('Catalyst') >= 6 else (1.30 if p('Catalyst') >= 3 else 1.0))
        raw_dmg += frenzy
    # Omnicell raw dmg buffs
    if omni_id == 5: # Revenant Void Energy (~6 orbs × 4% = +24% for 21s / 25s)
        raw_dmg += 0.24 * 0.80
    elif omni_id == 6: # Artificer Behemoth mark (+15% for 15s / 20s)
        raw_dmg += 0.15 * 0.75
    # Bond UE raw/flat bonus
    if bond_bonus == 'riftstalker':
        raw_dmg += 0.15 # avg orbs
    elif bond_bonus == 'hellion':
        raw_dmg += 0.11 # flat blaze hit + proc
    elif bond_bonus == 'sahvyt':
        raw_dmg += 0.10 # pulse shock dmg
    elif bond_bonus == 'rezakiri':
        raw_dmg += 0.10 # 10% double hit
    elif bond_bonus == 'frostwulf':
        raw_dmg += 0.06 # geyser dmg

    # 7. Critical Strike Multiplier
    cc = 0.0
    cd = 0.50 # Base crit is 1.50x (+50%)
    if p('Cunning') == 3: cc += 0.04
    elif p('Cunning') >= 6: cc += 0.10; cd += 0.30
    pulse_cc = 0.0
    if p('Pulse') == 3: pulse_cc = 0.125
    elif p('Pulse') >= 6: pulse_cc = 0.20; cd += 0.15
    if p('Galvanized') == 3: cc += (shields / 100.0) * 0.01
    elif p('Galvanized') >= 6: cc += (shields / 50.0) * 0.01; cd += 0.15
    if p('Impulse') == 3:
        cd += min(0.50, ms) / 0.05 * 0.04
    elif p('Impulse') >= 6:
        cd += min(0.50, ms) / 0.05 * 0.10 # Up to +100% crit dmg at +50% MS!
    # Discipline crit passive + parry stacks + Disciplined state (4 parries × 17s = 68s ramp -> ~20% avg hunt uptime)
    if omni_id == 2:
        cc += 0.08
        cd += 0.08 + 0.08 # avg ~2.0 Flaming Fist stacks (+8% CD)
        cc += 0.50 * 0.20 # Disciplined state (~20% avg uptime in standard hunts)
    # Effective crit chance (Pulse guarantees every 5th weapon hit, non-redundant with random CC)
    eff_cc = min(1.0, pulse_cc + (1.0 - pulse_cc) * cc)
    crit_mult = 1.0 + eff_cc * cd
    if p('Pulse') >= 6:
        crit_mult *= wp['pulse_nuke_bonus']

    # 8. Weapon DPS
    weapon_dps = wp['base_dps'] * wp['parts_mult'] * as_mult * raw_dmg * crit_mult

    # 9. Omnicell Active DPS (scales with raw_dmg and non-Pulse crit!)
    omni_crit = 1.0 + min(1.0, cc) * cd
    omni_cd_mult = 0.80 if p('Omnisurge') >= 6 else (0.89 if p('Omnisurge') >= 3 else 1.0)
    omni_dps = 0.0
    if omni_id == 5: # Revenant: 5 tendrils × 700 = 3500 every ~25s (21s state + 4s gap)
        cycle = 25.0 * (0.88 if p('Omnisurge') >= 6 else 1.0)
        omni_dps = (3500.0 / cycle) * raw_dmg * omni_crit
    elif omni_id == 2: # Discipline parry punch: 800 blaze every 17s
        omni_dps = (800.0 / (17.0 * omni_cd_mult)) * raw_dmg * omni_crit
    elif omni_id == 4: # Tempest dash!
        # 1.12.0: +5% per 1% MS, 4s CD!  1.14.6: +3% per 1% MS, 6s CD!
        if version == '1.12.0':
            t_mult = 1.0 + (ms * 100.0) * 0.05
            t_cd = max(4.0, 5.5) * omni_cd_mult # practical dash cycle ~5.5s (4s CD + dodge)
        else:
            t_mult = 1.0 + (ms * 100.0) * 0.03
            t_cd = max(6.0, 7.5) * omni_cd_mult
        omni_dps = (450.0 * t_mult / t_cd) * raw_dmg * omni_crit
    elif omni_id == 1: # Bastion slam!
        if version == '1.12.0':
            b_mult, b_cd = 1.75, 30.0 * omni_cd_mult
        else:
            b_mult, b_cd = 2.00, 20.0 * omni_cd_mult
        omni_dps = (shields * b_mult / b_cd) * raw_dmg * omni_crit
    elif omni_id == 3: # Iceborne lance: ~1100 avg / 40s
        omni_dps = (1100.0 / (40.0 * omni_cd_mult)) * raw_dmg * omni_crit
    elif omni_id == 6: # Artificer: no direct active dmg (already counted +15% mark!)
        omni_dps = 0.0

    # 10. Lantern Direct DPS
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
    }

# --- EXACT LEGAL GEAR SOLVER ---
# Pre-index armours by slot
ARMOUR_BY_SLOT = defaultdict(list)
for aid, a in ARMOURS.items():
    # Power-surged (+3) innate perk
    stat = a['stats'][-1]
    perks_map = stat.get('perks', {})
    if not perks_map: continue
    pid = int(next(iter(perks_map.keys())))
    ARMOUR_BY_SLOT[a['type']].append({
        'id': int(aid),
        'en': a['name']['en'],
        'es': a['name'].get('es', a['name']['en']),
        'perk': pid,
        'cell_slot': a['cell'],
    })

# Pre-index legendary weapons & their best bonds per weapon type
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
            pid = int(next(iter(perks_map.keys())))
            BONDS_BY_WTYPE_EL[(wt, el)].append({
                'id': int(wid), 'en': w['name']['en'], 'es': w['name'].get('es', w['name']['en']),
                'perk': pid, 'element': el
            })

def get_preferred_bonds(wtype, version='1.14.6'):
    """Returns ordered list of (legendary, bond, bond_tag) for a weapon type."""
    # Priority bond keywords: Sahvyt (Pulse), Frostwülf (Galvanized), Hellion (Overpower), Riftstalker (Wild/Aetheric), Rezakiri (Cunning), Kharabak (Bladestorm)
    prio_tags = [
        ('shock', 'Sahvyt', 'sahvyt'),
        ('frost', 'Frostw', 'frostwulf'),
        ('blaze', 'Inferno', 'hellion'),
        ('blaze', 'Hellion', 'hellion'),
        ('radiant', 'Dawn', 'rezakiri'),
        ('radiant', 'Reza', 'rezakiri'),
        ('umbral', 'Stalker', 'riftstalker'),
        ('umbral', 'Rift', 'riftstalker'),
        ('terra', 'Skarn', 'skarn'),
        ('terra', 'Kharabak', 'kharabak'),
    ]
    out = []
    seen = set()
    leg_by_el = {l['element']: l for l in LEGENDARIES[wtype]}
    for el, kw, tag in prio_tags:
        if el not in leg_by_el: continue
        for b in BONDS_BY_WTYPE_EL[(wtype, el)]:
            if version == '1.12.0' and b['en'] in EXCLUDED_WEAPONS_112:
                continue
            if kw.lower() in b['en'].lower() and b['id'] not in seen:
                seen.add(b['id'])
                out.append((leg_by_el[el], b, tag))
    # Add remaining valid bonds as fallback
    for el, leg in leg_by_el.items():
        for b in BONDS_BY_WTYPE_EL[(wtype, el)]:
            if version == '1.12.0' and b['en'] in EXCLUDED_WEAPONS_112:
                continue
            if b['id'] not in seen:
                seen.add(b['id'])
                out.append((leg, b, el))
    return out

def match_cells_to_slots(need_perks, armor_slots):
    """
    need_perks: list of 7 perk_ids (each +3) to place into:
      - 2 prismatic weapon slots (accept any cell)
      - 1 insight lantern slot (MUST be insight!)
      - 4 armor_slots (each has specific slot type)
    Returns (weapon_cells[2], armor_cells[4], lantern_cell) or None.
    """
    # Map each perk_id to (cell_id, slot_type)
    items = []
    for pid in need_perks:
        if pid not in CELL3_BY_PERK:
            return None
        items.append(CELL3_BY_PERK[pid]) # (cid, stype)

    # 1. Pick one insight cell for lantern
    insight_idxs = [i for i, (_, st) in enumerate(items) if st == 'insight']
    if not insight_idxs:
        return None
    l_idx = insight_idxs[0]
    lantern_cell = items[l_idx][0]
    rem = [items[i] for i in range(len(items)) if i != l_idx] # 6 cells left

    # 2. Match 4 of the 6 cells to the 4 armor_slots; remaining 2 go to prismatic weapon!
    # Backtracking over 4 slots (tiny: at most 6*5*4*3 = 360)
    used = [False] * 6
    assigned = [0] * 4
    def bt(s_idx):
        if s_idx == 4:
            return True
        req = armor_slots[s_idx]
        for i in range(6):
            if not used[i] and rem[i][1] == req:
                used[i] = True
                assigned[s_idx] = rem[i][0]
                if bt(s_idx + 1):
                    return True
                used[i] = False
        return False

    if not bt(0):
        return None
    w_cells = [rem[i][0] for i in range(6) if not used[i]]
    return (w_cells, assigned, lantern_cell)

def solve_legal_build(wtype, target_perks, omni_id, lantern_id, version='1.14.6', prefer_tag=None):
    """
    Finds a 100% LEGAL armor + legendary weapon + bond + cells combination for target_perks
    (dict of {perk_en: 3 or 6}, summing to 36).
    Returns dict with encoded Sqids URL and exact gear names, or None if impossible.
    """
    # Verify all perks allowed in version
    if version == '1.12.0':
        for pname in target_perks:
            if pname not in AV_112:
                return None

    target_counts = Counter()
    for pname, val in target_perks.items():
        if val <= 0: continue
        pid = PERK_BY_EN[pname]
        target_counts[pid] = val // 3 # 1 for +3, 2 for +6
    if sum(target_counts.values()) != 12:
        return None

    # Ensure at least one insight perk exists (required by lantern slot!)
    has_insight = any(PERK_INFO[pid]['type'] == 'insight' for pid in target_counts)
    if not has_insight:
        return None

    bonds = get_preferred_bonds(wtype, version)
    if prefer_tag:
        bonds.sort(key=lambda x: 0 if x[2] == prefer_tag else 1)

    # Filter armours per slot to those whose innate perk is in target_counts
    cand_armour = {}
    for slot in ('head', 'torso', 'arms', 'legs'):
        cand_armour[slot] = [a for a in ARMOUR_BY_SLOT[slot] if a['perk'] in target_counts]
        if not cand_armour[slot]:
            return None

    wp = WEAPON_PROFILES[wtype]
    for leg, bond, btag in bonds[:18]:
        if bond['perk'] not in target_counts:
            continue
        # Search armor combos
        for h in cand_armour['head']:
            c1 = target_counts.copy()
            c1[bond['perk']] -= 1
            if c1[h['perk']] <= 0: continue
            c1[h['perk']] -= 1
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
                            need.extend([pid] * cnt)
                        if len(need) != 7: continue
                        m = match_cells_to_slots(need, [h['cell_slot'], t['cell_slot'], ar['cell_slot'], lg['cell_slot']])
                        if m:
                            w_cells, a_cells, l_cell = m
                            nums = [
                                8, 0,
                                leg['id'], 1, w_cells[0], w_cells[1],
                                wp['parts'][0], wp['parts'][1], wp['parts'][2],
                                bond['id'],
                                h['id'], 1, a_cells[0],
                                t['id'], 1, a_cells[1],
                                ar['id'], 1, a_cells[2],
                                lg['id'], 1, a_cells[3],
                                lantern_id, l_cell,
                                omni_id
                            ]
                            code = sq.encode(nums)
                            return {
                                'code': code,
                                'url': f'https://dauntless-builder.com/reforged/b/{code}',
                                'weapon_es': leg['es'],
                                'bond_es': bond['es'],
                                'bond_en': bond['en'],
                                'bond_tag': btag,
                                'element': leg['element'],
                                'armour': [h['es'], t['es'], ar['es'], lg['es']],
                                'parts_es': wp['parts_es'],
                            }
    return None

# --- CANDIDATE BUILD GENERATOR ---
def generate_candidates(wtype, omni_id, version='1.14.6', tonics=False, safe_mode=False):
    """Generates smart, mechanic-accurate candidate perk combos (summing to 36 pts) + lantern."""
    wp = WEAPON_PROFILES[wtype]
    cands = [] # list of (perks_dict, lantern_id, prefer_bond_tag, label)

    # Choose best lanterns to test for each omnicell
    if omni_id == 1: # Bastion
        lanterns = [7] # Skarn's Defiance
    elif omni_id == 4: # Tempest
        lanterns = [6, 1] # Shrike's Zeal (+MS/+AS!) or Drask
    elif omni_id == 5: # Revenant
        lanterns = [7, 6, 1] # Skarn (safety+dmg), Shrike (AS/MS), Drask (burst)
    else:
        lanterns = [6, 1, 7] # Shrike, Drask, Skarn

    # Insight perk choices (remember: lantern slot ALWAYS requires at least one +3 Insight perk!)
    if tonics:
        insight_opts = [
            {'Catalyst': 6},
            {'Catalyst': 6, 'Reuse': 3} if version == '1.14.6' else {'Catalyst': 6, 'Molten': 3},
        ]
    else:
        if version == '1.14.6':
            insight_opts = [
                {'Reuse': 3, 'Molten': 3},
                {'Reuse': 6},
                {'Molten': 6},
                {'Molten': 3},
                {'Reuse': 3},
                {'Omnisurge': 6},
                {'Zeal': 6},
                {'Energized': 3, 'Molten': 3} if wtype == 'sword' else {'Reuse': 3, 'Molten': 3},
            ]
        else:
            insight_opts = [
                {'Molten': 3},
                {'Molten': 6},
                {'Aetheric Attunement': 3},
                {'Conduit': 3},
                {'Omnisurge': 6},
                {'Energized': 6} if wtype == 'sword' else {'Molten': 3},
            ]

    # Core damage/crit templates per version & playstyle
    if version == '1.14.6':
        if omni_id == 1: # Bastion Shield-Crit
            cores = [
                {'Galvanized': 6, 'Cunning': 6, 'Impulse': 6, 'Predator': 6, 'Berserker': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Impulse': 6, 'Overpower': 6, 'Berserker': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Impulse': 6, 'Recycle': 6, 'Predator': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Pulse': 6, 'Tenacious': 6, 'Tough': 6},
            ]
        elif omni_id == 4: # Tempest Move Speed + Impulse
            cores = [
                {'Impulse': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Fleet Footed': 6},
                {'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Fleet Footed': 6},
                {'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Invigorated': 6},
                {'Impulse': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Invigorated': 6},
                {'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Recycle': 6, 'Fleet Footed': 6},
            ]
        else:
            cores = [
                {'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Fire': 6},
                {'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Recycle': 6, 'Fire': 6},
                {'Impulse': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6},
                {'Impulse': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Recycle': 6},
                {'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Overpower': 6},
                {'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Evasive Fury': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6, 'Recycle': 6},
                {'Impulse': 6, 'Cunning': 6, 'Predator': 6, 'Adrenaline': 6, 'Endurance': 6},
                {'Impulse': 6, 'Pulse': 6, 'Predator': 6, 'Adrenaline': 6, 'Overpower': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Overpower': 6, 'Berserker': 6},
            ]
            if wp['can_wound']:
                cores += [
                    {'Savagery': 6, 'Relentless': 6, 'Impulse': 6, 'Cunning': 6, 'Predator': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Impulse': 6, 'Pulse': 6, 'Predator': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Impulse': 6, 'Cunning': 6, 'Berserker': 6},
                ]
    else: # 1.12.0 (NO Gauntlet cells!)
        if omni_id == 1: # Bastion 1.12.0
            cores = [
                {'Galvanized': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Evasive Fury': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Overpower': 6, 'Predator': 6, 'Berserker': 6},
                {'Galvanized': 6, 'Cunning': 6, 'Tenacious': 6, 'Overpower': 6, 'Evasive Fury': 6},
            ]
        elif omni_id == 4: # Tempest 1.12.0 (+5% per 1% MS, 4s CD -> MS is HUGE!)
            cores = [
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Fleet Footed': 6, 'Berserker': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Invigorated': 6, 'Berserker': 6},
                {'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Fleet Footed': 6, 'Overpower': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6, 'Evasive Fury': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Adrenaline': 6, 'Invigorated': 6},
            ]
            if wp['can_wound']:
                cores += [
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Predator': 6, 'Fleet Footed': 6},
                ]
        else:
            cores = [
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6, 'Evasive Fury': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6, 'Overpower': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Adrenaline': 6, 'Endurance': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Adrenaline': 6, 'Overpower': 6},
                {'Cunning': 6, 'Pulse': 6, 'Predator': 6, 'Overpower': 6, 'Evasive Fury': 6},
                {'Cunning': 6, 'Predator': 6, 'Berserker': 6, 'Overpower': 6, 'Evasive Fury': 6},
                {'Cunning': 6, 'Pulse': 6, 'Overpower': 6, 'Berserker': 6, 'Adrenaline': 6},
                {'Cunning': 6, 'Pulse': 6, 'Tenacious': 6, 'Tough': 6, 'Overpower': 6},
            ]
            if wp['can_wound']:
                cores += [
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Pulse': 6, 'Predator': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Predator': 6, 'Berserker': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Cunning': 6, 'Pulse': 6, 'Berserker': 6},
                    {'Savagery': 6, 'Relentless': 6, 'Pulse': 6, 'Predator': 6, 'Berserker': 6},
                ]

    # Split fillers (+3 slots)
    fillers_3 = [
        {"Assassin's Frenzy": 3},
        {"Berserker": 3},
        {"Evasive Fury": 3},
        {"Overpower": 3},
        {"Adrenaline": 3},
        {"Parasitic": 3},
    ]

    seen_keys = set()
    for core in cores:
        if safe_mode and 'Predator' in core:
            # Swap Predator for Overpower or Tenacious
            core = dict(core)
            del core['Predator']
            core['Overpower' if 'Overpower' not in core else 'Tenacious'] = 6
        if safe_mode and 'Fire' in core:
            continue

        for ins in insight_opts:
            # Merge core + ins (adjust to 36 points)
            base = dict(core)
            for k, v in ins.items():
                base[k] = max(base.get(k, 0), v)
            tot = sum(base.values())
            variants = []
            if tot == 36:
                variants.append(base)
            elif tot == 33:
                for f in fillers_3:
                    v = dict(base)
                    fk, fv = next(iter(f.items()))
                    if v.get(fk, 0) + fv <= 6:
                        v[fk] = v.get(fk, 0) + fv
                        if sum(v.values()) == 36:
                            variants.append(v)
            elif tot == 39:
                # Trim one +6 non-insight perk to +3
                for k in list(base.keys()):
                    if k in ins or base[k] != 6: continue
                    if k in ('Impulse', 'Cunning', 'Savagery', 'Relentless', 'Galvanized'): continue
                    v = dict(base); v[k] = 3
                    variants.append(v)

            for v in variants:
                # Filter out silly combos (e.g. Adrenaline on Repeaters)
                if wtype == 'ostian_repeaters' and ('Adrenaline' in v or 'Endurance' in v):
                    continue
                if not wp['can_wound'] and ('Savagery' in v or 'Relentless' in v):
                    continue
                for lid in lanterns:
                    key = (tuple(sorted(v.items())), lid)
                    if key in seen_keys: continue
                    seen_keys.add(key)
                    ptag = 'frostwulf' if omni_id == 1 else ('sahvyt' if 'Pulse' in v else 'hellion')
                    cands.append((v, lid, ptag))
    return cands

def optimize_all():
    results = {
        'weapons': {wt: {'es': wp['es'], 'short': wp['short'], 'dmg_type': wp['dmg_type'], 'can_wound': wp['can_wound'], 'parts_es': wp['parts_es']} for wt, wp in WEAPON_PROFILES.items()},
        'lanterns': {str(k): v for k, v in LANTERN_META.items()},
        'omnicells': {str(k): v for k, v in OMNICELL_META.items()},
        'av_112': sorted(list(AV_112)),
        'best_by_weapon': {'1.14.6': {}, '1.12.0': {}},
        'best_by_omni': {'1.14.6': {}, '1.12.0': {}},
        'safe_builds': {'1.14.6': {}, '1.12.0': {}},
    }

    for version in ('1.14.6', '1.12.0'):
        print(f'\n================ OPTIMIZING {version} ================')
        # 1. Best per weapon (no tonics & with tonics) across all omnicells
        for mode_key, tonics in [('no_tonics', False), ('with_tonics', True)]:
            results['best_by_weapon'][version][mode_key] = {}
            for wt in WEAPON_PROFILES:
                scored = []
                for omni_id in [5, 2, 4, 1, 6, 3]:
                    cands = generate_candidates(wt, omni_id, version, tonics, safe_mode=False)
                    for perks_d, lid, ptag in cands:
                        ev = evaluate_build(wt, perks_d, omni_id, lid, version, tonics, ptag)
                        scored.append((ev['total_dps'], perks_d, omni_id, lid, ptag, ev))
                scored.sort(key=lambda x: x[0], reverse=True)
                # Find top 3 distinct legal builds (different omnicell or perk core)
                picked = []
                seen_omnis = set()
                for dps, perks_d, omni_id, lid, ptag, ev in scored[:120]:
                    if omni_id in seen_omnis and len(picked) >= 1:
                        continue
                    gear = solve_legal_build(wt, perks_d, omni_id, lid, version, ptag)
                    if gear:
                        # Re-evaluate with actual bond tag!
                        ev_real = evaluate_build(wt, perks_d, omni_id, lid, version, tonics, gear['bond_tag'])
                        perks_es = [[PERK_INFO[PERK_BY_EN[k]]['es'], v, k] for k, v in sorted(perks_d.items(), key=lambda kv: (-kv[1], kv[0]))]
                        picked.append({
                            'omni_id': omni_id,
                            'omni_es': OMNICELL_META[omni_id]['es'],
                            'lantern_id': lid,
                            'lantern_es': LANTERN_META[lid]['es'],
                            'perks': perks_es,
                            'eval': ev_real,
                            'gear': gear,
                        })
                        seen_omnis.add(omni_id)
                        if len(picked) >= 3:
                            break
                picked.sort(key=lambda x: x['eval']['total_dps'], reverse=True)
                results['best_by_weapon'][version][mode_key][wt] = picked
                top = picked[0]
                print(f'  [{version} {mode_key:11s}] {wt:16s} -> {top["eval"]["total_dps"]:6.1f} DPS | {top["omni_es"]:20s} | {top["lantern_es"]:18s} | AS:{top["eval"]["as_pct"]}% | {top["gear"]["bond_es"]}')

        # 2. Best per omnicell (no tonics, across all 7 weapons!)
        for omni_id in [5, 2, 4, 1, 6, 3]:
            omni_builds = {}
            for wt in WEAPON_PROFILES:
                cands = generate_candidates(wt, omni_id, version, tonics=False, safe_mode=False)
                scored = [(evaluate_build(wt, pd, omni_id, lid, version, False, pt)['total_dps'], pd, lid, pt) for pd, lid, pt in cands]
                scored.sort(key=lambda x: x[0], reverse=True)
                for dps, pd, lid, pt in scored[:40]:
                    gear = solve_legal_build(wt, pd, omni_id, lid, version, pt)
                    if gear:
                        ev_real = evaluate_build(wt, pd, omni_id, lid, version, False, gear['bond_tag'])
                        perks_es = [[PERK_INFO[PERK_BY_EN[k]]['es'], v, k] for k, v in sorted(pd.items(), key=lambda kv: (-kv[1], kv[0]))]
                        omni_builds[wt] = {
                            'omni_id': omni_id,
                            'omni_es': OMNICELL_META[omni_id]['es'],
                            'lantern_id': lid,
                            'lantern_es': LANTERN_META[lid]['es'],
                            'perks': perks_es,
                            'eval': ev_real,
                            'gear': gear,
                        }
                        break
            avg_dps = round(sum(b['eval']['total_dps'] for b in omni_builds.values()) / len(omni_builds), 1)
            results['best_by_omni'][version][str(omni_id)] = {
                'omni_id': omni_id,
                'omni_es': OMNICELL_META[omni_id]['es'],
                'avg_dps': avg_dps,
                'weapons': omni_builds,
            }

        # 3. Safe / No-Predator builds (Bastion or Iceborne or Tempest without Predator/Fire!)
        for wt in WEAPON_PROFILES:
            scored = []
            for omni_id in [1, 4, 3]:
                cands = generate_candidates(wt, omni_id, version, tonics=False, safe_mode=True)
                for pd, lid, pt in cands:
                    ev = evaluate_build(wt, pd, omni_id, lid, version, False, pt)
                    scored.append((ev['total_dps'], pd, omni_id, lid, pt))
            scored.sort(key=lambda x: x[0], reverse=True)
            for dps, pd, omni_id, lid, pt in scored[:40]:
                gear = solve_legal_build(wt, pd, omni_id, lid, version, pt)
                if gear:
                    ev_real = evaluate_build(wt, pd, omni_id, lid, version, False, gear['bond_tag'])
                    perks_es = [[PERK_INFO[PERK_BY_EN[k]]['es'], v, k] for k, v in sorted(pd.items(), key=lambda kv: (-kv[1], kv[0]))]
                    results['safe_builds'][version][wt] = {
                        'omni_id': omni_id,
                        'omni_es': OMNICELL_META[omni_id]['es'],
                        'lantern_id': lid,
                        'lantern_es': LANTERN_META[lid]['es'],
                        'perks': perks_es,
                        'eval': ev_real,
                        'gear': gear,
                    }
                    break

    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f'\nSaved {OUT_JSON}!')

if __name__ == '__main__':
    optimize_all()
