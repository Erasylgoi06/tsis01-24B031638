import importlib.util
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
folder = root / sys.argv[1]
spec = importlib.util.spec_from_file_location('checker', folder / 'checker.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
rows = []
for tid, stock, request, expected in json.loads((folder / 'cases.json').read_text()):
    rows.append((tid, expected, mod.check(stock, request)))
invalid = 'INVALID: use whole units in range'
for tid, args, output, rc in [
    ('C01', ['[10,3]'], 'AVAILABLE', 0),
    ('C02', ['[10,11]'], 'UNAVAILABLE', 0),
    ('C03', ['[10,0]'], invalid, 2),
    ('C04', ['oops'], invalid, 2),
    ('C05', ['[10,3]', 'extra'], invalid, 2),
    ('C06', [], invalid, 2),
    ('C07', ['{"10":0,"3":0}'], invalid, 2),
    ('C08', ['[true,1]'], invalid, 2),
    ('C09', ['[NaN,1]'], invalid, 2),
    ('C10', ['['*2000+'0'+']'*2000], invalid, 2),
]:
    p = subprocess.run([sys.executable, str(folder / 'checker.py'), *args], capture_output=True, text=True, timeout=5)
    actual = (p.stdout.strip(), p.returncode, bool(p.stderr))
    rows.append((tid, (output, rc, False), actual))
for tid, expected, actual in rows:
    print(f'{tid}: {"PASS" if expected == actual else "FAIL"} | expected={expected!r} | actual={actual!r}')
passed = sum(expected == actual for _, expected, actual in rows)
print(f'{passed}/{len(rows)} passed')
sys.exit(0 if passed == len(rows) else 1)
