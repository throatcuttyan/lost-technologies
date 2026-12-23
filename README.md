# Lost Technologies — Frontier 7, First Run

**Which lost technologies can be recovered from publicly published measurement data — where "recovered" means a reconstruction that reproduces the artifact's measured properties under test, not a plausible story about ingredients?**

This repository is the first run of that program (December 22, 2026): a verified inventory of the public measurement data that actually exists for lost technologies, the famous cases graded honestly against the checker — including the nulls — and a first reconstruction target picked by test, with its calibration computation included and reproducible.

## The checker

A claim counts as a **recovery** only if it passes ALL of:

1. It starts from measured artifact data (published CT / spectra / composition with a citable source), not from texts, tradition, or vibes alone.
2. It makes a quantitative prediction stated *before* the test.
3. A reconstruction reproduces that measured property under test — physical test (the Roman concrete standard: Seymour et al. 2023, *Science Advances* 9:eadd1602 — hot-mixed lime-clast concrete, fractured at 0.5 mm, healed until water flow ceased within 30 days) or, for mechanisms, exact fit to all surviving measured constraints.
4. Anything failing a test is labeled **speculation** — including our own intermediate hypotheses.

## What the first run found

- **Inventory: 11 public data sources verified** with formats, licenses, and sizes — spanning repositories with true measurement data (Harvard Dataverse, Zenodo, NYU ISAW), museum open-data programs (Smithsonian, Met, British Museum, Scan the World), and the open-access literature. Most museum "open data" is photographs, not measurements; the inventory grades the two separately.
- **Five named nulls** — famous cases with no usable public data, reported as findings: Greek fire is the total null (no recipe text, no excavated siphon, no residue sample — every proposed formula is speculation under the checker); raw spectra/micrograph archives for Egyptian blue, wootz, and Stradivari were not deposited; Roman concrete's raw mapping data was not deposited; no open Stradivari acoustic dataset exists.
- **First target picked: the Antikythera mechanism's disputed front Cosmos gearing and Calendar Ring** — the only canonical case with instrument-grade raw data in public repositories, two precise yes/no-grade open questions, and a checker that is mathematical fit to public measurements.
- **Calibration check run and included** (`parmenides_check.py`): the inscription period relations are astronomically real — Venus 289 synodic cycles = 462 yr (residual 11.0 days over 462 years), Saturn 427 cycles = 442 yr (residual 7.4 days over 442 years) — and both factor into gear-feasible integers.
- **No recovery is claimed by this run.** A target was picked and the data verified to exist. The named next step and the named access wall (Harvard Dataverse's API blocks some networks with HTTP 403) are both in the report.

## Contents

- `REPORT.md` — the full first-run report: inventory table with grades, the five nulls, the calibration computation, the decision memo, the named next step and wall, and sources.
- `BRIEF.md` — the scoping brief for the frontier, including the verified precedent family (Roman concrete, Antikythera, wootz, Egyptian blue, Stradivari varnish, Greek fire).
- `parmenides_check.py` — the calibration script (Python + sympy); run it and compare with §3 of the report.
- `LICENSE` — MIT. `SHA256SUMS.txt` — checksums of the release files.

## License

MIT — © Shane Jay. Research published openly so anyone can check it, use it, and build on it.
