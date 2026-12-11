# Exact check: rho8(t)=max_x sup_f Gamma(P_t f)(x)/Var_x f(X_t),  C_P(t)=max_x sup_f Var_x f(X_t)/P_t Gamma f(x)
# Heat-bath Glauber, rate 1 per site, zero field ferromagnetic Ising. Gamma f = 1/2 sum_i c_i (f(x^i)-f(x))^2.
import os, sys, time, json
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, networkx as nx
import scipy.linalg as sla, scipy.sparse as sp, scipy.sparse.linalg as spla
from networkx.algorithms.isomorphism import GraphMatcher

def graphs():
    G = {}
    G["K4"] = nx.complete_graph(4)
    G["K33"] = nx.complete_bipartite_graph(3, 3)
    G["prism"] = nx.circular_ladder_graph(3)
    G["Q3"] = nx.convert_node_labels_to_integers(nx.hypercube_graph(3))
    G["Petersen"] = nx.petersen_graph()
    G["TruncTet"] = nx.convert_node_labels_to_integers(nx.truncated_tetrahedron_graph())
    return G

def setup(g, beta):
    n = g.number_of_nodes(); N = 1 << n
    nb = [list(g.neighbors(i)) for i in range(n)]
    s = np.arange(N)
    sig = np.array([((s >> k) & 1) * 2 - 1 for k in range(n)]).T  # N x n
    m = np.stack([sig[:, nb[i]].sum(1) for i in range(n)], 1)
    c = np.exp(-beta * sig * m) / (2 * np.cosh(beta * m))           # flip rates c_i(y)
    E = 0.5 * (sig * m).sum(1)
    logpi = beta * E; logpi -= logpi.max(); pi = np.exp(logpi); pi /= pi.sum()
    rows, cols, vals = [], [], []
    for i in range(n):
        rows.append(s); cols.append(s ^ (1 << i)); vals.append(c[:, i])
    L = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(N, N)).toarray()
    L -= np.diag(L.sum(1))
    return n, N, sig, c, pi, L

def automorphisms(g):
    return [np.array([mp[i] for i in range(g.number_of_nodes())]) for mp in GraphMatcher(g, g).isomorphisms_iter()]

def orbit_reps(n, N, auts):
    s = np.arange(N)
    bits = np.array([(s >> k) & 1 for k in range(n)]).T
    best = s.copy()
    for a in auts:
        img = np.zeros(N, dtype=np.int64)
        for k in range(n):
            img |= bits[:, k].astype(np.int64) << int(a[k])
        best = np.minimum(best, img); best = np.minimum(best, (N - 1) ^ img)
    return np.unique(best)

def semigroup_factory(L, pi):
    r = np.sqrt(pi)
    S = (r[:, None] * L) / r[None, :]
    S = 0.5 * (S + S.T)
    lam, V = np.linalg.eigh(S)
    def Pt(t):
        M = (V * np.exp(lam * t)) @ V.T
        P = (M / r[:, None]) * r[None, :]
        P = np.clip(P, 1e-300, None)
        return P / P.sum(1, keepdims=True)
    gap = -np.sort(lam)[-2]
    return Pt, gap

def rho8_x(P, x, n, c):
    p = P[x]
    xi = [x ^ (1 << i) for i in range(n)]
    D = P[xi] - p[None, :]
    G = (D / p[None, :]) @ D.T
    w = np.sqrt(c[x])
    W = 0.5 * w[:, None] * G * w[None, :]
    return np.linalg.eigvalsh(0.5 * (W + W.T))[-1]

def CP_x(P, x, n, N, c, dense):
    p = P[x]
    s = np.arange(N)
    rows, cols, ws = [], [], []
    for i in range(n):
        y2 = s ^ (1 << i); msk = s < y2
        y, z = s[msk], y2[msk]
        w = 0.5 * (p[y] * c[y, i] + p[z] * c[z, i])
        rows += [y, z]; cols += [z, y]; ws += [-w, -w]
    K = sp.csr_matrix((np.concatenate(ws), (np.concatenate(rows), np.concatenate(cols))), shape=(N, N))
    K = K - sp.diags(np.asarray(K.sum(1)).ravel())
    dm = sp.diags(1 / np.sqrt(p))
    M = (dm @ K @ dm)
    if dense:
        ev = np.linalg.eigvalsh(M.toarray())
        lam2 = ev[1]
    else:
        try:
            ev = spla.eigsh(M.tocsc(), k=2, sigma=-1e-4, which="LM", ncv=30, maxiter=50000, return_eigenvectors=False)
            ev = np.sort(ev); lam2 = ev[1]
        except Exception:
            lam2 = np.linalg.eigvalsh(M.toarray())[1]
    return 1.0 / lam2

def main():
    which = sys.argv[1:] or None
    gs = graphs()
    tanhs = [float(a) for a in os.environ.get("TANHS","0.2,0.45,0.55").split(",")]
    cpts = None if not os.environ.get("CPTS") else [float(a) for a in os.environ["CPTS"].split(",")]
    ts = [0.25, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 10]
    out = []
    for name, g in gs.items():
        if which and name not in which: continue
        n = g.number_of_nodes()
        auts = automorphisms(g)
        for u in tanhs:
            beta = np.arctanh(u)
            t0 = time.time()
            n_, N, sig, c, pi, L = setup(g, beta)
            reps = orbit_reps(n, N, auts)
            Pt, gap = semigroup_factory(L, pi)
            for t in ts:
                P = Pt(t)
                if name == "Q3" and t == 1:   # cross-check against expm
                    Pe = sla.expm(t * L); err = np.abs(Pe - P).max()
                else: err = None
                plus = N - 1
                q = float(P[plus] @ sig[:, 0])          # E_+ X_t(o)
                r8 = [(rho8_x(P, int(x), n, c), int(x)) for x in reps]
                r8max, r8arg = max(r8)
                dense = N <= 1024
                if cpts is None or t in cpts:
                    nrep = int(os.environ.get("CPREPS", "0"))
                    if nrep:
                        rk = sorted(r8, reverse=True)
                        sub = [plus] + [xx for _, xx in rk[:nrep]] + list(np.random.default_rng(0).choice(reps, nrep, replace=False))
                    else: sub = reps
                    cpl = [(CP_x(P, int(x), n, N, c, dense), int(x)) for x in sorted(set(int(v) for v in sub))]
                    cpmax, cparg = max(cpl)
                else: cpmax, cparg = float("nan"), -1
                rec = dict(graph=name, n=n, tanh=u, t=t, q=q, rho8=float(r8max), rho8_argx=r8arg,
                           rho8_plus=float(rho8_x(P, plus, n, c)), CP=float(cpmax), CP_argx=cparg,
                           inv_gap=float(1 / gap), nreps=len(reps), expm_err=err)
                out.append(rec)
                print(json.dumps(rec), flush=True)
            print(f"# {name} tanh={u} done {time.time()-t0:.1f}s", flush=True)
    tag = ("_".join(which) if which else "all") + os.environ.get("TAG","")
    with open(os.path.join(os.path.dirname(__file__), f"results_{tag}.json"), "w") as fh:
        json.dump(out, fh, indent=1)

if __name__ == "__main__":
    main()
