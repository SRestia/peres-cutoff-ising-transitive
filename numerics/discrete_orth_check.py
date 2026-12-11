# Independent discrete-record check of (6) difference formula and (7) orthogonality, plus B7 (T_i=S_i) and
# negative controls (dist <= max(2,r)). Graph: cycle C8 (diameter 4). Slots: fixed vertex order; each slot skips w.p. 1/2,
# else heat-bath write. Record per slot in {skip,+,-}. O_i = records at slots not at vertex i, plus Y_i.
import os; os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np, itertools, sys
n=8; nb=[[(v-1)%n,(v+1)%n] for v in range(n)]
dist=lambda a,b: min((a-b)%n,(b-a)%n)
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
order=list(rng.permutation(n))+list(rng.choice(n,4,replace=False)); K=len(order)
u=0.55; beta=np.arctanh(u)
x0=rng.choice([-1,1],n)
U=[2,5]   # later segment essential inputs (deterministic), Z=g(Y_U)
gtab={(a,b):rng.normal() for a in (-1,1) for b in (-1,1)}
recs=np.array(list(itertools.product([0,1,2],repeat=K)),dtype=np.int8)  # 0 skip,1 '+',2 '-'
M=len(recs)
def run(x):
    X=np.tile(np.array(x,float),(M,1)); logp=np.zeros(M)
    for k,v in enumerate(order):
        m=X[:,nb[v]].sum(1); pp=np.exp(beta*m)/(2*np.cosh(beta*m))
        r=recs[:,k]
        logp+=np.where(r==0,np.log(.5),np.where(r==1,np.log(.5*pp),np.log(.5*(1-pp))))
        X[:,v]=np.where(r==1,1.,np.where(r==2,-1.,X[:,v]))
    return np.exp(logp),X
def flip(x,i): y=np.array(x).copy(); y[i]*=-1; return y
cache={}
def law(x):
    key=tuple(x)
    if key not in cache: cache[key]=run(x)
    return cache[key]
def obs_key(i,X):
    cols=[k for k,v in enumerate(order) if v!=i]
    base=recs[:,cols].astype(np.int64)
    code=np.zeros(M,np.int64)
    for c in range(base.shape[1]): code=code*3+base[:,c]
    return code*2+(X[:,i]>0)
def S(i,x):
    p,X=law(x); q,Xq=law(flip(x,i))
    kp=obs_key(i,X); kq=obs_key(i,Xq)
    L=np.bincount(kp,weights=p,minlength=2*3**K); Lq=np.bincount(kq,weights=q,minlength=2*3**K)
    return Lq[kp]/L[kp]-1.0   # S_i^x as function on record space (evaluated under start x)
active=(recs!=0)
def H(i):
    # minimal length of ordered simple path i=v0,...,vr in U using active slots of v1..vr (strictly increasing)
    best=np.full(M,99)
    if i in U: best[:]=0
    # DFS over simple paths; track earliest time reachable along path
    def dfs(path,tprev):
        v=path[-1]
        for w in nb[v]:
            if w in path: continue
            slots=[k for k,vv in enumerate(order) if vv==w]
            # earliest active slot of w after tprev
            t=np.full(M,10**6)
            for k in reversed(slots):
                t=np.where(active[:,k]&(k>tprev),k,t)
            ok=t<10**6
            r=len(path)
            if w in U:
                upd=ok&(best>r); best[upd]=r
            if ok.any() and r<n-1: dfs(path+[w],np.where(ok,t,10**6))
    dfs([i],np.full(M,-1))
    return best
p,X=law(x0); Z=np.array([gtab[(a,b)] for a,b in zip(X[:,U[0]].astype(int),X[:,U[1]].astype(int))])
EZ=(p*Z).sum()
print("order",order,"x0",x0.tolist(),"U",U)
res=[]
for i in range(n):
    Si=S(i,x0); Hi=H(i)
    q,Xq=law(flip(x0,i)); Zq=np.array([gtab[(a,b)] for a,b in zip(Xq[:,U[0]].astype(int),Xq[:,U[1]].astype(int))])
    diff=(q*Zq).sum()-EZ
    T=Si*(Hi<99)
    lhs=(p*(Z-EZ)*T).sum(); lhsS=(p*(Z-EZ)*Si).sum()
    res.append((i,diff,lhs,lhsS,(p*Si).sum(),(p*Si*Si).sum(),(p*T*T).sum()))
    print(f"i={i} diff={diff:+.6f}  E[(Z-EZ)S_i H]={lhs:+.6f}  E[(Z-EZ)S_i]={lhsS:+.6f}  ES={res[-1][4]:+.1e}  ES^2={res[-1][5]:.4f} ET^2={res[-1][6]:.4f}")
print("--- cross terms E[S_i S_j H_ir H_jr] ---")
Ss={i:S(i,x0) for i in range(n)}; Hs={i:H(i) for i in range(n)}
for i in range(n):
    for j in range(i+1,n):
        d=dist(i,j)
        e0=(p*Ss[i]*Ss[j]).sum()
        line=f"d={d} (i,j)=({i},{j}) E[SiSj]={e0:+.2e}"
        for r in range(0,4):
            e=(p*Ss[i]*Ss[j]*(Hs[i]==r)*(Hs[j]==r)).sum()
            line+=f" r{r}:{e:+.2e}{'*' if d>max(2,r) else ''}"
        print(line)
