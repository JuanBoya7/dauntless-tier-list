import json
from collections import Counter
from pathlib import Path
from sqids import Sqids

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / 'data' / 'db'
DATA = json.load(open(ROOT / 'data' / 'optimized_data.json', encoding='utf-8'))
sq = Sqids(alphabet='h1tiFLYU5eO6rSEfg_JdlVHvMz0NToujK9-ncwXp7P24axkRWsAG3bBImyD8CZQq')

W = json.load(open(BASE / 'weapons.json', encoding='utf-8'))
A = json.load(open(BASE / 'armours.json', encoding='utf-8'))
C = json.load(open(BASE / 'cells.json', encoding='utf-8'))
P = json.load(open(BASE / 'perks.json', encoding='utf-8'))
AV = set(DATA['av_112'])

EXCLUDED_112 = {"Silver Sword", "The Silver Sword", "Golden Claws", "The Golden Claws"}

total, errors = 0, []

def check(b, ver, wt):
    global total
    total += 1
    code = b['gear']['code']
    n = sq.decode(code)
    if len(n) != 25 or n[0] != 8:
        errors.append((ver, wt, code, 'bad decode'))
        return
    w_cells = [n[4], n[5]]
    a_ids = [n[10], n[13], n[16], n[19]]
    a_cells = [n[12], n[15], n[18], n[21]]
    l_cell = n[23]
    if C[str(l_cell)]['slot'] != 'insight':
        errors.append((ver, wt, code, 'lantern cell not insight'))
    for aid, cid in zip(a_ids, a_cells):
        if A[str(aid)]['cell'] != C[str(cid)]['slot']:
            errors.append((ver, wt, code, f'armour slot mismatch {aid} vs {cid}'))
    got = Counter()
    bond = W[str(n[9])]
    if ver == '1.12.0' and bond['name']['en'] in EXCLUDED_112:
        errors.append((ver, wt, code, f'post-1.12.0 event bond {bond["name"]["en"]}'))
    for pid, val in bond['stats'][-1]['perks'].items():
        got[P[str(pid)]['name']['en']] += val
    for aid in a_ids:
        for pid, val in A[str(aid)]['stats'][-1]['perks'].items():
            got[P[str(pid)]['name']['en']] += val
    for cid in w_cells + a_cells + [l_cell]:
        c = C[str(cid)]
        got[P[str(c['perk'])]['name']['en']] += c['value']
    exp = {en: val for _, val, en in b['perks']}
    if dict(got) != exp:
        errors.append((ver, wt, code, f'perk mismatch {dict(got)} != {exp}'))
    if ver == '1.12.0':
        for k in got:
            if k not in AV:
                errors.append((ver, wt, code, f'illegal 1.12.0 perk {k}'))
    if wt not in ('war_pike', 'chain_blades'):
        if 'Savagery' in got or 'Relentless' in got:
            errors.append((ver, wt, code, 'wound perk on non-wound weapon'))

for ver in ('1.14.6', '1.12.0'):
    for mode in ('no_tonics', 'with_tonics'):
        for wt, lst in DATA['best_by_weapon'][ver][mode].items():
            for b in lst:
                check(b, ver, wt)
    for oid, obj in DATA['best_by_omni'][ver].items():
        for wt, b in obj['weapons'].items():
            check(b, ver, wt)
    for wt, b in DATA['safe_builds'][ver].items():
        check(b, ver, wt)
    for beh_el, wmap in DATA.get('by_element', {}).get(ver, {}).items():
        for wt, b in wmap.items():
            check(b, ver, wt)

print(f'Verified {total} builds. Errors: {len(errors)}')
for e in errors[:15]:
    print('  ERR:', e)
raise SystemExit(1 if errors else 0)
