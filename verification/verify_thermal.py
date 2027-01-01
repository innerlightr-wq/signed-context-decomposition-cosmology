#!/usr/bin/env python3
"""Independent exact group/RG arithmetic. No production imports.
Source coefficients: Arnold--Zhai hep-ph/9410360v1 Eq(5.1).
Checks arithmetic consistency, not the validity of thermal QFT or cosmology.
"""
from fractions import Fraction as F
from itertools import product
import json

# Coefficient vectors (CA^2, CA*SF, SF^2): fixed-mu logarithm vs RG.
# L = 22/3 CA²+47/3 CA SF−20/3 SF² = (2CA+5SF)(11CA−4SF)/3.
log_poly = (F(22,3),F(47,3),F(-20,3))
product_poly = (F(2*11,3),F(5*11-2*4,3),F(-5*4,3))
assert log_poly == product_poly
records=[]
for name,d,c,f,expected_p,expected_b,expected_coef in [
    ('U1',1,0,5,F(25,144),F(-20,3),F(125,108)),
    ('SU2',3,2,3,F(19,48),F(10,3),F(-95,72)),
    ('SU3',8,3,3,F(7,6),F(7),F(-49,6)),
]:
    A=F(d*(2*c+5*f),288); b=F(11*c-4*f,3)
    p=2*A
    trace_running=-2*A*b  # coefficient of alpha² after g^4=16*pi² alpha²
    trace_log=-F(d,144)*(log_poly[0]*c*c+log_poly[1]*c*f+log_poly[2]*f*f)
    assert p==expected_p and b==expected_b
    assert trace_log==trace_running==expected_coef
    records.append(dict(group=name,P=str(p),b=str(b),coefficient=str(trace_running)))
# Identity evaluated away from the three reference groups, including zero beta.
for d,c,f in product(range(1,10),range(9),range(13)):
    A=F(d*(2*c+5*f),288); b=F(11*c-4*f,3)
    assert -2*A*b == -F(d,432)*(22*c*c+47*c*f-20*f*f)
assert F(11*4-4*11,3)==0
assert 3*(F(6,36)+F(12,9)+F(3,9)+F(2,4)+1)/2==5
assert F(3,2)*(2*F(1,2)+F(1,2)+F(1,2))==3
assert F(3,2)*(3*F(1,2)+F(1,2))==3
# Exact normalization ratios, not a floating-point pi certificate.
assert F(1125,759)==F(375,253)
assert F(1125,7*16)/F(425,4)**2==F(9,10115)
a=F('0.0181')
assert F(5,12)*(F(5,3)*a)**2==F(125,108)*a*a
print(json.dumps({'group_checks':records,'polynomial_identity':'passed',
                  'additional_group_checks':9*9*13,
                  'Weyl_counts':'passed','amplitude_correction':'375/253'},indent=2))
