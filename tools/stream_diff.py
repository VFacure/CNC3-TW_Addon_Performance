"""Compare the native Firestorm 1.12 global stream with the addon's merged stream.

Outputs reports/stream_diff.json and reports/stream_diff.md: asset counts and binary bytes per asset type,
added / removed / changed assets, and the largest added assets. The global stream is loaded at startup and
stays resident, so its growth is a direct memory cost (not a per-frame cost).
"""
import collections
from common import read_manifest, NATIVE_STREAM, ADDON_STREAM, write_report


def load(d):
    h, a = read_manifest(d / 'mod.manifest')
    return h, {x['name']: x for x in a}


def main():
    nh, nat = load(NATIVE_STREAM)
    ah, add = load(ADDON_STREAM)
    rows = collections.defaultdict(lambda: collections.Counter())
    added, changed = [], []
    for name, a in add.items():
        t = name.split(':')[0]
        rows[t]['addon_n'] += 1
        rows[t]['addon_bytes'] += a['binary_bytes']
        n = nat.get(name)
        if n is None:
            added.append(a)
            rows[t]['added_n'] += 1
            rows[t]['added_bytes'] += a['binary_bytes']
        elif n['instance_hash'] != a['instance_hash'] or n['binary_bytes'] != a['binary_bytes']:
            changed.append((n, a))
            rows[t]['changed_n'] += 1
            rows[t]['changed_delta'] += a['binary_bytes'] - n['binary_bytes']
    for name, n in nat.items():
        t = name.split(':')[0]
        rows[t]['native_n'] += 1
        rows[t]['native_bytes'] += n['binary_bytes']
        if name not in add:
            rows[t]['removed_n'] += 1
    KEYS = ('native_n','native_bytes','addon_n','addon_bytes','added_n','added_bytes','changed_n','changed_delta','removed_n')
    table = sorted(({'type': t, **{k: c[k] for k in KEYS}} for t, c in rows.items()), key=lambda r: -(r['addon_bytes'] - r['native_bytes']))
    added.sort(key=lambda a: -a['binary_bytes'])
    out = {
        'native_header': {k: nh[k] for k in ('asset_count', 'binary_bytes', 'max_binary', 'max_relo', 'max_imp')},
        'addon_header': {k: ah[k] for k in ('asset_count', 'binary_bytes', 'max_binary', 'max_relo', 'max_imp')},
        'by_type': table,
        'largest_added': [{'name': a['name'], 'bytes': a['binary_bytes']} for a in added[:60]],
        'added_count': len(added), 'changed_count': len(changed),
        'removed_count': sum(1 for n in nat if n not in add),
    }
    write_report('stream_diff.json', out)
    mb = lambda b: f'{b / 1048576:.1f}'
    lines = ['# Global stream: native Firestorm 1.12 vs addon', '',
             f"Native: {nh['asset_count']} assets, {mb(nh['binary_bytes'])} MiB binary. "
             f"Addon: {ah['asset_count']} assets, {mb(ah['binary_bytes'])} MiB binary. "
             f"Added {len(added)}, changed {len(changed)}, removed {out['removed_count']}.", '',
             '| Type | native n | native MiB | addon n | addon MiB | added n | added MiB | changed n |',
             '|---|---:|---:|---:|---:|---:|---:|---:|']
    for r in table[:30]:
        lines.append(f"| {r['type']} | {r['native_n']} | {mb(r['native_bytes'])} | {r['addon_n']} | {mb(r['addon_bytes'])} | "
                     f"{r['added_n']} | {mb(r['added_bytes'])} | {r['changed_n']} |")
    lines += ['', '## Largest added assets', '', '| Asset | KiB |', '|---|---:|']
    lines += [f"| {a['name']} | {a['binary_bytes'] / 1024:.0f} |" for a in added[:40]]
    write_report('stream_diff.md', '\n'.join(lines) + '\n')
    print('\n'.join(lines[:40]))


if __name__ == '__main__':
    main()
