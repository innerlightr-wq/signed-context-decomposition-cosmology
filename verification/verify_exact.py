#!/usr/bin/env python3
"""Independent exact arithmetic checks; standard library only; no production imports."""
from fractions import Fraction as F
from itertools import product
import json

def k(vals):
    g=sum(map(abs,vals)); return None if not g else 1-F(abs(sum(vals)))/g

def quantities(a):
    x=F(125,108)*a[0]**2; y=F(95,72)*a[1]**2; z=F(49,6)*a[2]**2
    pieces=(F(0),x,-F(11,5)*y,F(6,5)*y,-F(11,7)*z,F(4,7)*z)
    g1=x+y+z; g2=x+F(17,5)*y+F(15,7)*z; m=abs(x-y-z)
    assert sum(pieces)==x-y-z and sum(map(abs,pieces))==g2
    gp=m+F(22,7)*z
    gn=F(22,7)*z-m if z>=m else F(17,5)*m-F(44,35)*z
    lo=min(gp,gn)
    return dict(x=x,y=y,z=z,net=x-y-z,m=m,g1=g1,g2=g2,k1=k((x,-y,-z)),k2=k(pieces),g2_min_plus=gp,g2_min_minus=gn,k2_min=1-m/lo,k1_min=1-m/max(m,2*z-m))

def show(d): return {key: {'exact':str(v),'decimal':float(v)} for key,v in d.items()}
nom=tuple(map(F,('0.0181','0.0203','0.0189')))
r=quantities(nom)
# Exhaustive rational test grid: both signed branches, both gross formulae,
# endpoints, inversion, sharp bound, and ordering of levels.
checks=0
for m,z in product([F(i,7) for i in range(15)],repeat=2):
    for s in (-1,1):
        L=max(F(0),-z-s*m)
        for step in [F(0),F(1,101),F(1,3),F(1),F(100)]:
            y=L+step; x=y+z+s*m
            assert x>=0 and y>=0 and abs(x-y-z)==m
            g1=x+y+z; g2=x+F(17,5)*y+F(15,7)*z
            assert g1==2*y+2*z+s*m
            assert g2==F(22,5)*y+F(22,7)*z+s*m
            assert g2>=g1
            assert g1>=max(m,2*z-m)
            bp=m+F(22,7)*z
            bn=F(22,7)*z-m if z>=m else F(17,5)*m-F(44,35)*z
            assert g2>=min(bp,bn)
            assert (bp<=bn)==(z<=F(6,11)*m) if m else bp==bn
            assert y==F(5,22)*(g2-F(22,7)*z-s*m)
            if g2:
                kap=1-m/g2
                if m: assert kap<1 and g2==m/(1-kap)
                else: assert kap==1
            checks+=1
# Rounded-to-four-decimal input box. A multi-affine ratio in squared
# couplings has extrema at vertices when denominator stays positive.
corners=[quantities(tuple(a+e*F(1,20000) for a,e in zip(nom,eps))) for eps in product((-1,1),repeat=3)]
ranges={key:{'low':show({'v':min(c[key] for c in corners)})['v'],'high':show({'v':max(c[key] for c in corners)})['v']} for key in r}
# Explicit manuscript counterexamples.
assert k((1,-1))==k((2,-1,-1))==1
assert k((1,-1,2,-2))==k((0,2,-2))==1
assert k((2,-1,-1))==1 and k((0,)) is None
assert k((2,-1))==F(2,3)
assert k((2,-1,F(1,10)))<F(2,3)
assert k((2,-1,-F(1,10)))>F(2,3)
assert k((2,-1,1,-1))>F(2,3)
assert sum((2,-1))==-sum((-2,1))
result={'nominal':show(r),'rounding_box':ranges,'grid_checks':checks,'counterexamples':'passed'}
print(json.dumps(result,indent=2))
