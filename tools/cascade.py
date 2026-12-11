"""Find spawn cascades: one weapon shot that creates objects which fire weapons which create objects ...

Graph:
  weapon --ProjectileNugget(warhead)--> warhead weapon (fires on impact)
  weapon --WeaponOCLNugget--> OCL --CreateObject(Count)--> object
  weapon --ActivateLaserNugget--> one beam activation on the FIRING object's LaserState (drawn by that object's
          LaserDraw; no object is created). A beam counts as drawn when the firer has a LaserDraw whose
          ObjectStatusValidation can be met (required statuses settable by the object's own modules).
  object --WeaponSetUpdate / FireWeaponUpdate--> weapon, fired k times during the object's LifetimeUpdate
For a spawned object with lifetime L, weapon period p (clip 1 -> reload, else FiringDuration; floored at one
logic frame) and acquisition delay a (AIUpdate StartupDelay + IdleScanDelay), the worst case is
k = floor((L - a) / p) + 1 shots (needs a target in range every time). Objects without a lifetime fire once.
Totals per root shot: objects created (helpers + projectiles), shots fired, beam activations (all / drawn),
beam-drawing helpers (each holds at most one live beam), area-damage queries. Reported at 5, 15 and 30 logic
frames per second because the TW logic rate is not established in this project. Worst case = every helper
always finds a target; real battles sit between 'once per stage' and this bound.
Outputs reports/cascade.json and reports/cascade.md (addon and native alike).
"""
import math
from common import addon_defs, native_defs, tag, write_report
from object_cost import secs, num

HZ = (5, 15, 30)


class Graph:
    def __init__(self, defs):
        self.d = defs

    def weapon(self, wid):
        return self.d.get('WeaponTemplate:' + wid)

    def obj(self, oid):
        return self.d.get('GameObject:' + oid)

    def ocl_objects(self, oid):
        e = self.d.get('ObjectCreationList:' + oid)
        out = []
        if e is None:
            return out
        for co in e.iter('CreateObject'):
            names = [x.text.strip() for x in co.findall('CreateObject') if x.text]
            if names:
                # several names in one nugget: one is chosen; count the first (all are equivalent helpers here)
                out.append((names[0], max(1, int(num(co.get('Count'), 1)))))
        return out

    def period(self, w, hz):
        frame = 1.0 / hz
        fd = w.find('FiringDuration')
        cr = w.find('ClipReloadTime')
        fire = secs(fd.get('MinSeconds'), 0) if fd is not None else 0
        reload_ = secs(cr.get('MinSeconds'), 0) if cr is not None else 0
        clip = int(num(w.get('ClipSize'), 0))
        p = reload_ + fire if clip == 1 else fire if clip <= 0 else (clip * fire + reload_) / clip
        return max(p, frame)

    @staticmethod
    def draws_beam(e):
        """True when the object has a LaserDraw that can ever be visible."""
        settable = set()
        for m in e.iter():
            for a in ('StatusToSet',):
                settable.update((m.get(a) or '').split())
        for ld in e.iter('LaserDraw'):
            v = ld.find('ObjectStatusValidation')
            req = set((v.get('RequiredStatus') or '').split()) if v is not None else set()
            if req <= settable:
                return True
        return False

    def shot(self, wid, hz, depth=0, seen=(), drawn=True):
        """Totals for ONE shot of weapon wid: dict(objects, shots, area, lasers, drawn, beamhelpers, depth)."""
        w = self.weapon(wid)
        r = dict(objects=0, shots=1, area=0, lasers=0, drawn=0, beamhelpers=0, depth=depth)
        if w is None or depth > 8 or wid in seen:
            return r
        seen = seen + (wid,)
        nug = w.find('Nuggets')
        for n in (list(nug) if nug is not None else []):
            t = tag(n)
            if num(n.get('Radius')) > 0:
                r['area'] += 1
            if t == 'ActivateLaserNugget':
                r['lasers'] += 1
                r['drawn'] += 1 if drawn else 0
            if t == 'ProjectileNugget':
                r['objects'] += 1
                wh = n.get('WarheadTemplate')
                if wh:
                    sub = self.shot(wh, hz, depth, seen, drawn)
                    self.add(r, sub, 1, count_shot=False)
            if t == 'WeaponOCLNugget':
                for attr in ('WeaponOCL', 'WeaponOCLName', 'OCL'):
                    if n.get(attr):
                        for oid, cnt in self.ocl_objects(n.get(attr)):
                            sub = self.spawned(oid, hz, depth + 1, seen)
                            self.add(r, sub, cnt)
        return r

    def spawned(self, oid, hz, depth, seen):
        """Totals for one spawned object over its life."""
        e = self.obj(oid)
        r = dict(objects=1, shots=0, area=0, lasers=0, drawn=0, beamhelpers=0, depth=depth)
        if e is None or depth > 8 or oid in seen:
            return r
        drawn = self.draws_beam(e)
        seen = seen + (oid,)
        life = None
        acq = 0.0
        weapons = []
        for sec in e:
            for m in sec:
                t = tag(m)
                if t == 'LifetimeUpdate':
                    life = secs(m.get('MinLifetime'), None)
                if t == 'AIUpdate':
                    td = m.find('UnitAITargetChooserData')
                    if td is not None:
                        acq = secs(td.get('StartupDelay'), 0) + secs(td.get('IdleScanDelay'), 0)
                if t == 'WeaponSetUpdate':
                    for slot in m:
                        ws = [x.get('Template') for x in slot.findall('Weapon') if x.get('Template')]
                        if ws:
                            weapons.append(ws[0])
                if t == 'FireWeaponUpdate':
                    for n in m:
                        if n.get('WeaponName'):
                            weapons.append(n.get('WeaponName') + ('|once' if n.get('OneShot') == 'True' else ''))
        for wid in weapons:
            once = wid.endswith('|once')
            wid = wid.split('|')[0]
            w = self.weapon(wid)
            if w is None:
                continue
            if once or life is None:
                k = 1
            else:
                k = max(1, math.floor(max(life - acq, 0) / self.period(w, hz)) + 1)
            sub = self.shot(wid, hz, depth, seen, drawn)
            if drawn and sub['lasers']:
                r['beamhelpers'] = 1
            self.add(r, sub, k)
        return r

    @staticmethod
    def add(r, sub, mult, count_shot=True):
        r['objects'] += mult * sub['objects']
        r['shots'] += mult * (sub['shots'] if count_shot else sub['shots'] - 1)  # a warhead is not a separate shot
        r['area'] += mult * sub['area']
        r['lasers'] += mult * sub['lasers']
        r['drawn'] += mult * sub['drawn']
        r['beamhelpers'] += mult * sub['beamhelpers']
        r['depth'] = max(r['depth'], sub['depth'])


def analyse(defs):
    g = Graph(defs)
    rows = []
    for k in defs:
        if not k.startswith('WeaponTemplate:'):
            continue
        wid = k.split(':', 1)[1]
        res = {hz: g.shot(wid, hz) for hz in HZ}
        if res[15]['depth'] >= 1:
            rows.append(dict(weapon=wid, **{f'objects@{hz}': res[hz]['objects'] for hz in HZ},
                             **{f'shots@{hz}': res[hz]['shots'] for hz in HZ},
                             **{f'lasers@{hz}': res[hz]['lasers'] for hz in HZ},
                             drawn_at_15=res[15]['drawn'], beam_helpers_at_15=res[15]['beamhelpers'],
                             area_at_15=res[15]['area'], depth=res[15]['depth']))
    rows.sort(key=lambda r: (-r['objects@15'], r['weapon']))
    return rows


ROOTS = ['FSC_NODCrawlerBLaser', 'FSC_NODCrawlerBLaser_MillenniumLasers', 'FSC_NODObeliskOfRevalationLaser',
         'FSC_NODObeliskOfRevalationLaser_MillenniumLasers', 'FSC_NODCrawlerALaser_01', 'FSC_NODCrawlerALaser_MillenniumLasers_01',
         'FSC_GDIPaladinLaserEmitter']
CANDIDATE = 'perf/refraction-beams-054'   # addon branch holding the beam change (compile-112-054)
GAMEPLAY = ['objects@5', 'objects@15', 'objects@30', 'shots@5', 'shots@15', 'shots@30', 'lasers@15', 'area_at_15']


def main():
    add, nat = addon_defs(git_ref=CANDIDATE), native_defs()
    A, N = analyse(add), analyse(nat)
    M = analyse(addon_defs(git_ref='main'))
    native_ids = {k.split(':', 1)[1] for k in nat if k.startswith('WeaponTemplate:')}
    am, mm = {r['weapon']: r for r in A}, {r['weapon']: r for r in M}
    gameplay_diff = sorted(w for w in set(am) | set(mm) if any(am.get(w, {}).get(c) != mm.get(w, {}).get(c) for c in GAMEPLAY))
    write_report('cascade.json', dict(addon=A, addon_main=M, native=N, gameplay_columns_differing_from_main=gameplay_diff))
    L = ['# Spawn cascades per root weapon shot (worst case)', '',
         'One shot of the listed weapon, following warheads -> OCL -> spawned objects -> their weapons. '
         'Worst case assumes every spawned helper finds a target for every shot during its lifetime. '
         'TW logic runs at 15 Hz (engine project); 5 and 30 Hz columns bound the sensitivity. '
         '**Objects** = helpers + projectiles (a laser activation creates no object: the firing helper draws the beam '
         'with its own LaserDraw). **Beams** = laser activations, all / drawn; **beam helpers** = helpers that draw a beam '
         '(each holds at most one live beam, so this bounds the beams on screen).', '',
         f'## Addon (candidate branch `{CANDIDATE}`)', '',
         '| Root weapon | native id? | depth | objects 5/15/30 | shots 5/15/30 | beams @15 all / drawn | beam helpers @15 | area queries @15 |',
         '|---|---|---:|---|---|---|---:|---:|']
    for r in A[:40]:
        L.append(f"| {r['weapon']} | {'yes' if r['weapon'] in native_ids else 'no'} | {r['depth']} | "
                 f"{r['objects@5']} / {r['objects@15']} / {r['objects@30']} | {r['shots@5']} / {r['shots@15']} / {r['shots@30']} | "
                 f"{r['lasers@15']} / {r['drawn_at_15']} | {r['beam_helpers_at_15']} | {r['area_at_15']} |")
    L += ['', f'## Refraction roots: addon `main` (deployed 053) vs `{CANDIDATE}` (054)', '',
          'Gameplay columns (objects, shots, beam activations, area queries) must be identical; only drawn beams may change.', '',
          '| Root weapon | objects @15 main / now | shots @15 main / now | area @15 main / now | drawn beams @15 main / now | beam helpers @15 main / now |',
          '|---|---|---|---|---|---|']
    for w in ROOTS:
        a, m = am.get(w), mm.get(w)
        if a and m:
            L.append(f"| {w} | {m['objects@15']} / {a['objects@15']} | {m['shots@15']} / {a['shots@15']} | {m['area_at_15']} / {a['area_at_15']} | "
                     f"{m['drawn_at_15']} / {a['drawn_at_15']} | {m['beam_helpers_at_15']} / {a['beam_helpers_at_15']} |")
    L += ['', f"Weapons whose gameplay columns differ between `main` and the candidate: **{len(gameplay_diff)}** {gameplay_diff[:10]}"]
    L += ['', '## Native Firestorm 1.12 (baseline)', '',
          '| Root weapon | depth | objects 5/15/30 | shots 5/15/30 | beams @15 all / drawn | beam helpers @15 | area @15 |', '|---|---:|---|---|---|---:|---:|']
    for r in N[:15]:
        L.append(f"| {r['weapon']} | {r['depth']} | {r['objects@5']} / {r['objects@15']} / {r['objects@30']} | "
                 f"{r['shots@5']} / {r['shots@15']} / {r['shots@30']} | {r['lasers@15']} / {r['drawn_at_15']} | {r['beam_helpers_at_15']} | {r['area_at_15']} |")
    write_report('cascade.md', '\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
