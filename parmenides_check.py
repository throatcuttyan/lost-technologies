# First computational check, Frontier 7 target: Antikythera period relations.
# Question: do the two period relations READ FROM THE CT SCANS in the Front Cover
# Inscription (Venus 462, Saturn 442 -- Freeth et al. 2021, Sci Rep 11:5821)
# match modern measured synodic periods, and do their integers factor into
# gear-train-feasible factors (the property Freeth's reconstruction relies on)?
import sympy as sp
YEAR = 365.2422  # tropical year, days
planets = {  # modern synodic period, days (standard reference values)
    "Venus":  (583.92, 289, 462),   # (synodic days, cycles, years) per inscription
    "Saturn": (378.09, 427, 442),
}
for name,(syn,cyc,yrs) in planets.items():
    implied_years = cyc*syn/YEAR
    err_days = abs(cyc*syn - yrs*YEAR)
    print(f"{name}: {cyc} synodic cycles = {implied_years:.3f} yr vs inscription {yrs} yr "
          f"(residual {err_days:.1f} days over {yrs} yr)")
    print(f"   factors: cycles {cyc} = {sp.factorint(cyc)}, years {yrs} = {sp.factorint(yrs)}")
