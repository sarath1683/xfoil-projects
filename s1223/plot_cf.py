import numpy as np, matplotlib.pyplot as plt
cases = [("bl_m_free.txt","Re 0.5M free","C0","-"),
         ("bl_t_free.txt","Re 1.3M free","C1","-"),
         ("bl_m_trip.txt","Re 0.5M tripped","C0","--")]
for f, lab, c, ls in cases:
    d = np.loadtxt(f, skiprows=1, usecols=range(8))
    x, y, cf = d[:,1], d[:,2], d[:,6]
    le = np.argmin(x)          # upper surface only
    plt.plot(x[:le+1], cf[:le+1], ls, color=c, label=lab)
plt.axhline(0, color="k", lw=0.8)
plt.xlabel("x/c"); plt.ylabel("$C_f$ (upper surface)")
plt.title("S1223, α = 8°: laminar separation bubble vs Re and trip")
plt.legend(); plt.grid(alpha=0.3)
plt.savefig("cf_compare.png", dpi=200)
