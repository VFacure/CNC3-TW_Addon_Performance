"""Static render-cost analysis per unit model: addon versus native Firestorm.

For each GameObject, the default model (DefaultModelConditionState, else the first ModelConditionState with
no required condition) is resolved to its W3DContainer, whose mesh sub-objects are counted:
  * meshes  = draw calls for one unit instance (plus one more per shadow-casting mesh for the shadow pass),
  * tris / verts = geometry submitted per instance,
  * bones   = W3DHierarchy pivots (skinning and animation cost on the CPU).
Native geometry comes from Firestorm Unpacked (1.11.12 recovered source), native objects from the 1.12
gameplay cache. Native units that use stock TW art (not in the Firestorm stream) cannot be resolved and are
absent from the native distribution, so the baseline is Firestorm's own models plus resolvable stock copies. Outputs reports/render_cost.json and .md. Static figures, not measured frame time.
"""
import re, statistics
from pathlib import Path
from common import addon_defs, native_defs, tag, write_report, SOURCE, PROJECTS

NATIVE = PROJECTS / 'CNC3-TW_Misc' / 'Firestorm Unpacked' / 'source' / 'streams' / 'BaseGameplay'
ID = re.compile(rb'<(W3DMesh|W3DContainer|W3DHierarchy)\s[^>]*?id="([^"]+)"')


def scan_dir(d, pattern):
    """{(kind,id): path} via a cheap header read."""
    out = {}
    for p in d.glob(pattern):
        with open(p, 'rb') as f:
            head = f.read(4096)
        m = ID.search(head)
        if m:
            out[(m.group(1).decode(), m.group(2).decode())] = p
    return out


class Geo:
    def __init__(self, index):
        self.index = index
        self.mc = {}

    def mesh(self, mid):
        if mid in self.mc:
            return self.mc[mid]
        p = self.index.get(('W3DMesh', mid))
        if p is None:
            self.mc[mid] = None
            return None
        b = p.read_bytes()
        head = b[:2000]
        r = dict(verts=b.count(b'<V X='), tris=b.count(b'<T>'),
                 shadow=b'CastShadow="True"' in head, hidden=b'Hidden="True"' in head)
        self.mc[mid] = r
        return r

    def container(self, cid):
        p = self.index.get(('W3DContainer', cid))
        if p is None:
            return None
        b = p.read_text(encoding='utf-8', errors='replace')
        meshes = re.findall(r'<Mesh>W3DMesh:([^<]+)</Mesh>', b)
        meshes += re.findall(r'<SubObject [^>]*>([^<]+)</SubObject>', b)  # native recovered format
        h = re.search(r'Hierarchy="([^"]*)"', b)
        bones = 0
        if h and h.group(1):
            hp = self.index.get(('W3DHierarchy', h.group(1)))
            if hp:
                bones = hp.read_text(encoding='utf-8', errors='replace').count('<Pivot ')
        ms = [self.mesh(m) for m in meshes]
        ms = [m for m in ms if m and not m['hidden']]
        return dict(meshes=len(ms), tris=sum(m['tris'] for m in ms), verts=sum(m['verts'] for m in ms),
                    shadow_meshes=sum(m['shadow'] for m in ms), bones=bones)


def default_model(e):
    for st in e.iter():
        t = tag(st)
        if t == 'DefaultModelConditionState' or (t == 'ModelConditionState' and (st.get('ConditionsYes') or '').strip() in ('', 'NONE')):
            m = st.find('Model')
            if m is not None and m.get('Name'):
                return m.get('Name')
    return None


def unit_kind(k):
    k = k or ''
    for w in ('STRUCTURE', 'AIRCRAFT', 'INFANTRY', 'VEHICLE'):
        if w in k.split():
            return w
    return None


def main():
    a_idx = scan_dir(SOURCE / 'assets', 'W3D*.xml')
    n_idx = {}
    for kind in ('W3DMesh', 'W3DContainer', 'W3DHierarchy'):
        n_idx.update(scan_dir(NATIVE / kind, '*.xml'))
    both = dict(n_idx); both.update(a_idx)
    GA, GN = Geo(both), Geo(n_idx)
    add, nat = addon_defs(), native_defs()
    rows = []
    for defs, G, origin in ((add, GA, 'addon'), (nat, GN, 'native')):
        for k, e in defs.items():
            if not k.startswith('GameObject:'):
                continue
            oid = k.split(':', 1)[1]
            if origin == 'native' and ('GameObject:' + oid) in add:
                pass  # keep native rows for every native object as the baseline
            kind = unit_kind(e.get('KindOf'))
            if not kind:
                continue
            model = default_model(e)
            c = G.container(model) if model else None
            if c:
                rows.append(dict(object=oid, origin=origin, new=(origin == 'addon' and k not in nat), kind=kind, model=model, **c))
    def dist(rs, key):
        xs = sorted(r[key] for r in rs)
        return dict(n=len(xs), median=statistics.median(xs) if xs else 0, p90=xs[int(.9 * (len(xs) - 1))] if xs else 0, max=xs[-1] if xs else 0)
    summary = {}
    for kind in ('INFANTRY', 'VEHICLE', 'AIRCRAFT', 'STRUCTURE'):
        nr = [r for r in rows if r['origin'] == 'native' and r['kind'] == kind]
        ar = [r for r in rows if r['new'] and r['kind'] == kind]
        summary[kind] = {f'{o}_{key}': dist(rs, key) for o, rs in (('native', nr), ('addon_new', ar)) for key in ('meshes', 'tris', 'bones')}
    write_report('render_cost.json', dict(summary=summary, rows=rows))
    L = ['# Static render cost per unit model (addon-new vs native Firestorm)', '',
         'Default-state model of each unit. Meshes ~ draw calls per instance; tris and bones per instance. Static, not measured.', '',
         '| Kind | metric | native median | native p90 | native max | addon-new n | addon median | addon p90 | addon max |', '|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for kind, s in summary.items():
        for key in ('meshes', 'tris', 'bones'):
            n, a = s[f'native_{key}'], s[f'addon_new_{key}']
            L.append(f"| {kind} | {key} | {n['median']} | {n['p90']} | {n['max']} | {a['n']} | {a['median']} | {a['p90']} | {a['max']} |")
    L += ['', '## Heaviest addon-new unit models (by triangles)', '', '| Object | kind | model | meshes | tris | shadow meshes | bones |', '|---|---|---|---:|---:|---:|---:|']
    for r in sorted((r for r in rows if r['new']), key=lambda r: -r['tris'])[:30]:
        L.append(f"| {r['object']} | {r['kind']} | {r['model']} | {r['meshes']} | {r['tris']} | {r['shadow_meshes']} | {r['bones']} |")
    L += ['', '## Heaviest native unit models (by triangles), for reference', '', '| Object | kind | meshes | tris | bones |', '|---|---|---:|---:|---:|']
    for r in sorted((r for r in rows if r['origin'] == 'native'), key=lambda r: -r['tris'])[:12]:
        L.append(f"| {r['object']} | {r['kind']} | {r['meshes']} | {r['tris']} | {r['bones']} |")
    write_report('render_cost.md', '\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
