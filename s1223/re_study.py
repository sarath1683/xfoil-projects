import subprocess, os
import numpy as np
import matplotlib.pyplot as plt

XFOIL = "xfoil"
AIRFOIL = "s1223.dat"

def run_xfoil(re, xtr, tag):
    polar = f"polar_{tag}.txt"
    if os.path.exists(polar):
        os.remove(polar)
    cmds = f"""LOAD {AIRFOIL}
PPAR
N
200


OPER
VISC {re}
VPAR
N 9
XTR {xtr} {xtr}

ITER 300
PACC
{polar}

ASEQ -2 18 0.5
PACC

QUIT
"""
    r = subprocess.run([XFOIL], input=cmds, text=True, capture_output=True)
    if not os.path.exists(polar):
        print(f"{tag}: no polar! code={r.returncode}\n", r.stdout[-800:], r.stderr[-500:])
        return None
    d = np.loadtxt(polar, skiprows=12, ndmin=2)
    print(f"{tag}: {len(d)} converged angles")
    return d

cases = [
    ("Model Re 0.5M (free)",    5e5,   1.0,  "m_free", "C0", "-"),
    ("Track Re 1.3M (free)",    1.3e6, 1.0,  "t_free", "C1", "-"),
    ("Model Re 0.5M (tripped)", 5e5,   0.05, "m_trip", "C0", "--"),
    ("Track Re 1.3M (tripped)", 1.3e6, 0.05, "t_trip", "C1", "--"),
]

fig, ax = plt.subplots(1, 3, figsize=(15, 4.5))
for label, re, xtr, tag, c, ls in cases:
    d = run_xfoil(re, xtr, tag)
    if d is None:
        continue
    a, cl, cd, xt = d[:, 0], d[:, 1], d[:, 2], d[:, 5]
    ax[0].plot(a, cl, ls, color=c, label=label)
    ax[1].plot(cd, cl, ls, color=c)
    if xtr == 1.0:
        ax[2].plot(a, xt, ls, color=c, label=label)

ax[0].set(xlabel="α [°]", ylabel="$C_L$", title="Lift curve")
ax[1].set(xlabel="$C_D$", ylabel="$C_L$", title="Drag polar")
ax[2].set(xlabel="α [°]", ylabel="Upper-surface transition x/c",
          title="Where the boundary layer turns turbulent")
for x in ax:
    x.grid(alpha=0.3)
ax[0].legend(fontsize=8); ax[2].legend(fontsize=8)
plt.tight_layout()
plt.savefig("s1223_reynolds.png", dpi=200)
print("saved s1223_reynolds.png")
