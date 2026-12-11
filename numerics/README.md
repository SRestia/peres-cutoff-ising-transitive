# Numerical checks

These are consistency checks on small graphs, not part of the proof.

- `glauber_sim.py`: continuous-time heat-bath Glauber simulator (independent rate-one Poisson clocks, monotone grand coupling); `glauber_checks.py` contains its positive-control tests; see `README_glauber_sim.md` (Chinese).
- `rho8_CP.py`, `summarize.py`, `results/`: exact computation, on vertex-transitive graphs with n ≤ 12, of the reverse-Poincaré ratio sup_f Γ(P_t f)(x)/Var_x f(X_t) and of the local Poincaré constant sup_f Var_x f(X_t)/P_tΓf(x) (review B).
- `discrete_orth_check.py`: exact check of the orthogonality identity on a discrete record model (review B).
- `lowtemp/`: the same constants across temperatures, as a negative check (Chinese report `report_zh.md`).

Requires Python 3 with numpy, scipy and networkx (numba optional).
