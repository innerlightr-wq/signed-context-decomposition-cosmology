#!/usr/bin/env python3
"""Independent table, directed-rounding and capped-fibre checks; no production imports."""
from fractions import Fraction as F
from itertools import product
from math import pi
from pathlib import Path
import runpy
import contextlib
import io
with contextlib.redirect_stdout(io.StringIO()):
    d=runpy.run_path(str(Path(__file__).with_name('verify_exact.py')))
r=d['r']; corners=d['corners']
assert r['z']/r['m']==F(63011844,66566159)
assert 1-r['m']/r['g2_min_plus']==F(198037224,264603383)
assert F('0.547507743029740')<=r['k2_min']
for key,lo,hi in [('k1','0.195575607657619','0.199405316986629'),('k2','0.635730938282333','0.637358819306239'),('k2_min','0.547062552030574','0.547955023409814')]:
    assert F(lo)<=min(c[key] for c in corners)
    assert max(c[key] for c in corners)<=F(hi)
for c in corners:
    assert c['net']<0 and F(6,11)*c['m']<c['z']<c['m']
for m,z in product([F(i,11) for i in range(12)],repeat=2):
    for sigma in (-1,1):
        ell=max(F(0),-z-sigma*m)
        for step in [F(0),F(1,7),F(100)]:
            y=ell+step; x=y+z+sigma*m
            g1=x+y+z;g2=x+F(17,5)*y+F(15,7)*z
            assert g2==F(11,5)*g1-F(44,35)*z-F(6,5)*sigma*m
            assert sigma*m==F(5,6)*(F(11,5)*g1-F(44,35)*z-g2)
            for X,Y in [(x,y),(x+1,y+1),(max(F(0),x-F(1,2)),y+1)]:
                U=min(Y,X-z-sigma*m)
                assert (ell<=y<=U)==(x<=X and y<=Y)
assert sum((1-2,2))==1 and sum(map(abs,(1-2,2)))>abs(1)
new=1125/(7*(2*pi)**4)*float(r['m'])**2/(106.25**2)
old=new*759/1125
print('All exact final manuscript checks passed.')
print('New amplitude',new,'old amplitude',old)
print('positive lower endpoint',float(F(198037224,264603383)))
