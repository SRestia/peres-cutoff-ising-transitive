"""glauber_sim.py -- 统一的 Ising 热浴 Glauber 模拟器（连续时间，独立泊松钟）。

模型：铁磁 Ising，耦合 J=1，可选均匀外场 h。被选中的点 v 写 + 的概率
    P(+) = e^{β(S_v+h)} / (e^{β(S_v+h)} + e^{-β(S_v+h)}) = 1/(1+e^{-2β(S_v+h)}),
S_v = 邻居自旋和（完全图 = 其余所有点自旋和）。

时钟（clock）：
  "poisson"（默认，正确版本）：每点独立速率 1 的泊松钟。实现：每个记录间隔 Δt 内
      总更新次数 K ~ Poisson(nΔt)，每次均匀选点。由泊松稀疏化，这与 n 个独立速率 1
      泊松钟精确同分布（在记录时刻上）。时间单位 = 每点期望 1 次更新。
  "fixed"（旧脚本的做法，仅供对照）：每个记录间隔固定 round(nΔt) 次随机顺序更新。
      均值层面只差 O(1/n)，但方差类统计量（Var|D_t|、Var S_t 等）有 O(1) 的相对差。

grand coupling：init 给成 (k, n) 数组时，k 个副本共用同一时钟序列（同一点 v）和同一
均匀数 U（写 + 当且仅当 U < P(+|S_v^{(i)})）。热浴阈值耦合是单调的：初态有序则全程有序。

随机数：numba 内部 Mersenne Twister，每次调用用 seed 重新播种，结果可复现
（无 numba 时退回纯 Python 慢速版，随机流不同但分布相同）。
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[_k] = "1"
import math
import numpy as np

try:
    import numba
    njit = numba.njit(cache=True)
    HAVE_NUMBA = True
except ImportError:                                   # pragma: no cover
    def njit(f):
        return f
    HAVE_NUMBA = False


# ----------------------------------------------------------------------------- graphs
class Graph:
    """CSR 邻接表。complete=True 时不存边，S_v 用 M - σ_v 计算。"""

    def __init__(self, offs, nbrs, n, name, complete=False):
        self.offs = np.ascontiguousarray(offs, dtype=np.int64)
        self.nbrs = np.ascontiguousarray(nbrs, dtype=np.int32)
        self.n = int(n)
        self.name = name
        self.complete = bool(complete)
        if complete:
            self.maxdeg = self.n - 1
        else:
            self.maxdeg = int(np.diff(self.offs).max())

    @classmethod
    def from_adjacency(cls, adj, name="custom"):
        offs = np.zeros(len(adj) + 1, np.int64)
        offs[1:] = np.cumsum([len(a) for a in adj])
        nbrs = np.concatenate([np.asarray(a, np.int32) for a in adj]) if len(adj) else np.zeros(0, np.int32)
        return cls(offs, nbrs, len(adj), name)

    def degrees(self):
        if self.complete:
            return np.full(self.n, self.n - 1)
        return np.diff(self.offs)

    def edges(self):
        """每条无向边一次 (u<v)。"""
        assert not self.complete
        src = np.repeat(np.arange(self.n), np.diff(self.offs))
        m = src < self.nbrs
        return np.stack([src[m], self.nbrs[m]], 1)


def ring(n):
    return Graph.from_adjacency([[(v - 1) % n, (v + 1) % n] for v in range(n)], "ring%d" % n)


def complete_graph(n):
    return Graph(np.zeros(n + 1, np.int64), np.zeros(0, np.int32), n, "K%d" % n, complete=True)


def random_regular(n, d, seed=0, max_tries=10000):
    """配对模型 + 拒绝（要求简单图），种子可复现。"""
    assert n * d % 2 == 0
    rng = np.random.default_rng(seed)
    for _ in range(max_tries):
        stubs = np.repeat(np.arange(n), d)
        rng.shuffle(stubs)
        a, b = stubs[0::2], stubs[1::2]
        if np.any(a == b):
            continue
        key = np.minimum(a, b) * n + np.maximum(a, b)
        if len(np.unique(key)) != len(key):
            continue
        adj = [[] for _ in range(n)]
        for x, y in zip(a, b):
            adj[x].append(int(y)); adj[y].append(int(x))
        return Graph.from_adjacency([sorted(r) for r in adj], "rr%d_%d" % (d, n))
    raise RuntimeError("random_regular: no simple graph found")


def psl2_cubic(p):
    """PSL_2(F_p) 的立方 Cayley 图（Z_2*Z_3 的商）：生成元 s=[[0,-1],[1,0]]（2 阶），
    t=[[0,-1],[1,1]]（PSL 中 3 阶）与 t^{-1}=[[1,1],[-1,0]]，右乘。
    与 r14/C10_ws/run.py 的 psl(p,3) 相同（只读复制）。n = p(p^2-1)/2。"""
    gens = [(0, -1, 1, 0), (0, -1, 1, 1), (1, 1, -1, 0)]

    def can(a):
        return min(tuple(x % p for x in a), tuple((-x) % p for x in a))

    names = [can((1, 0, 0, 1))]
    ids = {names[0]: 0}
    nbr = []
    i = 0
    while i < len(names):
        a, b, c, d = names[i]
        row = []
        for e, f, g, h in gens:
            t = can((a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h))
            if t not in ids:
                ids[t] = len(names); names.append(t)
            row.append(ids[t])
        nbr.append(row); i += 1
    n = len(names)
    assert n == p * (p * p - 1) // 2, (p, n)
    for v in range(n):
        assert len(set(nbr[v])) == 3 and v not in nbr[v]
    G = Graph.from_adjacency(nbr, "psl2_%d" % p)
    # 对称性检查（无向图）
    for v in range(0, n, max(1, n // 200)):
        for u in nbr[v]:
            assert v in nbr[u]
    return G


# ----------------------------------------------------------------------------- kernels
def heat_bath_table(beta, maxdeg, h=0.0):
    """ptab[S+maxdeg] = P(+ | S_v = S)。"""
    S = np.arange(-maxdeg, maxdeg + 1, dtype=np.float64)
    return 1.0 / (1.0 + np.exp(-2.0 * beta * (S + h)))


@njit
def _seed(seed):
    np.random.seed(seed)


@njit
def _kernel(offs, nbrs, complete, ptab, maxdeg, S, ngrid, dt, clock, Mrec, Drec, Nrec):
    k, n = S.shape
    M = np.zeros(k, np.int64)
    D = np.zeros(k, np.int64)
    for i in range(k):
        for v in range(n):
            M[i] += S[i, v]
            if S[i, v] != S[0, v]:
                D[i] += 1
    for i in range(k):
        Mrec[0, i] = M[i]; Drec[0, i] = D[i]
    Nrec[0] = 0
    lam = n * dt
    nfix = int(math.floor(lam + 0.5))
    newv = np.zeros(k, np.int8)
    tot = 0
    for g in range(1, ngrid + 1):
        if clock == 0:
            K = np.random.poisson(lam)
        else:
            K = nfix
        for _ in range(K):
            v = np.random.randint(0, n)
            U = np.random.random()
            for i in range(k):
                if complete:
                    s = M[i] - S[i, v]
                else:
                    s = 0
                    for j in range(offs[v], offs[v + 1]):
                        s += S[i, nbrs[j]]
                newv[i] = 1 if U < ptab[s + maxdeg] else -1
            for i in range(1, k):
                D[i] += np.int64(newv[i] != newv[0]) - np.int64(S[i, v] != S[0, v])
            for i in range(k):
                M[i] += newv[i] - S[i, v]
                S[i, v] = newv[i]
        tot += K
        for i in range(k):
            Mrec[g, i] = M[i]; Drec[g, i] = D[i]
        Nrec[g] = tot


@njit
def _sw(offs, nbrs, S, beta, nsweeps):
    """Swendsen–Wang（零场），S 原地更新。"""
    n = S.shape[0]
    pb = 1.0 - math.exp(-2.0 * beta)
    par = np.empty(n, np.int64)
    sign = np.empty(n, np.int8)
    for _ in range(nsweeps):
        for v in range(n):
            par[v] = v
        for v in range(n):
            for j in range(offs[v], offs[v + 1]):
                u = nbrs[j]
                if u > v and S[u] == S[v] and np.random.random() < pb:
                    a = v
                    while par[a] != a:
                        par[a] = par[par[a]]; a = par[a]
                    b = u
                    while par[b] != b:
                        par[b] = par[par[b]]; b = par[b]
                    if a != b:
                        par[b] = a
        for v in range(n):
            sign[v] = 0
        for v in range(n):
            a = v
            while par[a] != a:
                a = par[a]
            if sign[a] == 0:
                sign[a] = 1 if np.random.random() < 0.5 else -1
            S[v] = sign[a]


# ----------------------------------------------------------------------------- API
CLOCKS = {"poisson": 0, "fixed": 1}


def seeds_from(seed, k):
    """从一个主种子派生 k 个 uint32 子种子（SeedSequence）。"""
    return [int(s.generate_state(1)[0]) for s in np.random.SeedSequence(seed).spawn(k)]


def simulate(G, beta, init, T, dt=1.0, h=0.0, clock="poisson", seed=0):
    """运行到时间 T，每 dt 记录一次。
    init: (n,) 单链，或 (k,n) grand coupling（共用 v 与 U）。
    返回 dict: t (ngrid+1,), M (ngrid+1,k) 总磁化 S(t)=Σσ, D (ngrid+1,k) 与副本 0 的不一致点数,
    N (ngrid+1,) 累计更新次数, spins 末态 (k,n)。"""
    S = np.array(init, dtype=np.int8, copy=True)
    if S.ndim == 1:
        S = S[None, :]
    S = np.ascontiguousarray(S)
    assert S.shape[1] == G.n
    ngrid = int(round(T / dt))
    k = S.shape[0]
    Mrec = np.zeros((ngrid + 1, k), np.int64)
    Drec = np.zeros((ngrid + 1, k), np.int64)
    Nrec = np.zeros(ngrid + 1, np.int64)
    ptab = heat_bath_table(beta, G.maxdeg, h)
    _seed(np.uint32(seed % 2**32))
    _kernel(G.offs, G.nbrs, G.complete, ptab, G.maxdeg, S, ngrid, float(dt), CLOCKS[clock], Mrec, Drec, Nrec)
    return {"t": np.arange(ngrid + 1) * dt, "M": Mrec, "D": Drec, "N": Nrec, "spins": S}


def plus(G):
    return np.ones(G.n, np.int8)


def minus(G):
    return -np.ones(G.n, np.int8)


def iid(G, seed=0):
    return np.where(np.random.default_rng(seed).random(G.n) < 0.5, 1, -1).astype(np.int8)


def equilibrium_state(G, beta, h=0.0, method="sw", sweeps=200, T_warm=200.0, seed=0):
    """平衡初态。method="sw"：Swendsen–Wang（仅零场、非完全图）；"glauber"：泊松钟热浴预热 T_warm；
    "sw+glauber"：先 SW 再 Glauber 预热。"""
    x = iid(G, seed)
    if method in ("sw", "sw+glauber"):
        assert h == 0.0 and not G.complete
        _seed(np.uint32((seed * 2654435761 + 1) % 2**32))
        _sw(G.offs, G.nbrs, x, float(beta), int(sweeps))
    if method in ("glauber", "sw+glauber"):
        x = simulate(G, beta, x, T_warm, dt=T_warm, h=h, seed=seed + 7)["spins"][0].copy()
    return x


def replicas_M(G, beta, init, R, T, dt=1.0, h=0.0, clock="poisson", seed=0):
    """R 条独立链（同一初态），返回 (t, M[R, ngrid+1], N[R, ngrid+1])。"""
    ss = seeds_from(seed, R)
    out, Ns = [], []
    for r in range(R):
        res = simulate(G, beta, init, T, dt, h, clock, ss[r])
        out.append(res["M"][:, 0]); Ns.append(res["N"])
    return res["t"], np.array(out), np.array(Ns)


# ----------------------------------------------------------------------------- analysis
def acf(x, maxlag, mean=None):
    """单条序列的归一化自相关（FFT）。mean=None 用样本均值；对称零场可给 mean=0。"""
    x = np.asarray(x, float)
    mu = x.mean() if mean is None else mean
    y = x - mu
    L = len(y)
    f = np.fft.rfft(y, 2 * L)
    c = np.fft.irfft(f * np.conj(f))[:maxlag + 1] / L
    return c / c[0], c[0]


def tau_int(rho, dt, c=6.0):
    """积分自相关时间 τ_int = ∫_0^∞ ρ(t)dt（梯形，Sokal 自动窗：最小 W 使 W·dt ≥ c·τ(W)）。
    注意：另一常见约定 1+2Σρ_k（以样本为单位）= 2τ_int/dt。"""
    cs = dt * (0.5 + np.cumsum(rho[1:]))      # τ(W) for W = 1..
    for W in range(1, len(cs) + 1):
        if W * dt >= c * cs[W - 1]:
            return float(cs[W - 1]), W
    return float(cs[-1]), len(cs)


def local_slope(t, m, w):
    """-d log m/dt 的中心差分，跨度 w（时间单位）。"""
    dt = t[1] - t[0]
    k = max(1, int(round(w / dt / 2)))
    lm = np.log(np.where(m > 0, m, np.nan))
    s = np.full(len(t), np.nan)
    s[k:-k] = -(lm[2 * k:] - lm[:-2 * k]) / (t[2 * k:] - t[:-2 * k])
    return s


def fit_rate(t, m, ta, tb):
    """在 [ta,tb] 上 OLS 拟合 log m = a - γ t，返回 γ。"""
    sel = (t >= ta) & (t <= tb) & (m > 0)
    A = np.polyfit(t[sel], np.log(m[sel]), 1)
    return float(-A[0])


def occupancy_var_over_E(n, N):
    """固定 N 次均匀选点后未被选中点数 X 的 Var/E（精确）。"""
    q1 = (1 - 1 / n) ** N
    q2 = (1 - 2 / n) ** N
    E = n * q1
    V = n * q1 + n * (n - 1) * q2 - (n * q1) ** 2
    return V / E, E


if __name__ == "__main__":
    import time
    G = psl2_cubic(13)
    b = math.atanh(0.55)
    t0 = time.time()
    r = simulate(G, b, plus(G), 2000.0, 1.0, seed=1)
    el = time.time() - t0
    print("numba", HAVE_NUMBA, "n", G.n, "updates", r["N"][-1], "ns/update %.1f" % (1e9 * el / r["N"][-1]))
