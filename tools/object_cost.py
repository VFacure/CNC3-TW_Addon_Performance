"""Static per-object logic-cost analysis: addon (effective authored source) versus native Firestorm 1.12.

For each GameObject it collects:
  * periodic area scans (auras, area heals, stealth detectors, passive area effects, AI power scans, ...):
    rate (1/period, per second) and range; scan score = rate * max(1, (range/100)^2), a relative proxy for
    "objects examined per second" (an area query costs roughly with the number of objects in the circle);
  * weapons reachable through WeaponSetUpdate: sustained shots per second and spawned children per shot
    (projectiles, lasers, OCLs, streams); weapon score = sum over slots of the busiest weapon's
    shots/s * (1 + children + area-damage nuggets);
  * OCLUpdate spawn rates.
Outputs reports/object_cost.json and reports/object_cost.md. All numbers are static estimates, not
measurements: they say where to look, not how many milliseconds a frame costs.
"""
import collections, re, statistics
from common import addon_defs, native_defs, tag, write_report


def secs(v, default=None):
    if v is None or v == '':
        return default
    v = v.strip()
    try:
        if v.endswith('ms'):
            return float(v[:-2]) / 1000
        if v.endswith('s'):
            return float(v[:-1])
        return float(v)
    except ValueError:
        return default


def num(v, default=0.0):
    try:
        return float(str(v).rstrip('%'))
    except (TypeError, ValueError):
        return default


FRAME_HZ = 15.0  # ASSUMPTION for frame-count fields only (SurveyDelayFrames); marked in the report.

# module tag -> function(module) -> (period_seconds, range) or None
SCANS = {
    'AttributeModifierAuraUpdate': lambda m: (secs(m.get('RefreshDelay')), num(m.get('Range'))),
    'AutoHealBehavior': lambda m: (secs(m.get('HealingDelay')), num(m.get('Radius'))) if num(m.get('Radius')) > 0 else None,
    'StealthDetectorUpdate': lambda m: (secs(m.get('DetectionRate')), num(m.get('DetectionRange'))),
    'PassiveAreaEffectBehavior': lambda m: (num(m.get('SurveyDelayFrames'), 1) / FRAME_HZ, num(m.get('EffectRadius'))),
    'AISpecialPowerUpdate': lambda m: (secs(m.get('UpdateTime')), num(m.get('SpecialPowerRadius'))),
    'EmotionTrackerUpdate': lambda m: (secs(m.get('TauntAndPointUpdateDelay')),
                                       max(num(m.get('HeroScanDistance')), num(m.get('FearScanDistance')),
                                           num(m.get('TauntAndPointDistance')))),
    'InvisibilityUpdate': lambda m: (secs(m.get('UpdatePeriod')), num(m.get('BroadcastRange'))),
}


class Weapons:
    def __init__(self, defs):
        self.defs = defs
        self.cache = {}

    def info(self, wid):
        if wid in self.cache:
            return self.cache[wid]
        e = self.defs.get('WeaponTemplate:' + wid)
        if e is None:
            self.cache[wid] = None
            return None
        fd = e.find('FiringDuration')
        cr = e.find('ClipReloadTime')
        pa = e.find('PreAttackDelay')
        fire = secs(fd.get('MinSeconds'), 0) if fd is not None else 0
        reload_ = secs(cr.get('MinSeconds'), 0) if cr is not None else 0
        pre = secs(pa.get('MinSeconds'), 0) if pa is not None else 0
        clip = int(num(e.get('ClipSize'), 0))
        per_shot_pre = pre if e.get('PreAttackType', 'PER_SHOT') == 'PER_SHOT' else 0
        if clip <= 0:  # infinite clip
            cycle, shots = max(fire + per_shot_pre, 1 / FRAME_HZ), 1
        else:
            cycle = clip * (fire + per_shot_pre) + reload_
            if per_shot_pre == 0:
                cycle += pre
            cycle, shots = max(cycle, 1 / FRAME_HZ), clip
        rate = shots / cycle
        children = 0
        area = 0
        kinds = collections.Counter()
        nug = e.find('Nuggets')
        for n in (list(nug) if nug is not None else []):
            t = tag(n)
            kinds[t] += 1
            if t in ('ProjectileNugget', 'ActivateLaserNugget', 'WeaponOCLNugget', 'ActivateStreamNugget'):
                children += 1
            if num(n.get('Radius')) > 0:
                area += 1
        spb = max(1, int(num(e.get('ShotsPerBarrel'), 1)))
        r = dict(id=wid, shots_per_s=round(rate, 3), children=children, area_nuggets=area,
                 events_per_s=round(rate * (1 + children + area), 3), clip=clip, fire=fire, reload=reload_,
                 pre=pre, shots_per_barrel=spb, nuggets=dict(kinds), fx=e.get('FireFX', ''))
        self.cache[wid] = r
        return r


def analyse(defs):
    W = Weapons(defs)
    out = {}
    for k, e in defs.items():
        if not k.startswith('GameObject:'):
            continue
        scans, ocl, slots = [], [], []
        for sec in e:
            for m in sec:
                t = tag(m)
                f = SCANS.get(t)
                if f:
                    r = f(m)
                    if r and r[0]:
                        period, rng = r
                        trig = [x.text for x in m.findall('TriggeredBy')]
                        scans.append(dict(module=t, id=m.get('id'), period=period, range=rng, triggered_by=trig,
                                          score=round((1 / period) * max(1.0, (min(rng, 2000) / 100) ** 2) * (0 if rng >= 10000 else 1), 2)))
                        # ranges >= 10000 are 'whole map' AI-target sentinels: AI-only and identical in native, scored 0
                if t == 'OCLUpdate':
                    lo, hi = num(m.get('MinDelay')), num(m.get('MaxDelay'))
                    ocl.append(dict(ocl=m.get('OCL'), period=((lo + hi) / 2) / 1000))
                if t == 'FireWeaponUpdate':
                    for n in m:
                        w = W.info(n.get('WeaponName', ''))
                        iv = secs(n.get('FireInterval'), 0)
                        if w and n.get('OneShot') != 'True' and iv:
                            scans.append(dict(module='FireWeaponUpdate', id=n.get('WeaponName'), period=iv, range=0,
                                              triggered_by=[], score=round((1 / iv) * (1 + w['children'] + w['area_nuggets']), 2)))
                if t == 'WeaponSetUpdate':
                    for slot in m:
                        ws = [W.info(x.get('Template', '')) for x in slot.findall('Weapon')]
                        ws = [w for w in ws if w]
                        if ws:
                            best = max(ws, key=lambda w: w['events_per_s'])
                            slots.append(dict(slot=tag(slot), weapons=[w['id'] for w in ws], busiest=best['id'],
                                              events_per_s=best['events_per_s'], shots_per_s=best['shots_per_s']))
        out[k.split(':', 1)[1]] = dict(
            scan_score=round(sum(s['score'] for s in scans), 2), scans=scans,
            weapon_score=round(sum(s['events_per_s'] for s in slots), 2), slots=slots,
            ocl_updates=ocl, kindof=e.get('KindOf', ''))
    return out, W


def main():
    add, nat = addon_defs(), native_defs()
    A, AW = analyse(add)
    N, NW = analyse(nat)
    unit = lambda d: {k: v for k, v in d.items() if any(x in v['kindof'] for x in ('VEHICLE', 'INFANTRY', 'AIRCRAFT', 'STRUCTURE'))}
    nu = unit(N)
    pct = lambda xs, p: sorted(xs)[int(p * (len(xs) - 1))] if xs else 0
    ns = [v['scan_score'] for v in nu.values()]
    nw = [v['weapon_score'] for v in nu.values()]
    thresholds = dict(scan_p95=pct(ns, .95), scan_max=max(ns), weapon_p95=pct(nw, .95), weapon_max=max(nw),
                      scan_median=statistics.median(ns), weapon_median=statistics.median(nw))
    rows = []
    for k, v in A.items():
        n = N.get(k)
        rows.append(dict(object=k, origin='native-override' if n else 'addon-new', scan=v['scan_score'],
                         native_scan=n['scan_score'] if n else None, weapon=v['weapon_score'],
                         native_weapon=n['weapon_score'] if n else None, kindof=v['kindof']))
    # all weapons, addon vs native
    wrows = []
    for k in add:
        if k.startswith('WeaponTemplate:'):
            w = AW.info(k.split(':', 1)[1])
            nwi = NW.info(k.split(':', 1)[1]) if ('WeaponTemplate:' + k.split(':', 1)[1]) in nat else None
            wrows.append(dict(w, native_events_per_s=nwi['events_per_s'] if nwi else None))
    wrows.sort(key=lambda r: -r['events_per_s'])
    rows_scan = sorted(rows, key=lambda r: -r['scan'])
    rows_weap = sorted(rows, key=lambda r: -r['weapon'])
    write_report('object_cost.json', dict(thresholds=thresholds, addon=A, native_units=nu, rows=rows, weapons=wrows))
    L = ['# Static per-object logic cost (addon vs native Firestorm 1.12)', '',
         'Scores are relative static proxies (see tools/object_cost.py), not measured time. '
         f'Frame-count fields assume {FRAME_HZ:.0f} logic frames/s (unverified).', '',
         f"Native unit distribution: scan median {thresholds['scan_median']}, p95 {thresholds['scan_p95']}, max {thresholds['scan_max']}; "
         f"weapon events/s median {thresholds['weapon_median']}, p95 {thresholds['weapon_p95']}, max {thresholds['weapon_max']}.", '',
         '## Top addon objects by periodic-scan score', '', '| Object | origin | scan | native scan | modules |', '|---|---|---:|---:|---|']
    for r in rows_scan[:40]:
        mods = '; '.join(f"{s['module']} {s['period']}s r{s['range']:.0f}" for s in A[r['object']]['scans'][:4])
        L.append(f"| {r['object']} | {r['origin']} | {r['scan']} | {r['native_scan']} | {mods} |")
    L += ['', '## Top addon objects by weapon event rate', '', '| Object | origin | events/s | native | busiest weapons |', '|---|---|---:|---:|---|']
    for r in rows_weap[:40]:
        bw = ', '.join(f"{s['busiest']} ({s['events_per_s']})" for s in A[r['object']]['slots'])
        L.append(f"| {r['object']} | {r['origin']} | {r['weapon']} | {r['native_weapon']} | {bw} |")
    L += ['', '## Top addon weapons by events per second', '', '| Weapon | shots/s | children | area | events/s | native events/s | FireFX |', '|---|---:|---:|---:|---:|---:|---|']
    for w in wrows[:50]:
        L.append(f"| {w['id']} | {w['shots_per_s']} | {w['children']} | {w['area_nuggets']} | {w['events_per_s']} | {w['native_events_per_s']} | {w['fx']} |")
    write_report('object_cost.md', '\n'.join(L) + '\n')
    print('\n'.join(L[:8]))


if __name__ == '__main__':
    main()
