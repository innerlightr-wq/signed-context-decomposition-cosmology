#!/usr/bin/env python3
"""Rebuild the two manuscript figures; visualization, not a proof certificate."""
from pathlib import Path
from fractions import Fraction as F
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parents[1] / 'paper' / 'figures'
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({'font.size': 10, 'axes.spines.top': False,
                     'axes.spines.right': False, 'pdf.fonttype': 42})
x,y,z = F(125,108)*F('0.0181')**2,F(95,72)*F('0.0203')**2,F(49,6)*F('0.0189')**2
m=abs(x-y-z)
kactual=1-m/(x+F(17,5)*y+F(15,7)*z)
r0=float(z/m)
bound=1-m/(F(17,5)*m-F(44,35)*z)
r=np.sort(np.r_[np.linspace(0,2.4,700),6/11,1,r0])
bp=1+22*r/7
bn=np.where(r<=1,17/5-44*r/35,22*r/7-1)
fig,ax=plt.subplots(figsize=(7.4,3.8),layout='constrained')
ax.plot(r,1-1/bp,'--',color='#b45309',label='Positive-net branch')
ax.plot(r,1-1/bn,'--',color='#2563eb',label='Negative-net branch')
ax.plot(r,1-1/np.minimum(bp,bn),color='#111827',lw=2,label='Sharp lower envelope')
ax.scatter([r0],[float(kactual)],color='#9f1239',label='Nominal actual value',zorder=5)
ax.scatter([r0],[float(bound)],facecolors='white',edgecolors='#9f1239',zorder=5)
ax.vlines(r0,float(bound),float(kactual),color='#9f1239',lw=1)
ax.axvline(6/11,color='0.7',ls=':',lw=.8)
ax.axvline(1,color='0.7',ls=':',lw=.8)
ax.set(xlabel=r'$r=z/m$',ylabel=r'Level 2 cancellation $\kappa_2$',xlim=(0,2.4),ylim=(0,1))
ax.legend(fontsize=8,loc='lower right')
ax.grid(axis='y',alpha=.18)
fig.savefig(OUT/'sharp-envelope.pdf',metadata={'CreationDate':None,'ModDate':None})
plt.close(fig)
fig,axes=plt.subplots(1,2,figsize=(8,3.5),layout='constrained')
vals=[(x,-y,-z),(x,-F(11,5)*y,F(6,5)*y,-F(11,7)*z,F(4,7)*z)]
labels=[['Y','Weak','Strong'],['Y fermion','Weak gauge','Weak fermion','Strong gauge','Strong fermion']]
for ax,v,l,title in zip(axes,vals,labels,['Level 1: gauge factors','Level 2: beta-coefficient pieces']):
    vf=[float(a*1000) for a in v]
    ax.bar(l,vf,color=['#2563eb' if a>0 else '#b91c1c' for a in v])
    ax.axhline(0,color='black',lw=.6)
    ax.set_title(title,fontsize=10)
    ax.set_ylim(-5,2)
    ax.tick_params(axis='x',rotation=45,labelsize=8)
    ax.set_ylabel(r'Contribution ($10^{-3}$)')
    ax.grid(axis='y',alpha=.18)
fig.savefig(OUT/'levels.pdf',metadata={'CreationDate':None,'ModDate':None})
print('Wrote paper/figures/sharp-envelope.pdf and levels.pdf')
