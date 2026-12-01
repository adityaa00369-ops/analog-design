"""Three-capacitor linear startup; body gm is optional, MOS capacitances omitted."""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eigvals
from scipy.optimize import brentq


def solve(cg, cd, gm=8.340e-3, ro=36000., gmb=0.):
    # [gate, drain, source, output]; a grounded bulk contributes -gmb*vs.
    rg=1/(1/182000+1/100000)
    conductance=np.diag([1/rg,1/1400,1/218,1/10000])
    drain=np.array([gm,1/ro,-gm-gmb-1/ro,0.])
    conductance[1]+=drain; conductance[2]-=drain
    capacitance=np.diag([cg,cd,22.1e-6,cd])
    capacitance[1,3]=capacitance[3,1]=-cd
    drive=np.array([cg,0,0,0.])
    def transfer(s):
        return np.linalg.solve(conductance+s*capacitance,s*drive)[3]
    eig=eigvals(-conductance,capacitance)
    finite=eig[np.isfinite(eig)]
    assert len(finite)==3 and np.max(abs(finite.imag))<1e-8
    poles=np.sort(finite.real)
    assert np.max(poles)<0
    gain=-gm/(1/1400+1/10000+1/ro)
    zero=-1/(218*22.1e-6)
    w=2*np.pi*1000
    # Normal operating-point initialization with the cosine source at +2 mV:
    # incremental input is 2mV*(cos(wt)-1), all node perturbations start at 0.
    coeff=np.array([gain*p*p*(p-zero)/np.prod([p-q for q in poles if q != p])
                    *(-.002*w*w/(p*(p*p+w*w))) for p in poles])
    steady=.002*transfer(1j*w)
    assert abs(steady.real+sum(coeff))<1e-10
    edge=brentq(lambda f:abs(transfer(2j*np.pi*f))-abs(gain)/np.sqrt(2),1,1e4)
    def waveform(t):
        t=np.asarray(t)
        return np.real(steady*np.exp(1j*w*t))+np.sum(coeff[:,None]*np.exp(poles[:,None]*t),axis=0)
    return dict(poles_per_s=poles.tolist(),time_constants_ms=(-1000/poles).tolist(),
                startup_coefficients_V=coeff.tolist(),output_peak_V=float(abs(steady)),
                output_phase_deg=float(np.angle(steady,deg=True)),fL_Hz=float(edge)),waveform


def main():
    root=Path(__file__).resolve().parents[1]
    data={name:solve(cg,cd)[0] for name,cg,cd in
          [('original',24.7e-9,140.1e-9),('corrected',123e-9,1e-6)]}
    (root/'results'/'shared-startup.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))


if __name__=='__main__': main()
