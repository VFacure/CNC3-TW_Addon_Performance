"""Static particle-budget analysis: addon particle systems and FX lists versus native Firestorm.

Native baseline: Firestorm Unpacked (Firestorm 1.11.12 recovered source, BaseGameplay stream). Firestorm 1.12
changed gameplay, not the FX library, so this is the closest available XML baseline (stated in the report).

Per particle system (times are particle frames, as authored):
  rate  = BurstCount / max(BurstDelay, 1)               particles per frame while emitting
  emitted = rate * SystemLifetime (or 'persistent' when SystemLifetime == 0)
  peak  = min(emitted, rate * Lifetime)                  live particles at steady state
  fill  = peak * Size^2                                  overdraw proxy (screen-space cost when on screen)
  CPU types (PARTICLE, TRAIL, STREAK, DRAWABLE) are simulated on the CPU; GPU_PARTICLE on the GPU.
  Slave and per-particle attached systems are folded in (per-particle attachment multiplies by peak).
Per FXList: sum over ParticleSystem nuggets of Count * system figures.
Per GameObject: always-on emitters = ParticleSysBone entries in model condition states with no required
condition (they run for the unit's whole life), plus weapon FireFX rates from reports/object_cost.json.
Outputs reports/fx_cost.json and reports/fx_cost.md.
"""
import json, statistics, xml.etree.ElementTree as E
from pathlib import Path
from common import addon_defs, tag, write_report, REPORTS, PROJECTS

NATIVE_FX = PROJECTS / 'CNC3-TW_Misc' / 'Firestorm Unpacked' / 'source' / 'streams' / 'BaseGameplay'
CPU_TYPES = {'PARTICLE', 'TRAIL', 'STREAK', 'DRAWABLE'}


def rng(e, name, default=0.0):
    x = e.find(name)
    if x is None:
        return default
    try:
        return (float(x.get('Low', default)) + float(x.get('High', default))) / 2
    except ValueError:
        return default


def strip(e):
    for x in e.iter():
        if isinstance(x.tag, str) and '}' in x.tag:
            x.tag = x.tag.split('}', 1)[1]
    return e


def load_native(kind):
    out = {}
    d = NATIVE_FX / kind
    for p in d.glob('*.xml'):
        try:
            r = strip(E.parse(p).getroot())
        except E.ParseError:
            continue
        for e in ([r] if tag(r) == kind else list(r)):
            if tag(e) == kind and e.get('id'):
                out[e.get('id')] = e
    return out


class PS:
    def __init__(self, systems):
        self.s = systems
        self.c = {}

    def info(self, pid, depth=0):
        if pid in self.c:
            return self.c[pid]
        e = self.s.get(pid)
        if e is None or depth > 4:
            return None
        life = max(rng(e, 'Lifetime'), 1)
        delay = rng(e, 'BurstDelay')
        count = rng(e, 'BurstCount')
        syslife = float(e.get('SystemLifetime') or 0)
        size = rng(e, 'Size')
        rate = count / max(delay, 1)
        persistent = syslife <= 0 and e.get('IsOneShot') != 'True'
        if e.get('IsOneShot') == 'True':
            emitted = count
        elif persistent:
            emitted = float('inf')
        else:
            emitted = count * (int(syslife // max(delay, 1)) + 1)
        peak = min(emitted, rate * life) if rate else min(emitted, count)
        r = dict(id=pid, type=e.get('Type'), cpu=e.get('Type') in CPU_TYPES, persistent=persistent,
                 rate=round(rate, 3), emitted=(None if emitted == float('inf') else round(emitted, 1)),
                 peak=round(peak, 1), life=life, size=size, fill=round(peak * size * size, 0),
                 texture=e.get('ParticleTexture'), slave=e.get('SlaveSystem') or '',
                 attached=e.get('PerParticleAttachedSystem') or '')
        for key, mult in (('slave', 1), ('attached', peak)):
            if r[key]:
                sub = self.info(r[key], depth + 1)
                if sub:
                    r['peak'] = round(r['peak'] + mult * sub['peak'], 1)
                    r['fill'] = round(r['fill'] + mult * sub['fill'], 0)
                    r['cpu'] = r['cpu'] or sub['cpu']
        self.c[pid] = r
        return r


def fxlist_cost(fx, ps):
    """{id: dict(peak, emitted, fill, cpu_peak, persistent, systems)} for each FXList."""
    out = {}
    for fid, e in fx.items():
        peak = emitted = fill = cpu_peak = 0.0
        persistent = False
        systems = []
        for n in e.iter('ParticleSystem'):
            p = ps.info(n.get('Particle', ''))
            if not p:
                continue
            c = float(n.get('Count') or 1)
            systems.append(p['id'])
            peak += c * p['peak']
            fill += c * p['fill']
            cpu_peak += c * p['peak'] if p['cpu'] else 0
            emitted += c * (p['emitted'] if p['emitted'] is not None else p['peak'])
            sl = n.get('SystemLife', '-1s')
            persistent = persistent or (p['persistent'] and sl in ('-1s', '0s', '', None))
        out[fid] = dict(peak=round(peak, 1), emitted=round(emitted, 1), fill=round(fill), cpu_peak=round(cpu_peak, 1),
                        persistent=persistent, systems=systems)
    return out


def main():
    add = addon_defs()
    a_ps = {k.split(':', 1)[1]: e for k, e in add.items() if k.startswith('FXParticleSystemTemplate:')}
    a_fx = {k.split(':', 1)[1]: e for k, e in add.items() if k.startswith('FXList:')}
    n_ps, n_fx = load_native('FXParticleSystemTemplate'), load_native('FXList')
    # the addon stream resolves references to native systems too
    all_ps = dict(n_ps); all_ps.update(a_ps)
    all_fx = dict(n_fx); all_fx.update(a_fx)
    P = PS(all_ps)
    PN = PS(n_ps)
    fxc = fxlist_cost(all_fx, P)
    nfxc = fxlist_cost(n_fx, PN)
    added_ps = [P.info(i) for i in a_ps if i not in n_ps]
    changed_ps = [i for i in a_ps if i in n_ps]
    nat_ps = [PN.info(i) for i in n_ps]
    q = lambda xs, p: sorted(xs)[int(p * (len(xs) - 1))] if xs else 0
    stats = lambda rows: dict(n=len(rows), peak_median=statistics.median([r['peak'] for r in rows]),
                              peak_p95=q([r['peak'] for r in rows], .95), fill_p95=q([r['fill'] for r in rows], .95),
                              cpu_share=round(sum(r['cpu'] for r in rows) / len(rows), 2),
                              persistent=sum(r['persistent'] for r in rows))
    # per-object always-on emitters and weapon fire FX rate
    oc = json.loads((REPORTS / 'object_cost.json').read_text())
    objs = []
    for k, e in add.items():
        if not k.startswith('GameObject:'):
            continue
        oid = k.split(':', 1)[1]
        always = []
        for st in e.iter('ModelConditionState'):
            if (st.get('ConditionsYes') or '').strip() in ('', 'NONE'):
                for b in st.findall('ParticleSysBone'):
                    p = P.info(b.get('FXParticleSystemTemplate', ''))
                    if p:
                        always.append(p)
        dflt = e.find('.//DefaultModelConditionState')
        if dflt is not None:
            for b in dflt.findall('ParticleSysBone'):
                p = P.info(b.get('FXParticleSystemTemplate', ''))
                if p:
                    always.append(p)
        fire_pps = 0.0
        for s in oc['addon'].get(oid, {}).get('slots', []):
            w = next((w for w in oc['weapons'] if w['id'] == s['busiest']), None)
            if w and w['fx'] in fxc:
                fire_pps += w['shots_per_s'] * fxc[w['fx']]['emitted']
        objs.append(dict(object=oid, always_on_peak=round(sum(p['peak'] for p in always), 1),
                         always_on_cpu=round(sum(p['peak'] for p in always if p['cpu']), 1),
                         always_on_systems=[p['id'] for p in always], fire_fx_particles_per_s=round(fire_pps, 1)))
    write_report('fx_cost.json', dict(native_stats=stats(nat_ps), added_stats=stats(added_ps),
                                      overridden_native_ids=changed_ps, added_systems=added_ps,
                                      fxlists={k: v for k, v in fxc.items() if k in a_fx}, objects=objs))
    L = ['# Static particle budget (addon vs native Firestorm FX)', '',
         'Static estimates in authored particle frames; not measured. Native baseline is Firestorm 1.11.12 BaseGameplay.', '',
         f"Native systems: {stats(nat_ps)}", f"Added systems: {stats(added_ps)}",
         f"Addon systems overriding a native id: {len(changed_ps)}", '',
         '## Added particle systems by peak live particles', '',
         '| System | type | persistent | rate/frame | life | peak | fill | attached |', '|---|---|---|---:|---:|---:|---:|---|']
    for r in sorted(added_ps, key=lambda r: -r['peak'])[:40]:
        L.append(f"| {r['id']} | {r['type']} | {r['persistent']} | {r['rate']} | {r['life']:.0f} | {r['peak']} | {r['fill']:.0f} | {r['attached'] or r['slave']} |")
    L += ['', '## Addon FX lists by particles emitted per play', '', '| FXList | emitted | peak | CPU peak | persistent |', '|---|---:|---:|---:|---|']
    for k, v in sorted(((k, v) for k, v in fxc.items() if k in a_fx), key=lambda kv: -kv[1]['emitted'])[:40]:
        L.append(f"| {k} | {v['emitted']} | {v['peak']} | {v['cpu_peak']} | {v['persistent']} |")
    L += ['', '## Objects by weapon fire-FX particles per second (sustained fire)', '', '| Object | fire FX particles/s | always-on peak | always-on CPU |', '|---|---:|---:|---:|']
    for r in sorted(objs, key=lambda r: -r['fire_fx_particles_per_s'])[:30]:
        L.append(f"| {r['object']} | {r['fire_fx_particles_per_s']} | {r['always_on_peak']} | {r['always_on_cpu']} |")
    L += ['', '## Objects by always-on emitters', '', '| Object | always-on peak | CPU | systems |', '|---|---:|---:|---|']
    for r in sorted(objs, key=lambda r: -r['always_on_peak'])[:30]:
        L.append(f"| {r['object']} | {r['always_on_peak']} | {r['always_on_cpu']} | {', '.join(r['always_on_systems'][:6])} |")
    write_report('fx_cost.md', '\n'.join(L) + '\n')
    print('\n'.join(L[:8]))


if __name__ == '__main__':
    main()
