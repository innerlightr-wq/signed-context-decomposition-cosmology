#!/usr/bin/env python3
"""Run the complete non-plotting audit from any directory; requires test deps."""
from pathlib import Path
import json
import subprocess
import sys

root = Path(__file__).resolve().parents[1]

def run(*args, capture=False):
    return subprocess.run([sys.executable, *args], cwd=root, check=True,
                          text=True, stdout=subprocess.PIPE if capture else None)

run('-m', 'pytest', '-q')
run('signedctx.py', '--validate')
for path in sorted((root/'examples').glob('*.py')):
    run(str(path))
for script, certificate in [('verify_exact.py','exact-results.json'),
                            ('verify_thermal.py','thermal-results.json')]:
    result = json.loads(run(str(root/'verification'/script),capture=True).stdout)
    assert result == json.loads((root/'verification'/certificate).read_text())
    print(f'{script}: exact reference certificate matches')
run('verification/verify_manuscript_numbers.py')
print('Full non-plotting audit passed.')
