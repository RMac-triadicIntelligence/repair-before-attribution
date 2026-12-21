"""Exact finite test on one complete stereo loop. Python 3.10+ and NumPy.
Run from the project root with python3 tools/grid.py OUTPUT_DIRECTORY.
The observer gets only the mixed loop and a calibrated dictionary. Phase
labels are used for simulation, ground truth and evaluating corrections.
"""
import csv
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from collections import defaultdict
import json
from pathlib import Path
import sys
import wave

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
N, STEP, CH = 32, 16320, 2
L = STEP * N
V = range(N)
B = STEP * CH
digests = ['f58f92d1fdb9f4e012dc1ed8d04611476f76b6b52f8edbf567210df99fcf8031',
           'de16642cc6c71cc01ee1c6a6c425bc7cd722c5d886898597ea8ad4de54866ebc']

def check(ok, why):
    if not ok:
        raise ValueError(why)

def read(i):
    path = ROOT/'data'/('First.wav','Second.wav')[i]
    check(sha256(path.read_bytes()).hexdigest()==digests[i], 'new input')
    with wave.open(str(path),'rb') as w:
        check(w.getparams()[:5]==(CH,2,48000,L,'NONE'), 'format')
        signal = np.frombuffer(w.readframes(L),dtype='<i2').astype(np.int64)
    return np.tile(signal,2)

def cut(s,k):
    idx=(k%N)*B
    return s[idx:idx+L*CH]

F, H = map(read,(0,1))
# int64 is sufficient even for the worst possible sum of two int16 recordings.
check(L*CH*(2**16)**2 < 2**63,'accumulator')
def mix(x,y):
    return cut(F,x)+cut(H,y)

def keys(z):
    power=int(z@z)
    product_at_lag=int(z[B:]@z[:-B])+int(z[:B]@z[-B:])
    return power,Fraction(product_at_lag,power)

def write_csv(path,columns,rows):
    with path.open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(columns)
        w.writerows(rows)

def mapping(values):
    lookup=defaultdict(list)
    for d,z in enumerate(values):
        lookup[z].append(d)
    return lookup

def resolve(table,val):
    candidates=table.get(val,())
    return candidates[0] if len(candidates)==1 else None

def classes(table):
    return dict(distinct=len(table),largest_class=max(map(len,table.values())),
                uniquely_decoded_pairs=N*sum(len(z)==1 for z in table.values()),
                ambiguous_offsets=[s for s in table.values() if len(s)>1])

def attribution(out):
    hidden,declared=defaultdict(list),defaultdict(list)
    histories=[]
    for e,m,k in product(V,['flute','hum'],range(1,N)):
        x=(e+k*(m=='flute'))%N
        y=(e+k*(m=='hum'))%N
        d=(y-x)%N
        hidden[x,y].append((e,m,k))
        declared[d,k].append(m)
        histories.append((e,m,k,x,y,d))
    check(len(hidden)==N*(N-1),'pair count')
    for (x,y),options in hidden.items():
        check(set(options)=={(y,'flute',(x-y)%N),(x,'hum',(y-x)%N)},'reverse history')
    counts=[]
    for k in range(1,N):
        labels=[len(set(declared[d,k])) for e,m,t,x,y,d in histories if t==k]
        counts.append([k,len(labels),labels.count(1),labels.count(2)])
        check(labels.count(2)==(2*N if k==N//2 else 0),'known advance')
    write_csv(out/'histories.csv',['entry','moved','advance','flute','hum','difference'],histories)
    write_csv(out/'disclosed.csv',['advance','histories','identified','ambiguous'],counts)
    return dict(nonzero_histories=len(histories),nonaligned_pairs=len(hidden),
        hidden_advance_ambiguous_histories=sum(len(s) for s in hidden.values() if len(s)>1),
        known_advance_unique_histories=sum(s[2] for s in counts),
        known_advance_ambiguous_histories=sum(s[3] for s in counts))

def main(out):
    out.mkdir(exist_ok=True,parents=True)
    f,h=cut(F,0),cut(H,0)
    base=int(f@f)+int(h@h)
    reference=np.tile(f+h,2)
    ref=[keys(mix(0,d)) for d in V]
    methods=['energy','correlation']
    tables=[]
    summary={'steps':N,'step_frames':STEP,'stem_energy_sum':base,'channel_samples':CH*L}
    for j,name in enumerate(methods):
        values=[pair[j] for pair in ref]
        table=mapping(values)
        tables.append(table)
        gap,u,v=min((abs(values[u]-values[v]),u,v) for u,v in combinations(V,2))
        summary[name]=dict(**classes(table),nearest_offsets=[u,v],minimum_gap=str(gap),
                           minimum_gap_in_reference_units=float(gap/(base if j==0 else 1)),
                           unique=0,abstain=0,incorrect=0,correct_actions=0,nonzero_correct_actions=0)
    summary['rounded_energy']={}
    for units in [100,1000,10000]:
        rounded=[(2*units*en+base)//(2*base) for en,c in ref]
        summary['rounded_energy']['one_over_'+str(units)]=classes(mapping(rounded))
    write_csv(out/'calibration.csv',['difference','energy','energy_over_stem_sum','lag_numerator','lag_denominator','lag_ratio'],
            [[d,a,a/base,b.numerator,b.denominator,float(b)] for d,(a,b) in enumerate(ref)])
    rows=[]
    for x,y in product(V,repeat=2):
        z=mix(x,y)
        a,b=keys(z)
        d=(y-x)%N
        check((a,b)==ref[d],'rotation invariance')
        row=[x,y,d,a,str(b)]
        for name,table,value in zip(methods,tables,(a,b)):
            r=summary[name]
            guess=resolve(table,value)
            if guess is None:
                r['abstain']+=1
                row+=['UNKNOWN','','']
                continue
            r['unique']+=1
            r['incorrect']+=int(guess!=d)
            # The correction itself uses only the decoded difference.
            # Compare against two exact rotations of the original summed stems.
            f_ok=np.array_equal(mix(x+guess,y),cut(reference,y))
            h_ok=np.array_equal(mix(x,y-guess),cut(reference,x))
            r['correct_actions']+=int(f_ok)+int(h_ok)
            if d:
                r['nonzero_correct_actions']+=int(f_ok)+int(h_ok)
            row+=[guess,int(f_ok),int(h_ok)]
        rows.append(row)
    write_csv(out/'grid.csv',['flute','hum','difference','energy','correlation',
                 'energy_prediction','energy_fix_f','energy_fix_h',
                 'correlation_prediction','correlation_fix_f','correlation_fix_h'],rows)
    summary['baseline']={'always_zero_correct':sum(x==y for x,y in product(V,repeat=2)),
         'advance_both_one_aligned_after':sum((x+1)%N==(y+1)%N for x,y in product(V,repeat=2)),
         'advance_both_one_repaired_initially_broken':sum(x!=y and (x+1)%N==(y+1)%N for x,y in product(V,repeat=2))}
    half=[]
    for x,y in product((0,16),repeat=2):
        z=mix(x,y).reshape(L,2)
        rests=[int(np.count_nonzero(z[i:i+48960]))==0 for i in (65280,179520)]
        repair=any(rests)
        check(repair==(x!=y),'shared rest rule')
        half.append(dict(flute=x,hum=y,rest3=rests[0],rest6=rests[1],turn_one=repair))
    summary['half_turn_decision']=half
    summary['attribution']=attribution(out)
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf8')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':
    main(Path(sys.argv[1]))
