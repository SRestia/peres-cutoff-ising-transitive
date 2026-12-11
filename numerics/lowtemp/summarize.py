import json, glob, os, math
here = os.path.dirname(os.path.abspath(__file__))
rows = {}
for f in sorted(glob.glob(os.path.join(here, "res_*.json"))):
    r = json.load(open(f))
    for row in r["rows"]:
        rows[(r["graph"], row["tanh"])] = (r, row)
order = ["K4", "prism3", "Q3", "Petersen", "TruncTet12"]
print("| 图 | tanhβ | χ | γ | 1/γ | ρ(0.5) | ρ(1) | maxρ(t≥1) 平台 | C_P(1) | C_P(1)·γ | 末端 C_P·γ | 尾部衰减率/2γ | sup ρ(t)e^{2γ(t-1)}/ρ(1) | ρ<ρ(1)/10 时 γt | P 最小元 | RQ 检查 |")
print("|" + "---|" * 16)
for g in order:
    for th in [0.1, 0.3, 0.45, 0.55, 0.7, 0.85, 0.95, 0.99, 0.999]:
        if (g, th) not in rows:
            continue
        r, row = rows[(g, th)]
        ts = row["t"]; gap = row["gap"]
        d = {e["t"]: e for e in ts}
        rho05, rho1 = d[0.5]["rho"], d[1.0]["rho"]
        plateau = max(e["rho"] for e in ts if e["t"] >= 1)
        cp1 = d[1.0].get("CP", float("nan"))
        cps = [e for e in ts if "CP" in e]
        cplast = cps[-1]["CP"] * gap if cps and cps[-1]["t"] * gap > 3 else float("nan")
        # tail decay rate from last pair with rho above floor
        rate = float("nan")
        pairs = [(ts[i], ts[i + 1]) for i in range(len(ts) - 1) if ts[i + 1]["rho"] > 1e-18]
        if pairs:
            a, b = pairs[-1]
            rate = math.log(a["rho"] / b["rho"]) / (b["t"] - a["t"]) / (2 * gap)
        tdrop = next((e["t"] * gap for e in ts if e["t"] >= 1 and e["rho"] < rho1 / 10), float("nan"))
        env = max(e["rho"] * math.exp(2 * gap * (e["t"] - 1)) for e in ts if e["t"] >= 1 and e["rho"] > 1e-10 * rho1) / rho1 if gap > 1e-15 else float("nan")
        pmin = min(e["Pmin"] for e in ts)
        rq = max((e.get("CP_maxrelRQdiff", 0) for e in ts), default=0)
        if gap < 1e-15:
            print(f"| {g} | {th} | {row['chi']:.3g} | <1e-15(机器精度下) | — | {rho05:.3f} | {rho1:.3f} | {plateau:.3f} | {cp1:.3g} | — | — | — | — | — | {min(e['Pmin'] for e in ts):.1e} | {max(e.get('CP_maxrelRQdiff', 0) for e in ts):.0e} |")
            continue
        print(f"| {g} | {th} | {row['chi']:.3g} | {gap:.3g} | {1/gap:.3g} | {rho05:.3f} | {rho1:.3f} | {plateau:.3f} | {cp1:.3g} | {cp1*gap:.3g} | {cplast:.4f} | {rate:.3f} | {env:.3f} | {tdrop:.3g} | {pmin:.1e} | {rq:.0e} |")
