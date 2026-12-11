import json,glob,math,collections
R=collections.defaultdict(dict)
for f in sorted(glob.glob("log_*.txt")):
    for l in open(f):
        if l.startswith("{"):
            r=json.loads(l); R[(r["graph"],r["n"],r["tanh"])][r["t"]]=r
order=["K4","K33","prism","Q3","Petersen","TruncTet"]
print("graph n tanh | rho8(t=1,2,4,6,10) | late rate vs 2*gap | max_{t>=1.5} rho8(t)/q(t-1) | max_t C_P (t=10) | 1/gap")
for key in sorted(R,key=lambda k:(order.index(k[0]),k[2])):
    d=R[key]; g,n,u=key
    if 10 not in d: continue
    rho=[d[t]["rho8"] for t in (1,2,4,6,10)]
    rate=math.log(d[6]["rho8"]/d[10]["rho8"])/4; gap=1/d[10]["inv_gap"]
    rq=max(d[t]["rho8"]/d[tp]["q"] for t,tp in ((1.5,0.5),(2,1),(3,2),(4,3),(6,4) ,(8,6),(10,8)) if tp in d)  # q at <= t-1
    cps=[d[t]["CP"] for t in d if not math.isnan(d[t]["CP"])]
    print(f"{g:8s} {n:2d} {u:.2f} | "+" ".join(f"{x:.3g}" for x in rho)+f" | {rate:.3f} vs {2*gap:.3f} | {rq:.3f} | {max(cps):.3g} | {1/gap:.3g}")
