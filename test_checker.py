import json
from pathlib import Path
from time import perf_counter
from checker import check
from baseline import check as baseline

cases = json.loads(Path(__file__).with_name('cases.json').read_text())
start = perf_counter()
results = []
for tid, stock, request, expected in cases:
    row = [tid, stock, request, expected, baseline(stock, request), check(stock, request)]
    results.append(row)
    print(tid, 'baseline:', 'PASS' if row[4] == expected else 'FAIL', '| final:', 'PASS' if row[5] == expected else 'FAIL', '|', row[5])
print('Test runtime:', round((perf_counter() - start)*1000, 3), 'ms')
assert all(row[3] == row[5] for row in results)
assert check(10, 3) == check(10, 3)
assert check(10, 10) == 'AVAILABLE'
assert check(float('nan'), 1).startswith('INVALID')
assert check(float('inf'), 1).startswith('INVALID')
assert check(True, 1).startswith('INVALID')
Path(__file__).with_name('code-results.json').write_text(json.dumps(results, indent=2))
