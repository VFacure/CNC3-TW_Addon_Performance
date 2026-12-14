"""Shared paths and loaders for the performance audit. Read-only on every input."""
from pathlib import Path
import json, pickle, re, struct, sys, xml.etree.ElementTree as E

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
REPORTS = PROJECT / 'reports'
PROJECTS = PROJECT.parent
ADDON = PROJECTS / 'Resonant_Firestorm_Addon_1.12'
BUILD = ADDON / '_AddonBuild'
SOURCE = BUILD / 'source'
NATIVE_PKL = BUILD / 'inputs' / 'firestorm-112-source.pkl'   # native Firestorm 1.12 gameplay XML (4,223 decls)
NATIVE_STREAM = BUILD / 'baseline' / 'data'                  # native Firestorm 1.12 compiled global stream
ADDON_STREAM = BUILD / 'release-candidate' / 'data'          # addon merged global stream (packaged into the addon BIG)
RESONANCE_TOOLS = PROJECTS / 'CNC3-TW_Misc' / 'Tiberium Resonance Unpacked' / 'Unpack' / 'tools'

NS = '{uri:ea.com:eala:asset}'
# Authored files merged after mod.xml (AI-era incremental patches); later wins.
LATE_FILES = ['CrawlerAI.xml', 'OpeningCrawler042.xml', 'Arrival039.xml', 'Arrival040.xml', 'Arrival041.xml',
              'CrawlerInfantryExit052.xml']


def tag(e):
    return e.tag.rsplit('}', 1)[-1]


def read_manifest(path):
    sys.path.insert(0, str(RESONANCE_TOOLS))
    from manifest import read_manifest as rm
    return rm(path)


def write_report(name, data):
    REPORTS.mkdir(exist_ok=True)
    p = REPORTS / name
    if isinstance(data, str):
        p.write_text(data, encoding='utf-8')
    else:
        p.write_text(json.dumps(data, indent=1, sort_keys=False), encoding='utf-8')
    return p


def _strip_ns(e):
    for x in e.iter():
        if isinstance(x.tag, str) and x.tag.startswith('{'):
            x.tag = x.tag.split('}', 1)[1]
    return e


def native_defs():
    """{'Type:id': Element} for the native Firestorm 1.12 gameplay declarations."""
    raw = pickle.loads(NATIVE_PKL.read_bytes())
    out = {}
    for k, v in raw.items():
        try:
            out[k] = _strip_ns(E.fromstring(v))
        except E.ParseError:
            pass
    return out


def _git_overrides(ref):
    """{source-relative path: bytes at ref} for source files that differ between ref and the working tree."""
    import subprocess
    run = lambda *a: subprocess.run(['git', '-C', str(ADDON), *a], capture_output=True, check=True).stdout
    names = run('diff', '--name-only', ref, '--', '_AddonBuild/source').decode().split()
    pre = '_AddonBuild/source/'
    return {n[len(pre):]: run('show', f'{ref}:{n}') for n in names}


def addon_defs(with_files=False, git_ref=None):
    """Effective authored addon declarations, {'Type:id': Element}; later files override earlier ones.
    git_ref (e.g. 'main'): read the source as committed at that ref (files changed since are taken from git)."""
    over = _git_overrides(git_ref) if git_ref else {}
    s = over.get('mod.xml', b'').decode('utf-8') or (SOURCE / 'mod.xml').read_text(encoding='utf-8')
    files = [x.replace(chr(92), '/') for x in re.findall(r'<Include type="all" source="([^"]+)"', s)]
    files += [f for f in LATE_FILES if f not in files]
    out, where = {}, {}
    for f in files:
        p = SOURCE / f
        if f not in over and not p.exists():
            continue
        try:
            root = E.fromstring(over[f]) if f in over else E.parse(p).getroot()
        except E.ParseError as ex:
            print('parse error', f, ex, file=sys.stderr)
            continue
        for e in root:
            if e.get('id') and tag(e) != 'Includes':
                k = tag(e) + ':' + e.get('id')
                out[k] = _strip_ns(e)
                where[k] = f
    return (out, where) if with_files else out
