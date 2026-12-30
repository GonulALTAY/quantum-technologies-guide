"""Simple exact numerical illustrations of quantum concepts."""
import numpy as np

def state(theta,phi=0):
    return np.array([np.cos(theta/2),np.exp(1j*phi)*np.sin(theta/2)],complex)

def interference(phi):
    h=np.array([[1,1],[1,-1]])/np.sqrt(2)
    v=state(np.pi/2,phi)
    return abs(v)**2,abs(h@v)**2

def ramsey(detuning_hz,time_s,t2_s):
    """Simplified Ramsey signal: readout P0 with exponential contrast.
    Assumes ideal preparation/readout and one exponential coherence envelope.
    """
    if time_s<0 or t2_s<=0:raise ValueError("Positive T2, nonnegative sensing time required")
    return .5*(1+np.exp(-time_s/t2_s)*np.cos(2*np.pi*np.asarray(detuning_hz)*time_s))

def kernel(angles):
    a=np.asarray(angles,float)
    if a.ndim!=1 or len(a)<1 or not np.all(np.isfinite(a)):raise ValueError("Finite 1D angles required")
    v=np.array([state(t) for t in a])
    return abs(v.conj()@v.T)**2

def classical_kernel(angles):
    a=np.asarray(angles,float)
    return np.cos((a[:,None]-a[None,:])/2)**2
