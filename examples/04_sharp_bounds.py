"""Exact sharp bounds at fixed amplitude magnitude m and strong channel z.

Run: python examples/04_sharp_bounds.py
These are closed-orthant algebraic fibers, not trajectories of the running SM.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from signedctx import exact_descriptors, exact_reference, fiber_bounds, fiber_point, gross_levels

reference = exact_reference()['level1']
x,y,z = reference['values'][0], -reference['values'][1], -reference['values'][2]
m = abs(reference['net'])
print(f'Planck benchmark m={m}, z={z}, z/m={z/m}')
for level in (1,2):
    b = fiber_bounds(m,z,level)
    gross = gross_levels(x,y,z)[level-1]
    print(f"Level {level}: minimum gross={b['gross_min']}; "
          f"minimum kappa={float(b['kappa_min']):.8f}; "
          f"benchmark kappa={float(1-m/gross):.8f}")
print('Level 2 minimizing branch switches at z/m=6/11:')
for z in (F(1,2),F(6,11),F(3,5)):
    b = fiber_bounds(1,z)
    print(f"  z/m={z}: minimizing branches={b['minimizing_branches']}; "
          f"endpoint kappas={b['branch_kappa_min']}")
print('API t is displacement from the endpoint; manuscript t denotes y itself.')
print('The invisible direction (x,y)->(x+t,y+t) preserves amplitude and fixed z:')
for t in (0,1,10,1000):
    point = fiber_point(1,F(6,11),-1,t)
    gross = gross_levels(*point)[1]
    print(f'  t={t}: (x,y,z)={point}; kappa_2={float(1-1/gross):.8f}')
print('For m>0, kappa approaches 1 but never attains it.')
print('Strictly positive couplings require z>0,t>0: lower bounds are infima.')
print('At m=0 every positive-gross point has kappa=1; the origin is undefined:',
      exact_descriptors([0,0,0])['kappa'])
print('Higher perturbative order is not a refinement:')
for values in ([2,-1],[2,-1,1]):
    print(f"  {values}: kappa={exact_descriptors(values)['kappa']}")
