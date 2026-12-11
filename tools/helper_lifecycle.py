"""Audit the addon's invisible helper objects: do they go away, and what creates them how often?

A helper is an addon-new GameObject that is EditorSorting=SYSTEM or carries no Draws module. For each one:
  * lifetime: LifetimeUpdate, a DestroyDie/ReplaceSelf/self-destruct path, or none (persists);
  * creators: OCLs that list it, and who fires those OCLs (OCLUpdate with Amount, OCLSpecialPower,
    weapons via WeaponOCLNugget, CreateObjectDie, SpawnBehavior), with each creator's repetition.
A helper that persists AND is created by a repeating source (weapon, repeating OCLUpdate, Amount=0) is
the leak pattern; one created once per player or per host structure is bounded.
Outputs reports/helper_lifecycle.json and .md.
"""
import collections
from common import addon_defs, tag, write_report


def main():
    add, where = addon_defs(True)
    gos = {k.split(':', 1)[1]: e for k, e in add.items() if k.startswith('GameObject:')}
    from common import native_defs
    nat = native_defs()
    # OCL -> objects it creates
    ocl_objs = collections.defaultdict(set)
    for k, e in add.items():
        if k.startswith('ObjectCreationList:'):
            for co in e.iter('CreateObject'):
                for x in co.findall('CreateObject'):
                    if x.text:
                        ocl_objs[k.split(':', 1)[1]].add(x.text.strip())
    # who fires each OCL
    firers = collections.defaultdict(list)
    for oid, e in gos.items():
        for sec in e:
            for m in sec:
                t = tag(m)
                for attr in ('OCL', 'CreationList'):
                    o = m.get(attr)
                    if o:
                        rep = 'once' if (t == 'OCLUpdate' and m.get('Amount') not in (None, '0')) else \
                              'repeating' if t == 'OCLUpdate' else t
                        firers[o].append(dict(host=oid, module=t, repeat=rep, amount=m.get('Amount'),
                                              delay=(m.get('MinDelay'), m.get('MaxDelay'))))
                for x in m.iter():
                    if tag(x) in ('OCL',) and x.text:
                        firers[x.text.strip()].append(dict(host=oid, module=t, repeat=t))
    for k, e in add.items():
        if k.startswith('WeaponTemplate:'):
            for n in e.iter('WeaponOCLNugget'):
                for attr in ('WeaponOCL', 'WeaponOCLName', 'OCL'):
                    if n.get(attr):
                        firers[n.get(attr)].append(dict(host='weapon ' + k.split(':', 1)[1], module='WeaponOCLNugget', repeat='per shot'))
    rows = []
    for oid, e in gos.items():
        if ('GameObject:' + oid) in nat:
            continue
        draws = e.find('Draws')
        is_helper = e.get('EditorSorting') == 'SYSTEM' or draws is None or len(draws) == 0
        if not is_helper:
            continue
        mods = [tag(m) for sec in e for m in sec]
        life = None
        for sec in e:
            for m in sec:
                if tag(m) == 'LifetimeUpdate':
                    life = m.get('MinLifetime')
        replace = [m.find('ReplacementTemplate').text for sec in e for m in sec
                   if tag(m) == 'ReplaceSelfUpgrade' and m.find('ReplacementTemplate') is not None]
        creators = []
        for o, objs in ocl_objs.items():
            if oid in objs:
                creators += [dict(ocl=o, **f) for f in firers.get(o, [])] or [dict(ocl=o, host='(no firer found)', repeat='?')]
        for hid, h in gos.items():
            for sec in h:
                for m in sec:
                    if tag(m) == 'SpawnBehavior' and any((x.text or '').strip() == oid for x in m.findall('SpawnTemplate')):
                        creators.append(dict(ocl=None, host=hid, module='SpawnBehavior', repeat='once' if m.get('IsOneShotData') == 'True' else 'respawn'))
                    if tag(m) == 'ReplaceSelfUpgrade' and any((x.text or '').strip() == oid for x in m.findall('ReplacementTemplate')):
                        creators.append(dict(ocl=None, host=hid, module='ReplaceSelfUpgrade', repeat='once'))
        projectile = 'PROJECTILE' in (e.get('KindOf') or '') or any(m in mods for m in (
            'BezierProjectile', 'DumbProjectileBehavior', 'MissileAIUpdate', 'ProjectileStreamUpdate', 'LaserState', 'SweepingLaserState'))
        dies = any(m in mods for m in ('HeightDieUpdate', 'DeletionUpdate', 'SlowDeath')) and projectile
        persistent = life is None and not replace and not projectile
        repeating = [c for c in creators if c.get('repeat') in ('repeating', 'per shot', 'respawn', 'FireWeaponUpdate')]
        updates = [m for m in mods if m.endswith('Update') or m in ('AutoHealBehavior', 'PassiveAreaEffectBehavior')]
        rows.append(dict(object=oid, file=where['GameObject:' + oid], lifetime=life, replaced_by=replace,
                         persistent=persistent, update_modules=updates, creators=creators,
                         leak_risk=bool(persistent and repeating)))
    rows.sort(key=lambda r: (not r['leak_risk'], not r['persistent'], r['object']))
    write_report('helper_lifecycle.json', rows)
    L = ['# Addon helper objects: lifetime and creators', '',
         f"{len(rows)} addon-new helper objects (SYSTEM or no draw module). Leak risk = persists and is created by a repeating source.", '',
         f"Leak-risk helpers: {sum(r['leak_risk'] for r in rows)}. Persistent helpers: {sum(r['persistent'] for r in rows)}.", '',
         '| Helper | persists | lifetime | update modules | creators (host: module, repeat) |', '|---|---|---|---|---|']
    for r in rows:
        cr = '; '.join(sorted({f"{c.get('host')}: {c.get('module', '')} {c.get('repeat')}" for c in r['creators']}))[:300]
        L.append(f"| {r['object']}{' **LEAK RISK**' if r['leak_risk'] else ''} | {r['persistent']} | {r['lifetime'] or (('replaced by ' + ','.join(r['replaced_by'])) if r['replaced_by'] else '-')} | "
                 f"{', '.join(sorted(set(r['update_modules'])))} | {cr} |")
    write_report('helper_lifecycle.md', '\n'.join(L) + '\n')
    print('\n'.join(L[:6]))


if __name__ == '__main__':
    main()
