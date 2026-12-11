"""阳性检验 (a)–(e)，判据见 tools/recalc/prereg.md。结果写 tools/recalc/checks.json。
用法：python glauber_checks.py"""
import os, sys, json, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import glauber_sim as g

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "recalc", "checks.json")
res = {}


def se(x, axis=0):
    return x.std(axis, ddof=1) / math.sqrt(x.shape[axis])


def boot_var_over_E(x, B=2000, seed=0):
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(x), (B, len(x)))
    xs = x[idx]
    return float((xs.var(1, ddof=1) / xs.mean(1)).std())


def gc_D(clock, n=500, R=4000, seed=11):
    G = g.random_regular(n, 3, seed=1)
    init = np.stack([g.plus(G), g.minus(G)])
    Ds, Ns = [], []
    for s in g.seeds_from(seed, R):
        r = g.simulate(G, 0.0, init, 1.0, 1.0, clock=clock, seed=s)
        Ds.append(r["D"][-1, 1]); Ns.append(r["N"][-1])
    return np.array(Ds, float), np.array(Ns, float)


t0 = time.time()
# (a1)
G = g.random_regular(500, 3, seed=1)
t, M, _ = g.replicas_M(G, 0.0, g.plus(G), 4000, 3.0, 0.5, seed=21)
m = M / G.n
rows = []
for tt in (0.5, 1, 2, 3):
    i = int(round(tt / 0.5))
    rows.append({"t": tt, "mbar": float(m[:, i].mean()), "exact": math.exp(-tt), "se": float(se(m[:, i])),
                 "z": float((m[:, i].mean() - math.exp(-tt)) / se(m[:, i]))})
res["a1"] = {"rows": rows, "pass": all(abs(r["z"]) <= 3 for r in rows)}

# (a2) & (d)
for key, clock in (("a2", "poisson"), ("d", "fixed")):
    D, N = gc_D(clock)
    VE = float(D.var(ddof=1) / D.mean()); VE_se = boot_var_over_E(D)
    occ, occE = g.occupancy_var_over_E(500, 500)
    ent = {"clock": clock, "E_D": float(D.mean()), "E_D_se": float(se(D)), "VarE_D": VE, "VarE_se": VE_se,
           "poisson_exact": 1 - math.exp(-1), "fixed_exact": occ, "n_over_e": 500 / math.e,
           "N_mean": float(N.mean()), "N_VarE": float(N.var(ddof=1) / N.mean()) if N.var() > 0 else 0.0}
    if clock == "poisson":
        ent["N_VarE_se"] = boot_var_over_E(N, seed=1)
        ent["pass"] = (abs(VE - (1 - math.exp(-1))) <= 3 * VE_se and abs(D.mean() - 500 / math.e) <= 3 * se(D)
                       and abs(ent["N_VarE"] - 1) <= 3 * ent["N_VarE_se"])
    else:
        ent["pass"] = abs(VE - occ) <= 3 * VE_se and abs(VE - (1 - math.exp(-1))) >= 10 * VE_se
    res[key] = ent

# (b) Curie–Weiss
b0 = 0.5


def ode(T, dt):
    ts = np.arange(0, T + 1e-12, dt); ms = [1.0]; mm = 1.0; hs = dt / 100
    f = lambda x: -x + math.tanh(b0 * x)
    for _ in range(len(ts) - 1):
        for _ in range(100):
            k1 = f(mm); k2 = f(mm + hs / 2 * k1); k3 = f(mm + hs / 2 * k2); k4 = f(mm + hs * k3)
            mm += hs / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        ms.append(mm)
    return ts, np.array(ms)


ts, mo = ode(5.0, 0.25)
errs = {}
for n in (100, 1000, 10000):
    G = g.complete_graph(n)
    t, M, _ = g.replicas_M(G, b0 / n, g.plus(G), int(2e6 // n), 5.0, 0.25, seed=31 + n)
    mb = (M / n).mean(0)
    errs[n] = {"err": float(np.abs(mb - mo).max()), "max_se": float(se(M / n)[1:].max())}
E = [errs[n]["err"] for n in (100, 1000, 10000)]
res["b"] = {"beta0": b0, "errs": errs, "pass": E[0] > E[1] > E[2] and E[2] < 0.005}

# (c) ring
rows = []
for lam in (0.6, 0.9):
    beta = math.atanh(lam) / 2
    G = g.ring(1000)
    t, M, _ = g.replicas_M(G, beta, g.plus(G), 2000, 5.0, 1.0, seed=41 + int(lam * 10))
    m = M / G.n
    for i in range(1, 6):
        ex = math.exp(-(1 - lam) * i)
        rows.append({"lam": lam, "t": i, "mbar": float(m[:, i].mean()), "exact": ex, "se": float(se(m[:, i])),
                     "z": float((m[:, i].mean() - ex) / se(m[:, i]))})
res["c"] = {"rows": rows, "pass": all(abs(r["z"]) <= 3 for r in rows)}

# (e) monotone grand coupling
G = g.psl2_cubic(13); beta = math.atanh(0.55)
xe = g.equilibrium_state(G, beta, method="sw", sweeps=200, seed=5)
r = g.simulate(G, beta, np.stack([g.plus(G), xe, g.minus(G)]), 50.0, 0.5, seed=51)
Mr = r["M"]; sp = r["spins"]
res["e"] = {"pass": bool(np.all(Mr[:, 0] >= Mr[:, 1]) and np.all(Mr[:, 1] >= Mr[:, 2])
                         and np.all(sp[0] >= sp[1]) and np.all(sp[1] >= sp[2])),
            "final_M": Mr[-1].tolist(), "final_D_plus_eq_minus": r["D"][-1].tolist()}

res["all_pass"] = all(res[k]["pass"] for k in ("a1", "a2", "b", "c", "d", "e"))
res["secs"] = time.time() - t0
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(res, open(OUT, "w"), indent=1)
for k in ("a1", "a2", "b", "c", "d", "e"):
    print(k, "PASS" if res[k]["pass"] else "FAIL")
print(json.dumps({k: res[k] for k in ("a2", "d", "b")}, indent=1))
print("max|z| a1 %.2f c %.2f" % (max(abs(r["z"]) for r in res["a1"]["rows"]), max(abs(r["z"]) for r in res["c"]["rows"])))
print("ALL", res["all_pass"], "%.0fs" % res["secs"])
