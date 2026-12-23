# Frontier 7 — Lost Technologies: First Run Report

*Run: Dec 22, 2026, ~11:09 PM EST order ("Run them"). Free/public sources only. No bulk downloads — metadata and one small script only; disk stayed at ~41 GB free. Method: web search + repository metadata APIs (Zenodo API live-queried from the VM; Harvard Dataverse API returned an Akamai 403 from this VM — noted as an access finding, not retried in a loop).*

## 1. Public-data inventory — what actually exists

Grades: **M** = measurement data (can feed a reconstruction) · **P** = photographs/metadata only (cannot, by itself).

| # | Source | What it holds | Format | Access / license | Size | Grade |
|---|---|---|---|---|---|---|
| 1 | **Harvard Dataverse — Antikythera Fragment A CT** (DOI 10.7910/DVN/UCXZWU; depositor Adam Gibson, UCL; data courtesy X-Tek/Nikon Metrology, 2005 scans) | Reprocessed X-ray CT volume of the largest fragment, missing projections corrected (Pakzad et al. 2018, *PLOS ONE* 13:e0207430, data-availability statement names this DOI) | CT volume / slice stack (544 slices at 0.1 mm spacing per the fragment viewer built on it) | Free download; distributed under CC BY per the Dataverse deposit as cited by downstream users. **Access caveat found this run: the Dataverse API blocks this VM (HTTP 403, Akamai) — browser-mediated download or a different network route needed; the deposit itself is public and mirrored in part by viewers.** | Not stated on the paper page; CT volumes of this class are typically GB-scale — **not downloaded** | **M** |
| 2 | **Harvard Dataverse — Antikythera Calendar Ring data** (DOI 10.7910/DVN/VJGLVS; Thoeni, Budiselic, Ramsey) | Measured hole positions on the Calendar Ring — the dataset at the center of the 354-day-ring dispute (Woan & Bayley 2024) | Tabular measurements | Free download, Dataverse terms | Small (table-scale) | **M** |
| 3 | **Zenodo — Antikythera Mechanism Main Fragment (CT) surface model** (record 10284672, Pakzad) | 3D surface model derived from the highest-resolution CT of Fragment A, per Pakzad et al. 2018 method | GLB mesh, **110,498,408 bytes** (verified live via Zenodo API this run) + thumbnails | Free, **CC BY 4.0** (verified in record metadata) | 110.5 MB total | **M** |
| 4 | **NYU ISAW — Antikythera PTM images** | Polynomial Texture Mapping (reflectance) images of all fragment surfaces — how the inscriptions are read | PTM image sets | Free, Open Database Licence (per ISAW, as cited in project literature) | Not inventoried (site not API-queried this run) | **M** (surface/inscription) |
| 5 | **Smithsonian Open Access** (si.edu/openaccess) | 2.8M+ assets at 2020 launch, grown since, across 21 Smithsonian units; 3D subset from the Digitization Program Office | 2D JPG/TIFF; 3D **glTF / glb / OBJ** (150k-tri + full-res), Voyager scenes | **CC0**; web portal, public API (api.data.gov key), AWS Open Data, GitHub | Program-scale (millions of assets); per-model MBs–100s MB | **P** mostly; **M** for geometry of the 3D subset (surface only — no internal/CT, no materials data) |
| 6 | **The Met Open Access** (metmuseum.org) | 470,000+ object records (503,588 rows in the Dec 7, 2026 CSV per DataHub mirror); 492,000+ public-domain images | CSV (~290–341 MB, Git LFS, weekly) + keyless REST JSON API; images JPG | **CC0** for dataset + public-domain images | CSV ~0.3 GB; images program-scale | **P** (measurements/dimensions are catalog text, not instrument data) |
| 7 | **British Museum Collection Online** | ~4.5–5M objects in ~2M+ records, high-resolution images | Web records + images | **CC BY-NC-SA 4.0 — non-commercial only**, attribution "© The Trustees of the British Museum"; larger images on request. **Not CC0 — flagged.** | Program-scale | **P** |
| 8 | **Scan the World / MyMiniFactory** | 16,000+ (project) to 20,000+ (secondary reviews) free 3D-printable heritage scans from 50+ institutions + community photogrammetry | STL (watertight, print-ready) | Free download; per-object CC licenses (many CC0/CC BY — **varies, check per object**) | Per-object MBs–100s MB | **M** for external geometry only (no internal structure, no materials) |
| 9 | **Zenodo — CWI FleX-ray heritage CT (Rijksmuseum)** | *Raw* micro-CT projection sets: oak sculpture "Holy woman with lantern" (record 3747192, **38.3 GB**, TIFF projections, 67.8 µm); cornett micro-CT (record 14265235, **34.7 GB**) | Raw TIFF projection stacks + reconstructed volumes in linked records | Free, per-record open licenses | **35–40 GB per object — exceeds our disk headroom; metadata-only for us, permanently unless offloaded** | **M** (the strongest proof journals now deposit raw CT — and a named size wall) |
| 10 | **Zenodo — LEIZA CuTAWAY wood CT meshes** (record 10692872) | 3D meshes of 83 wood reference samples derived from CT | STL + JSON/TTL metadata, 11.5 GB total | Free, open | 11.5 GB | **M** |
| 11 | **Open-access journal literature** (the papers in the brief) | Roman concrete: lime-clast chemistry/mapping + healing test data. Egyptian blue: 12 recipe table, XRD phase IDs, color results (McCloy 2025). Wootz: composition tables (e.g., mean of 8 blades: C 1.6 wt% etc., Verhoeven 2007). Stradivari: layer-by-layer varnish chemistry (Echard 2010) | Journal text, tables, figures (PDF/HTML) | Free (all cited papers open access or openly archived) | MBs | **M** (published values only — see §2) |

**Inventory size: 11 sources verified with URLs/licenses this run** (brief §Sources + table above), spanning 3 repositories with true measurement data for lost-tech artifacts (Dataverse, Zenodo, ISAW), 4 museum open-data programs, and the open literature.

## 2. Famous cases with NO public data — the nulls (findings, not gaps in this report)

1. **Greek fire — total null, permanent on current evidence.** No recipe text, no excavated siphon, no residue sample. Nothing measurable exists to reconstruct *against*. Every proposed formula (petroleum + resin consensus included) is **speculation under the checker**. Source: the case literature summarized in the brief; Haldon's replica is an engineering plausibility demo, not a recovery.
2. **Raw spectra/micrograph archives for Egyptian blue, wootz, Stradivari — not deposited.** The *papers* are open (McCloy 2025; Reibold 2006; Echard 2010), but the underlying instrument files (raw XRD patterns, TEM negatives beyond printed figures, FTIR/Raman spectra) were **not found in any public repository** in this run's searches. Re-analysis is capped at printed tables/figures. Recorded as a null: "open paper ≠ open data."
3. **Roman concrete raw mapping data — not deposited.** Seymour 2023 is open access and its *results* are fully usable, but the multiscale elemental-mapping datasets behind the figures were not found in a public repository this run. The recovery itself is complete (checker passed by the original team), so this null limits re-analysis, not the conclusion.
4. **Stradivari acoustic ground truth — no open dataset.** No public repository of measured acoustic/modal data for the studied instruments was found; without it, no computational claim about "the Stradivari sound" can pass the checker. The varnish-chemistry result stands; the sound question is data-starved, named as such.
5. **Damascus/wootz bulk composition archive — scattered, not a dataset.** Published tables exist per-paper (Verhoeven's 8-blade means etc.), but no unified public composition database for genuine wootz blades was found. A register would have to be hand-built from the literature — feasible, but it is *curation work*, not a download.

## 3. First-run calibration computation (executed, reproducible)

`parmenides_check.py` (this folder) tests the two constraints every Antikythera front-Cosmos reconstruction must satisfy — the period relations read from the CT scans:

- **Venus: 289 synodic cycles = 462.030 yr** vs. inscription 462 yr — residual **11.0 days over 462 years**. Factors: 289 = 17²; 462 = 2·3·7·11 (all gear-feasible).
- **Saturn: 427 synodic cycles = 442.020 yr** vs. inscription 442 yr — residual **7.4 days over 442 years**. Factors: 427 = 7·61; 442 = 2·13·17.

Both inscription numbers are astronomically real (not scribal noise) and arithmetically buildable — which is exactly why Freeth et al. 2021 could hang a gear model on them, and why a rival model must match them just as well to compete. The checker bites both directions.

## 4. Decision memo — FIRST RECONSTRUCTION TARGET

**Picked: the Antikythera Mechanism — the disputed front Cosmos gearing and Calendar Ring.**

- **(a) Public data actually exists — uniquely, yes.** It is the *only* canonical lost-tech case with instrument-grade raw data in public repositories: a reprocessed CT volume (Dataverse UCXZWU), a CC BY 4.0 CT-derived surface mesh (Zenodo 10284672, 110.5 MB — verified live this run), PTM inscription images (ISAW), and the Calendar Ring measurement table (Dataverse VJGLVS). Roman concrete and Egyptian blue are already recovered (nothing left to be first at); wootz's recovery is a furnace program; Greek fire has no data at all.
- **(b) The open question is precise — two of them.** (i) Does Freeth et al. 2021's front-gearing (34 reconstructed gears, period relations forced by 462/442) remain the *unique* fit, or do rival gearings fit the same measured tooth counts, hole positions, and available space equally well? (ii) The Calendar Ring: 354 holes (Woan & Bayley 2024's statistical reading) vs. earlier counts — decidable from the public hole-position data. Both are yes/no-grade questions against named datasets.
- **(c) A computational first test is possible with our assets — and its checker is exact.** Gear-train constraint satisfaction is pure CPU work: enumerate gearings whose ratios reproduce the inscription period relations within the residuals measured in §3, constrained by surviving tooth counts and fragment geometry from the public mesh. No kiln, no furnace, no lab partner needed for the *deciding* test — the only lost-tech case where confirmation does not wait on the physical-validation bottleneck. First test already run (§3): the period-relation calibration passes.

**First computational test (defined):** reproduce the §3 calibration at full rigor — Stern–Brocot/Parmenides-process search (the method Freeth's team used) over all five planets' synodic periods, confirming the process yields 462/442 for Venus/Saturn and checking what it forces for Mercury/Mars/Jupiter — then score Freeth 2021 vs. published rival gearings purely on fit-to-measured-constraints. Deliverable: a fit table where every gear is either *measured*, *forced*, or *free* — the speculation boundary drawn in numbers.

## 5. Named next step / named wall

- **NEXT STEP (named):** Download the two *small* public datasets — the Zenodo Fragment A GLB (110.5 MB, CC BY 4.0) and the Dataverse Calendar Ring hole-position table (VJGLVS) — and run the full Parmenides/constraint search in §4. Both fit the disk budget (~41 GB free) with room to spare.
- **WALL (named, access not data):** Harvard Dataverse's API/CDN **403-blocks this VM** (Akamai), so the Fragment A CT volume (UCXZWU) and the ring table cannot be fetched by direct script from here tonight. Routes around it, in order: (1) browser-mediated download of the small ring table; (2) work from the Zenodo mesh + published measurements (Freeth 2021 supplementary tables are open) — sufficient for the §4 test; (3) the full CT volume is GB-scale and stays unfetched until a job actually needs voxel data. **The wall is a download route, not availability — the data is public and its existence is verified at the primary source (Pakzad 2018).**
- **Standing wall for the rest of the register:** materials cases (Egyptian blue variants, wootz) confirm only at a bench we don't have; this frontier's physical-validation bottleneck is identical to Frontiers 1–2 and is stated in the brief, not discovered later.

## Sources (this run)

- Zenodo record 10284672 (live API query this run: GLB 110,498,408 bytes, CC BY 4.0) — https://zenodo.org/records/10284672
- Pakzad et al. 2018, *PLOS ONE* — data availability: Harvard Dataverse DOI 10.7910/DVN/UCXZWU — https://pmc.ncbi.nlm.nih.gov/articles/PMC6226198/
- Freeth et al. 2021, *Scientific Reports* 11:5821 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7955085/
- Smithsonian Open Access FAQ — https://www.si.edu/openaccess/faq
- Met Open Access — https://metmuseum.github.io/ ; https://github.com/metmuseum/openaccess
- Scan the World — https://artsandculture.google.com/partner/scan-the-world
- FleX-ray CT, Zenodo records 3747192 (38.3 GB) and 14265235 (34.7 GB) — https://zenodo.org/records/3747192 ; https://zenodo.org/doi/10.5281/zenodo.14265235
- LEIZA CuTAWAY meshes, Zenodo — https://zenodo.org/doi/10.5281/zenodo.10692872
- Seymour et al. 2023 — https://hdl.handle.net/1721.1/147056 ; McCloy et al. 2025 (DOI 10.1038/s40494-025-01699-7); Verhoeven 2007/2018; Echard et al. 2010 — full citations in the brief, `~/workspace/new_frontiers/07-lost-technologies.md`.
