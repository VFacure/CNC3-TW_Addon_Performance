"""Run every analyzer in dependency order; outputs land in reports/. Read-only on the addon and baselines.

    python tools/run_all.py
"""
import runpy, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ORDER = ['stream_diff', 'object_cost', 'fx_cost', 'helper_lifecycle', 'cascade', 'render_cost']

for name in ORDER:
    t = time.time()
    print(f'== {name}', flush=True)
    runpy.run_path(str(HERE / f'{name}.py'), run_name='__main__')
    print(f'   {name} done in {time.time() - t:.0f}s', flush=True)
