"""低温常数数值检查：小点传递图上零场 Ising 热浴 Glauber 的
rho(t)=max_x sup_f Gamma(P_t f)(x)/Var_x f(X_t) 与 C_P(t)=max_x sup_f Var_x f(X_t)/(P_t Gamma f)(x)。

数值做法（见 报告.md）：
- P_t：对 K=I+L/q 的 Poisson 级数（非负项）算 P_{t0}, t0=2^-8，再反复平方（非负矩阵乘法，逐元相对精度好）。
  scipy.linalg.expm 只作交叉核对。
- rho_x：分子秩<=n，sup = lambda_max(B diag(1/p) B^T)，n x n（精确等价于在 D 值域上的广义特征值）。
- C_P(x)：= lambda_max(H_r L_r^{-1} H_r^T)，L_r 为以 r=argmax p 接地的加权超立方 Laplacian，
  H=diag(sqrt p)(I-1p^T)；用 Cholesky + Lanczos；用最大化子的稳定 Rayleigh 商作检查。
"""
import os, sys, json, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import networkx as nx
import scipy.linalg as sla
from scipy.sparse.linalg import LinearOperator, eigsh
from networkx.algorithms.isomorphism import GraphMatcher

TANH = [0.1, 0.3, 0.45, 0.55, 0.7, 0.85, 0.95]


def graphs():
    G = {}
    G["K4"] = nx.complete_graph(4)
    G["prism3"] = nx.circular_ladder_graph(3)
    G["Q3"] = nx.convert_node_labels_to_integers(nx.hypercube_graph(3))
    G["Petersen"] = nx.petersen_graph()
    G["TruncTet12"] = nx.convert_node_labels_to_integers(nx.truncated_tetrahedron_graph())
    return G


class Model:
    def __init__(self, G, beta):
        self.n = n = G.number_of_nodes()
        self.N = N = 1 << n
        self.beta = beta
        A = nx.to_numpy_array(G, nodelist=range(n))
        self.edges = [(u, v) for u, v in G.edges()]
        x = np.arange(N)
        bits = (x[:, None] >> np.arange(n)[None, :]) & 1
        s = 1 - 2 * bits  # spin
        self.s = s
        m = s @ A
        a = beta * s * m  # flipping v multiplies pi by exp(-2a)
        self.r = 1.0 / (1.0 + np.exp(2 * a))  # heat-bath flip rate, (N,n)
        self.flip = x[:, None] ^ (1 << np.arange(n))[None, :]  # (N,n)
        H = np.zeros(N)
        for u, v in self.edges:
            H += s[:, u] * s[:, v]
        lp = beta * H
        lp -= lp.max()
        pi = np.exp(lp); pi /= pi.sum()
        self.pi = pi
        S = s.sum(1)
        self.chi = float(np.sum(pi * S ** 2) / n)
        # symmetrised generator: off-diag 1/(2cosh a), bounded -> accurate eigenvalues
        Ssym = np.zeros((N, N))
        Ssym[x, x] = -self.r.sum(1)
        for v in range(n):
            Ssym[x, self.flip[:, v]] = 1.0 / (2 * np.cosh(a[:, v]))
        ev = sla.eigvalsh(Ssym, subset_by_index=[N - 2, N - 1])
        self.gap = float(-ev[0])
        self.top_ev = float(ev[1])

    def L_dense(self):
        N, n = self.N, self.n
        L = np.zeros((N, N)); x = np.arange(N)
        L[x, x] = -self.r.sum(1)
        for v in range(n):
            L[x, self.flip[:, v]] = self.r[:, v]
        return L

    def applyK(self, F, q):
        # (K F) with K = I + L/q, nonnegative
        out = (1.0 - self.r.sum(1) / q)[:, None] * F
        for v in range(self.n):
            out += (self.r[:, v] / q)[:, None] * F[self.flip[:, v]]
        return out

    def P_small(self, t0):
        q = float(self.n)
        lam = q * t0
        K = self.n + 30
        term = np.eye(self.N)
        w = np.exp(-lam)
        P = w * term
        for k in range(1, K + 1):
            term = self.applyK(term, q)
            w *= lam / k
            P += w * term
        return P

    # ---------- rho ----------
    def rho_all(self, P, chunk=256):
        N, n = self.N, self.n
        out = np.empty(N)
        for i0 in range(0, N, chunk):
            X = np.arange(i0, min(N, i0 + chunk))
            Pc = P[X]
            sq = np.sqrt(Pc)
            Z = np.empty((len(X), n, N))
            for v in range(n):
                Z[:, v, :] = (P[self.flip[X, v]] - Pc) / sq * np.sqrt(self.r[X, v] / 2)[:, None]
            M = Z @ Z.transpose(0, 2, 1)
            out[X] = np.linalg.eigvalsh(M)[:, -1]
        return out

    def rho_generalized_direct(self, P, x):
        """用户指定做法：f^T A_x f / f^T D f, 先投影到 D 的正特征子空间（交叉核对用）"""
        N = self.N
        p = P[x]
        D = np.diag(p) - np.outer(p, p)
        Q = np.zeros((N, N))
        for v in range(self.n):
            y = self.flip[x, v]
            e = np.zeros(N); e[y] = 1; e[x] -= 1
            Q += 0.5 * self.r[x, v] * np.outer(e, e)
        A = P.T @ Q @ P
        w, U = np.linalg.eigh(D)
        keep = w > w.max() * 1e-14
        U = U[:, keep]
        A2 = U.T @ A @ U; D2 = np.diag(w[keep])
        return float(sla.eigh(A2, D2, eigvals_only=True)[-1]), int(keep.sum())

    # ---------- C_P ----------
    def lap(self, p):
        N, n = self.N, self.n
        x = np.arange(N)
        Lw = np.zeros((N, N))
        for v in range(n):
            y = self.flip[:, v]
            mask = y > x
            xs, ys = x[mask], y[mask]
            w = 0.5 * (p[xs] * self.r[xs, v] + p[ys] * self.r[ys, v])
            Lw[xs, ys] -= w; Lw[ys, xs] -= w
            Lw[xs, xs] += w; Lw[ys, ys] += w
        return Lw

    def edge_energy(self, p, f):
        N = self.N; x = np.arange(N); tot = 0.0
        for v in range(self.n):
            y = self.flip[:, v]; mask = y > x
            xs, ys = x[mask], y[mask]
            w = 0.5 * (p[xs] * self.r[xs, v] + p[ys] * self.r[ys, v])
            tot += np.sum(w * (f[xs] - f[ys]) ** 2)
        return tot

    def CP_x(self, p, dense=False):
        N = self.N
        r0 = int(np.argmax(p))
        keep = np.delete(np.arange(N), r0)
        Lw = self.lap(p)
        Lr = Lw[np.ix_(keep, keep)]
        C = sla.cho_factor(Lr, lower=True)
        sp = np.sqrt(p)

        def HT(u):  # H^T u = (I - p 1^T) diag(sqrt p) u, restricted to keep
            g = sp * u
            return (g - p * g.sum())[keep]

        def Hmul(fk):  # H f, f with f_r0 = 0
            f = np.zeros(N); f[keep] = fk
            return sp * (f - p @ f)

        op = LinearOperator((N, N), matvec=lambda u: Hmul(sla.cho_solve(C, HT(np.ravel(u)))), dtype=float)
        if dense or N <= 64:
            Kd = np.column_stack([op.matvec(e) for e in np.eye(N)])
            Kd = 0.5 * (Kd + Kd.T)
            w, U = np.linalg.eigh(Kd); lam = w[-1]; u = U[:, -1]
        else:
            w, U = eigsh(op, k=1, which="LA", tol=1e-12, maxiter=5000)
            lam = w[0]; u = U[:, 0]
        fk = sla.cho_solve(C, HT(u))
        f = np.zeros(N); f[keep] = fk
        var = np.sum(p * (f - p @ f) ** 2)
        en = self.edge_energy(p, f)
        rq = var / en
        return float(lam), float(rq)


def orbit_reps(G, n):
    N = 1 << n
    x = np.arange(N)
    auts = list(GraphMatcher(G, G).isomorphisms_iter())
    canon = x.copy()
    for a in auts:
        img = np.zeros(N, dtype=np.int64)
        for u in range(n):
            img |= ((x >> u) & 1) << a[u]
        canon = np.minimum(canon, img)
        canon = np.minimum(canon, img ^ (N - 1))
    reps, inv = np.unique(canon, return_inverse=True)
    return reps, inv, len(auts)


def run_graph(name, G, CP_times="all", out=None, tanhs=TANH):
    n = G.number_of_nodes()
    reps, inv, naut = orbit_reps(G, n)
    res = {"graph": name, "n": n, "aut": naut, "norbits": int(len(reps)), "rows": []}
    for th in tanhs:
        beta = float(np.arctanh(th))
        T0 = time.time()
        M = Model(G, beta)
        P = M.P_small(2.0 ** -8)
        t = 2.0 ** -8
        row = {"tanh": th, "beta": beta, "chi": M.chi, "gap": M.gap, "topev": M.top_ev, "t": []}
        rho1 = None
        while True:
            P = P @ P; t *= 2
            P /= P.sum(1, keepdims=True)  # 去掉平方累积的行和漂移
            if t < 0.5:
                continue
            rs = np.abs(P.sum(1) - 1).max()
            rho = M.rho_all(P)
            rmax = float(rho.max()); xr = int(np.argmax(rho))
            if t == 1.0:
                rho1 = rmax
            ent = {"t": t, "rho": rmax, "rho_argmax": xr, "rowsum_err": float(rs),
                   "Pmin": float(P.min()), "Pmax": float(P.max())}
            stop = (t >= 64 and M.gap * t >= 4 and rmax < 1e-2 * rho1) or t >= 2 ** 26
            doCP = (CP_times == "all") or (t in CP_times)
            if doCP:
                best = (-1, None, None)
                worst_rq = 0.0
                for xrep in reps:
                    lam, rq = M.CP_x(P[xrep])
                    worst_rq = max(worst_rq, abs(rq - lam) / lam)
                    if lam > best[0]:
                        best = (lam, int(xrep), rq)
                ent.update({"CP": best[0], "CP_argmax": best[1], "CP_rq": best[2], "CP_maxrelRQdiff": worst_rq,
                            "p_range_at_CPargmax": float(P[best[1]].max() / P[best[1]].min())})
            row["t"].append(ent)
            print(name, th, t, ent, flush=True)
            if stop:
                break
        row["sec"] = time.time() - T0
        res["rows"].append(row)
        if out:
            json.dump(res, open(out, "w"), indent=1)
    return res


if __name__ == "__main__":
    name = sys.argv[1]
    G = graphs()[name]
    cpt = "all"
    if len(sys.argv) > 2 and sys.argv[2] != "all":
        cpt = [float(z) for z in sys.argv[2].split(",")]
    tanhs = TANH
    tag = ""
    if len(sys.argv) > 3:
        tanhs = [float(z) for z in sys.argv[3].split(",")]
        tag = "_" + sys.argv[3].replace(",", "_")
    here = os.path.dirname(os.path.abspath(__file__))
    run_graph(name, G, cpt, out=os.path.join(here, f"res_{name}{tag}.json"), tanhs=tanhs)
