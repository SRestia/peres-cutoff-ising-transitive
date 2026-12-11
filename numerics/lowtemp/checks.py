"""合理性核对：(1) K4 上 mpmath 60 位精确值 vs 双精度管线；(2) scipy.linalg.expm vs 非负平方法；
(3) 用户指定的"投影到 D 正特征子空间的广义 eigh"直接算 rho_x vs 低秩公式。"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, mpmath as mp, scipy.linalg as sla
from lowtemp import Model, graphs

mp.mp.dps = 60
G = graphs()


def P_at(M, t):
    P = M.P_small(2.0 ** -8); s = 2.0 ** -8
    while s < t:
        P = P @ P; s *= 2; P /= P.sum(1, keepdims=True)
    return P


def mp_check(name, th, t):
    M = Model(G[name], float(np.arctanh(th)))
    N, n = M.N, M.n
    beta = mp.atanh(mp.mpf(th))
    # exact rates in mp
    L = mp.zeros(N, N); R = {}
    for x in range(N):
        for v in range(n):
            y = x ^ (1 << v)
            a = beta * int(M.s[x, v]) * sum(int(M.s[x, u]) for u in G[name].neighbors(v))
            rv = 1 / (1 + mp.e ** (2 * a)); R[(x, v)] = rv
            L[x, y] = rv; L[x, x] -= rv
    P = mp.expm(L * t)
    rho = mp.mpf(0); cp = mp.mpf(0)
    for x in range(N):
        p = [P[x, y] for y in range(N)]
        B = mp.matrix(n, N)
        for v in range(n):
            xv = x ^ (1 << v)
            for y in range(N):
                B[v, y] = mp.sqrt(R[(x, v)] / 2) * (P[xv, y] - P[x, y]) / mp.sqrt(p[y])
        Mx = B * B.T
        rho = max(rho, max(mp.eigsy(Mx, eigvals_only=True)))
        # C_P
        Lw = mp.zeros(N, N)
        for y in range(N):
            for v in range(n):
                z = y ^ (1 << v)
                if z > y:
                    w = (p[y] * R[(y, v)] + p[z] * R[(z, v)]) / 2
                    Lw[y, z] -= w; Lw[z, y] -= w; Lw[y, y] += w; Lw[z, z] += w
        r0 = max(range(N), key=lambda y: p[y]); keep = [y for y in range(N) if y != r0]
        Lr = mp.matrix([[Lw[i, j] for j in keep] for i in keep])
        Gr = Lr ** -1
        Hr = mp.matrix(N, N - 1)  # H[:, keep], H = diag(sqrt p)(I - 1 p^T)
        for i in range(N):
            for jj, j in enumerate(keep):
                Hr[i, jj] = mp.sqrt(p[i]) * ((1 if i == j else 0) - p[j])
        K = Hr * Gr * Hr.T
        cp = max(cp, max(mp.eigsy(K, eigvals_only=True)))
    Pd = P_at(M, t)
    rho_d = M.rho_all(Pd).max()
    cp_d = max(M.CP_x(Pd[x])[0] for x in range(N))
    print(f"[mp] {name} tanh={th} t={t}: rho mp={mp.nstr(rho,15)} dbl={rho_d:.15g} rel={abs(rho_d-float(rho))/float(rho):.2e} | "
          f"CP mp={mp.nstr(cp,15)} dbl={cp_d:.15g} rel={abs(cp_d-float(cp))/float(cp):.2e} | Pmin={float(min(min(P[i,j] for j in range(N)) for i in range(N))):.3e}", flush=True)


def expm_check(name, th, t):
    M = Model(G[name], float(np.arctanh(th)))
    Pe = sla.expm(t * M.L_dense())
    Ps = P_at(M, t)
    rel = np.max(np.abs(Pe - Ps) / Ps)
    re, rs = M.rho_all(Pe).max(), M.rho_all(Ps).max()
    neg = int((Pe <= 0).sum())
    print(f"[expm] {name} tanh={th} t={t}: max entrywise rel diff={rel:.2e}, Pmin={Ps.min():.3e}, expm nonpositive entries={neg}, "
          f"rho expm={re:.12g} squaring={rs:.12g}", flush=True)


def direct_check(name, th, t, xs):
    M = Model(G[name], float(np.arctanh(th)))
    P = P_at(M, t)
    rho = M.rho_all(P)
    for x in xs:
        d, k = M.rho_generalized_direct(P, x)
        print(f"[direct] {name} tanh={th} t={t} x={x}: generalized(proj, dim {k}/{M.N})={d:.12g} lowrank={rho[x]:.12g} "
              f"rel={abs(d-rho[x])/rho[x]:.2e}  p-range={P[x].max()/P[x].min():.2e}", flush=True)


if __name__ == "__main__":
    for th, t in [(0.55, 1), (0.95, 1), (0.95, 8), (0.95, 64)]:
        mp_check("K4", th, t)
    for name, th, t in [("prism3", 0.45, 1), ("prism3", 0.95, 1), ("prism3", 0.95, 64), ("Petersen", 0.55, 1), ("Petersen", 0.95, 1), ("Petersen", 0.95, 32)]:
        expm_check(name, th, t)
    for name, th, t in [("prism3", 0.45, 1), ("prism3", 0.95, 1), ("prism3", 0.95, 64), ("Q3", 0.95, 1)]:
        direct_check(name, th, t, [0, 5, 21])
