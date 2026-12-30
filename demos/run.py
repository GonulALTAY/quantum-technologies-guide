from pathlib import Path
import csv,json,platform
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from demos.models import *
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"results";FIG=ROOT/"figures"
OUT.mkdir(exist_ok=True);FIG.mkdir(exist_ok=True)
SEED=20261230
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,"grid.alpha":.2})
def write(name,rows):
    with (OUT/name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def save(fig,name):
    fig.tight_layout();fig.savefig(FIG/name,dpi=165,bbox_inches="tight");plt.close(fig)
def main():
    rng=np.random.default_rng(SEED)
    rows=[]
    for phi in np.linspace(0,2*np.pi,41):
        before,after=interference(phi)
        p=float(np.clip(after[0],0,1));k=int(rng.binomial(512,p))
        rows.append(dict(phase_rad=phi,p0_z_before=before[0],p0_after_H=p,analytic=np.cos(phi/2)**2,mixture_p0=.5,synthetic_shots=512,zero_count=k))
    write("interference.csv",rows)
    fig,ax=plt.subplots(figsize=(7.4,4))
    x=[r["phase_rad"] for r in rows]
    ax.plot(x,[r["p0_after_H"] for r in rows],color="#2563a6",lw=2,label="Coherent state after H")
    ax.axhline(.5,ls="--",color="#64748b",label="Incoherent mixture")
    ax.scatter(x,[r["zero_count"]/512 for r in rows],s=15,color="#d97706",label="512 synthetic shots")
    ax.set(xlabel="Relative phase (rad)",ylabel="Probability of outcome 0",ylim=(-.04,1.04),title="Interference makes relative phase observable")
    ax.legend(loc="upper center",bbox_to_anchor=(.5,-.25),ncol=2);save(fig,"interference.png")
    # Synthetic signal response for different sensing intervals, same illustrative T2.
    rows=[]
    f=np.linspace(-250,250,201);t2=.015
    fig,ax=plt.subplots(figsize=(7.4,4))
    for t in [.002,.006,.015]:
        p=ramsey(f,t,t2)
        rows.extend(dict(detuning_hz=x,time_s=t,t2_s=t2,probability=y) for x,y in zip(f,p))
        ax.plot(f,p,label=f"{t*1000:g} ms interrogation")
    write("ramsey.csv",rows)
    ax.set(xlabel="Detuning (Hz)",ylabel="Modeled readout P(0)",ylim=(0,1),title="Longer sensing time: higher phase sensitivity, lower contrast")
    ax.legend(loc="upper center",bbox_to_anchor=(.5,-.25),ncol=3);save(fig,"ramsey.png")
    # Product fidelity kernel of a single, real-rotation encoded qubit.
    a=np.linspace(0,np.pi,21);k=kernel(a);ref=classical_kernel(a);err=float(np.max(abs(k-ref)))
    write("feature_kernel.csv",[dict(angle_i=x,angle_j=y,quantum_fidelity=k[i,j],classical_formula=ref[i,j]) for i,x in enumerate(a) for j,y in enumerate(a)])
    fig,axs=plt.subplots(1,2,figsize=(8.4,4.1),layout="constrained")
    for ax,m,title in zip(axs,[k,ref],["State overlap","Classical cosine formula"]):
        img=ax.imshow(m,vmin=0,vmax=1,origin="lower",extent=[0,np.pi,0,np.pi],cmap="viridis",aspect="equal")
        ax.set(title=title,xlabel="Angle j (rad)",ylabel="Angle i (rad)")
    fig.colorbar(img,ax=axs,label="Similarity",shrink=.85)
    fig.savefig(FIG/"feature_kernel.png",dpi=165,bbox_inches="tight");plt.close(fig)
    meta={"source":"local NumPy ideal calculations, seed-based synthetic shots; Ramsey illustrative model","seed":SEED,"python":platform.python_version(),"numpy":np.__version__,"matplotlib":matplotlib.__version__,"hardware_runs":0,"feature_kernel_max_formula_difference":err}
    # Explicit numeric reference check for all phase angles.
    meta["interference_max_formula_difference"]=float(max(abs(interference(p)[1][0]-np.cos(p/2)**2) for p in np.linspace(0,2*np.pi,41)))
    (OUT/"metadata.json").write_text(json.dumps(meta,indent=2)+"\n")
    print(json.dumps(meta,indent=2))
if __name__=="__main__":main()
