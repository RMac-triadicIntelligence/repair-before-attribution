"""Check the published grid via unmixed stem products only. Python 3.10+.

Run python3 tools/crosscheck.py [project_root]. No NumPy or grid.py required.
"""
import csv
import json
import math
import operator
import sys
import wave
from array import array
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
N = 32
offsets = range(N)

def check(good, description):
    if not good:
        raise ValueError(description)

def samples(name):
    with wave.open(str(root/'data'/name)) as stream:
        check(stream.getparams()[:5] == (2,2,48000,522240,'NONE'), 'Unexpected WAV format')
        audio = array('h',stream.readframes(522240))
    if sys.byteorder != 'little':
        audio.byteswap()
    check(len(audio)==1044480,'Unexpected sample count')
    return audio

def corr(a,b,k):
    """Circular inner product of a and b advanced by k grid steps."""
    cut = k * (len(b)//N)
    rotated = b[cut:] + b[:cut]
    if hasattr(math,'sumprod'):
        return math.sumprod(a,rotated)
    return sum(map(operator.mul,a,rotated))

def records(file):
    with (root/'results'/file).open(encoding='utf8',newline='') as fp:
        return list(csv.DictReader(fp))

f,h = samples('First.wav'),samples('Second.wav')
# Expand the quadratic forms before evaluating them. The two cross
# terms at lag 1 use opposite directions, d+1 and d-1.
base = corr(f,f,0)+corr(h,h,0)
selflag = corr(f,f,1)+corr(h,h,1)
cross = [corr(f,h,k) for k in offsets]
energy = [base+2*c for c in cross]
lag = [Fraction(selflag+cross[(k+1)%N]+cross[k-1],energy[k]) for k in offsets]
cal = records('calibration.csv')
check(len(cal)==N,'Calibration size')
for k,r in enumerate(cal):
    check(int(r['difference'])==k and int(r['energy'])==energy[k],'Energy table')
    check(Fraction(int(r['lag_numerator']),int(r['lag_denominator']))==lag[k],'Lag table')

report = {'isolated_energy_sum':base,'isolated_lag_sum':selflag}
summary=json.loads((root/'results/summary.json').read_text(encoding='utf8'))
for label,values in [('energy',energy),('correlation',lag)]:
    gap,i,j=min((abs(values[i]-values[j]),i,j) for i,j in combinations(offsets,2))
    result={'distinct':len(set(values)),'minimum_gap':str(gap),'nearest_offsets':[i,j]}
    check(gap>0 and all(summary[label][k]==v for k,v in result.items()),label)
    report[label]=result

rounded={}
for scale in (100,1000,10000):
    count=Counter(math.floor(Fraction(v*scale,base)+Fraction(1,2)) for v in energy)
    result={'distinct':len(count),'largest_class':max(count.values()),
            'uniquely_decoded_pairs':N*list(count.values()).count(1)}
    check(all(summary['rounded_energy']['one_over_'+str(scale)][k]==v
              for k,v in result.items()),'Rounding')
    rounded[str(scale)]=result
report['rounded_by_denominator']=rounded

grid=records('grid.csv')
check(Counter((int(r['flute']),int(r['hum'])) for r in grid)==Counter(product(offsets,repeat=2)),
      'Phase pairs')
for r in grid:
    x,y=int(r['flute']),int(r['hum'])
    d=(y-x)%N
    check(int(r['difference'])==d and int(r['energy'])==energy[d]
          and Fraction(r['correlation'])==lag[d],'Phase pair statistics')
    for label in ('energy','correlation'):
        g=int(r[label+'_prediction'])
        check((x+g)%N==y and (y-g)%N==x and r[label+'_fix_f']==r[label+'_fix_h']=='1',
              'Either correction aligns')
report['verified_pairs']=len(grid)

# Work backwards from the phase pair to both possible narratives.
expected=Counter()
known=Counter()
for x,y in product(offsets,repeat=2):
    if x==y:
        continue
    d=(y-x)%N
    expected[(y,'flute',N-d,x,y,d)]+=1
    expected[(x,'hum',d,x,y,d)]+=1
    for k in [d,N-d]:
        known[k,'ambiguous' if d==N-d else 'identified']+=1
history=records('histories.csv')
actual=Counter((int(r['entry']),r['moved'],int(r['advance']),int(r['flute']),
                int(r['hum']),int(r['difference'])) for r in history)
check(expected==actual,'Inverse history enumeration')
disclosed=records('disclosed.csv')
check(sorted(int(r['advance']) for r in disclosed)==list(range(1,N)),'Disclosed shifts')
for r in disclosed:
    k=int(r['advance'])
    check(int(r['histories'])==2*N and all(int(r[m])==known[k,m] for m in
          ['identified','ambiguous']),'Known shift classification')
report['hidden_ambiguous']=len(history)
report['disclosed_ambiguous']=sum(known[k,'ambiguous'] for k in offsets)
report['disclosed_identified']=sum(known[k,'identified'] for k in offsets)
check(report['hidden_ambiguous']==summary['attribution']['hidden_advance_ambiguous_histories']
      and report['disclosed_ambiguous']==summary['attribution']['known_advance_ambiguous_histories']
      and report['disclosed_identified']==summary['attribution']['known_advance_unique_histories'],
      'Attribution totals')
print(json.dumps(report,indent=2))
