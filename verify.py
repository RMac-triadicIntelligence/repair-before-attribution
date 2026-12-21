"""Replay these tests in a temporary directory. Saved results are read-only."""
from pathlib import Path
import json, sys, subprocess, tempfile, hashlib
R = Path(__file__).resolve().parent
S = R/'results'

def check(ok, message):
    if not ok:
        raise SystemExit('FAIL: '+message)

def command(file, *params):
    return subprocess.run([sys.executable,'-B',str(file),*map(str,params)],cwd=R,check=True,
                          stdout=subprocess.PIPE).stdout
def same(actual,file):
    check(json.loads(actual)==json.loads((S/file).read_bytes()),'mismatch in '+file)
def basic():
    for line in (R/'SHA256SUMS').read_text().splitlines():
        h,n=line.split('  ',1)
        check(hashlib.sha256((R/n).read_bytes()).hexdigest()==h,n)
    print('PASS  Package manifest',flush=True)
    same(command(R/'tools/half_turn.py',R/'data'),'relationship.json')
    print('PASS  WAV sums, shared silence and all half-turn actions',flush=True)
    same(command(R/'tools/crosscheck.py',R),'crosscheck.json')
    print('PASS  Separate-stem correlations, grid, rounding and attribution',flush=True)
def grid():
    with tempfile.TemporaryDirectory() as temp:
        same(command(R/'tools/grid.py',temp),'summary.json')
        for name in ['grid.csv','calibration.csv','disclosed.csv','histories.csv','summary.json']:
            check((S/name).read_bytes()==(Path(temp)/name).read_bytes(),name)
    print('PASS  All full-grid outputs reproduced exactly',flush=True)
def player(path):
    p=Path(path).resolve()
    for track in ['First.wav','Second.wav']:
        check((p/'docs/sky'/track).read_bytes()==(R/'data'/track).read_bytes(),track)
    same(command(p/'research/verify.py'),'original-measurements.json')
    saved=json.loads((S/'browser-replay.json').read_bytes())
    new=json.loads(command(p/'research/browser.py'))
    print('Reference browser',saved.pop('chromium'),'current browser',new.pop('chromium'))
    check(saved==new,'browser output or player file digests changed')
    print('PASS  Original browser measurements matched, excluding browser version')
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true',help='rerender every grid mix with NumPy')
    parser.add_argument('--player',type=Path,help='path to a trusted original a-light-left-on checkout')
    a=parser.parse_args()
    basic()
    if a.full:grid()
    if a.player:player(a.player)
