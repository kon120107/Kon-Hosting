#!/usr/bin/env python3
"""Merge the Iraq site register (claude/iraq/iraq-sites.md) into cities/iraq/city.json.
usage: register_to_city.py <iraq-sites.md> <city.json> [--check]
 --check   validate only, write nothing.
Reads every table row whose first cell is an id in the places tables (columns: id | gov | kind | name | pin | blurb | state | I/P | use | src)
and the 'T' table (things with no fixed spot: id | gov | name | blurb | where | src).
Rules: use = core -> main stop; extra -> minor stop; drop*/merged* -> skipped. Existing sights with the same id are replaced
field by field, but their written guide entry is kept. New stops get a draft guide placeholder (draft:true).
pin: 'lat,lon' + flag G (Google pin; optional place id in `backticks`), R (source coordinates), ~ (estimate -> pin:'a', dashed ring); '?' = no pin -> not mapped, reported.
"""
import json, re, sys
KINDS = set('exec scar plaque relic under arch museum land cafe library church shop anc isl pal war nat ind town craft'.split())
GOV = set('ABCDEFGHIJKLZ')
BBOX = (28.9, 38.7, 37.5, 48.9)   # s, w, n, e: scope check (warn only)
def cells(line): return [c.strip() for c in line.strip().strip('|').split('|')]
def main():
    reg, cj = sys.argv[1], sys.argv[2]; check = '--check' in sys.argv
    city = json.load(open(cj, encoding='utf-8')); D = city['data']; G = city['guide']
    byid = {s['id']: s for s in D['sights']}; offs = {o.get('id'): o for o in D['offmap'] if o.get('id')}
    govname = {k: v for k, v in city['cc']['lists']}
    sec = ''; added = upd = skipped = 0; warn = []; unmapped = []; seen = set(); things = 0
    for ln in open(reg, encoding='utf-8'):
        if ln.startswith('## '): sec = ln[3:].strip(); continue
        if not ln.startswith('|') or re.match(r'^\|\s*(-+|id)\s*\|', ln, re.I) or re.match(r'^\|[\s:|-]+\|$', ln): continue
        c = cells(ln)
        if not re.match(r'^[a-z0-9][a-z0-9-]*$', c[0]): continue
        if sec.startswith('T'):                       # things to try
            if len(c) < 6: warn.append(f'{c[0]}: T row needs 6 cells'); continue
            i, gov, name, blurb, where, src = c[:6]
            if i in seen: warn.append(f'{i}: duplicate id'); continue
            seen.add(i); offs[i] = {'id': i, 'name': name, 'blurb': blurb, 'when': where, 'q': '', 'v': gov if gov in GOV else 'Z'}; things += 1; continue
        if len(c) < 10: warn.append(f'{c[0]}: place row needs 10 cells, has {len(c)}'); continue
        i, gov, kind, name, pin, blurb, state, ip, use, src = c[:10]
        if i in seen: warn.append(f'{i}: duplicate id'); continue
        seen.add(i)
        if use.startswith(('drop', 'merged')): skipped += 1; continue
        if gov not in GOV: warn.append(f'{i}: gov {gov!r} not in A-L,Z'); gov = 'Z'
        if kind not in KINDS: warn.append(f'{i}: kind {kind!r} unknown'); continue
        m = re.search(r'(-?\d+\.\d+)\s*,\s*(-?\d+\.\d+)', pin)
        if not m: unmapped.append(f'{i} {name}'); continue
        lat, lon = float(m.group(1)), float(m.group(2))
        if not (BBOX[0] <= lat <= BBOX[2] and BBOX[1] <= lon <= BBOX[3]): warn.append(f'{i}: pin {lat},{lon} outside Iraq box')
        pid = (re.search(r'`([^`]+)`', pin) or [None, None])[1]
        flag = 'a' if '~' in pin.split(m.group(0))[0] + pin.split(m.group(0))[-1] and 'G' not in pin and 'R' not in pin else None
        mm = re.match(r'^(\d)\s*/\s*(\d|-|–)', ip); ipv = [int(mm.group(1)), int(mm.group(2)) if mm.group(2).isdigit() else 3] if mm else None
        main = use.startswith('core')
        eng = name.split(' · ')[0]
        s = {'id': i, 'name': name, 'lat': lat, 'lon': lon, 'main': main, 'opt': False, 'blurb': blurb, 'when': state, 'nv': True,
             'q': f'{eng}, {govname.get(gov, "")}, Iraq'.replace(', ,', ','), 'days': None, 'k': kind, 'v': gov}
        if ipv: s['ip'] = ipv
        if pid: s['pid'] = pid; s['nv'] = False if state and not state.lower().startswith(('unverified', 'opening unverified')) else True
        if flag: s['pin'] = 'a'
        if i in byid: byid[i].update(s); upd += 1
        else: D['sights'].append(s); byid[i] = s; added += 1
        if i not in G: G[i] = {'t': name, 'l': 'main stop' if main else 'minor stop', 'p': ['Guide not added yet.'], 's': '', 'draft': True}
    D['offmap'] = list(offs.values()) if offs else D['offmap']
    city['offids'] = [o['id'] for o in D['offmap'] if o.get('id')]
    print(f'places: +{added} new, {upd} updated, {skipped} skipped (drop/merged); things: {things}; unmapped (no pin): {len(unmapped)}')
    for u in unmapped[:20]: print('  no pin:', u)
    for w in warn[:40]: print('  WARN', w)
    if not check:
        json.dump(city, open(cj, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print('wrote', cj)
main()
