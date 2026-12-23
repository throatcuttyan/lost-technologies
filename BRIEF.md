# Frontier 7 — Lost Technologies

*Scoping brief — set up Dec 22, 2026. First run executed the same night (see `runs/lost-technologies/REPORT.md`).*
*Scope rule (Shane, Dec 22): start at the top — the whole public scan/analysis record for lost technologies, not a single famous artifact. Where full scale hits a real wall, the wall is named, not the scope shrunk.*

## The precise question

Which technologies whose making was **lost** — the artifact survives, the recipe, method, or design does not — can now be **recovered from publicly published measurement data** (CT volumes, 3D surface scans, spectra, composition tables), where "recovered" means a reconstruction that **reproduces the artifact's measured properties under test**, not a plausible story about ingredients?

The ancients' workshops are gone. But museums and journals now publish the measurements of what the workshops left behind — micro-CT of the Antikythera fragments, X-ray diffraction of Egyptian blue, electron microscopy of Damascus blades. **The scan data is the dataset.** Almost nobody has inventoried it as a whole, case by case, asking one question of each: *is there enough public data here for a reconstruction that could actually be tested?*

## Proven precedent — VERIFIED (the anchor, and the family around it)

- **ANCHOR — Roman self-healing concrete, recovered 2023.** **Seymour, Maragh, Sabatini, Di Tommaso, Weaver & Masic, "Hot mixing: Mechanistic insights into the durability of ancient Roman concrete," *Science Advances* 9(1): eadd1602, Jan 6, 2023.** DOI 10.1126/sciadv.add1602 (open access, CC BY-NC-ND via MIT DSpace).
  - Multiscale elemental/chemical mapping of relict **lime clasts** in ~2,000-year-old mortar from Privernum, Italy showed the Romans used **hot mixing** — quicklime in place of / alongside slaked lime — leaving brittle, high-surface-area lime clasts as a reactive calcium reservoir.
  - **The checker moment:** the team then *made* modern lime-clast concrete, fractured it (0.5 mm gap), and measured it heal — water flow through the crack **ceased within 30 days**, the crack filled with newly precipitated calcite (Raman-confirmed). The recipe predicted a property; the test confirmed it. That is the standard this frontier adopts.
- **Antikythera mechanism — CT-driven reconstruction, substantially recovered, front still disputed.** **Freeth et al., "A Model of the Cosmos in the ancient Greek Antikythera Mechanism," *Scientific Reports* 11:5821, 2021.** DOI 10.1038/s41598-021-84310-w (CC BY 4.0). Microfocus X-ray CT (2005) of the 82 fragments decoded the rear (calendars, eclipse prediction); the 2021 model of the lost front Cosmos display was forced by two numbers read from the scans — **462** (Venus) and **442** (Saturn) in the Front Cover Inscription. Rival models (Voulgaris et al.; Woan & Bayley 2024 on the Calendar Ring) still dispute parts — i.e., the question is *live and precise*, and the underlying CT data is public (below).
- **Wootz / Damascus steel — pattern recovered, mechanism explained.** **Verhoeven & Pendray, JOM 50(9), 1998; review "Damascus Steel Revisited," JOM 2018** (DOI 10.1007/s11837-018-2915-z). A ~10-year experiment program reproduced museum-quality wootz blades matching **both surface pattern and internal carbide-banded microstructure**; the key was trace carbide-forming elements — vanadium effective at as low as **~0.004 wt% (40 ppm)** — which the original ore sources supplied unknowingly. Companion microscopy: **Reibold et al., *Nature* 444:286, 2006** (DOI 10.1038/444286a) found carbon nanotubes and cementite nanowires in a 17th-century Damascus sabre — real, but a *description* of the artifact, not by itself a recipe.
- **Egyptian blue — first synthetic pigment, lost after antiquity, re-synthesized and re-measured 2025.** **McCloy et al., "Assessment of process variability and color in synthesized and ancient Egyptian blue pigments," *npj Heritage Science* 13:202, 2025.** DOI 10.1038/s40494-025-01699-7 (open access). Washington State / Carnegie Museum / Smithsonian team made **12 recipes** (silica + copper source + calcium + sodium carbonate, ~1,000 °C, 1–11 h), matched against ancient samples by XRD/microscopy/colorimetry: the colorant is cuprorivaite (CaCuSi₄O₁₀); ~50% cuprorivaite content already yields the bluest color; slow cooling raised cuprorivaite content up to ~70%. Its near-infrared luminescence (~910–920 nm emission; Accorsi et al. 2009) is now a detection tool for finding the pigment invisibly on artifacts.
- **Stradivari varnish — the "secret ingredient" hypothesis was tested and *failed*, which is also a result.** **Echard et al., *Angewandte Chemie Int. Ed.* 49(1), 2010.** DOI 10.1002/anie.200905131. Spectroscopy of five Stradivari instruments (1692–1724, Musée de la musique, Paris): a plain drying-oil seal layer + an oil / pine-resin / common-pigment upper layer — **ordinary period materials, masterfully applied**. The varnish alone does not explain the sound; any "recovery" claim here must reproduce *measured acoustic properties*, not just chemistry.
- **Greek fire — UNRECOVERED, the control case.** Byzantine incendiary (in use c. 672–12th c.+), composition a compartmentalized state secret; **no recipe, no surviving siphon hardware, no artifact sample exists**. Modern consensus is a petroleum/naphtha base thickened with resins (Partington; Haldon — whose 2002/2006 replica siphon projected flame 10–15 m), but with no measured artifact properties to reproduce, **every Greek-fire "recipe" is speculation by this frontier's checker** — permanently, unless residue evidence is ever found. It stays in the inventory as the named null.

**Verdict: precedent verified.** One full recovery by the predict-then-test standard (Roman concrete), two substantial recoveries (Antikythera rear + wootz pattern), one fresh re-synthesis with quantitative matching (Egyptian blue), one famous hypothesis honestly killed (Stradivari varnish), one permanent null (Greek fire). The family is real, graded, and — crucially — its primary data is increasingly *public*.

## Data sources — all public/free (verified access routes; full inventory in the first-run report)

| Source | What it holds | Access |
|---|---|---|
| **Harvard Dataverse — Antikythera CT** | Reprocessed X-ray CT volume of Fragment A (Pakzad et al. 2018, *PLOS ONE*), DOI 10.7910/DVN/UCXZWU; calendar-ring hole-position dataset, DOI 10.7910/DVN/VJGLVS | Free download, CC BY (per depositors) |
| **Zenodo — Antikythera surface model** | 3D surface model (GLB, 110.5 MB) from the highest-resolution CT of Fragment A, record 10284672 | Free, CC BY 4.0 |
| **NYU ISAW — Antikythera PTM** | Polynomial Texture Mapping surface images of all fragments | Free, Open Database Licence (per ISAW) |
| **Smithsonian Open Access** | Millions of 2D assets + 3D models (glTF/glb/OBJ, incl. 150k-tri versions) across 21 units | CC0, API + AWS Open Data + GitHub |
| **The Met Open Access** | 470,000+ object records; 492,000+ public-domain images; CSV (~290–341 MB) + keyless REST API | CC0 |
| **British Museum Collection Online** | ~4.5–5M objects / ~2M records, images | CC BY-NC-SA 4.0 (non-commercial only — flagged, not CC0) |
| **Scan the World (MyMiniFactory)** | 16,000–20,000+ free 3D-printable heritage scans (STL), 50+ institution partners | Free download, per-object CC licenses |
| **Zenodo / CWI FleX-ray heritage CT** | Raw micro-CT projection sets for Rijksmuseum objects (e.g., oak sculpture tiles, 38.3 GB; cornett, 34.7 GB) — proof journals now deposit *raw* CT | Free, per-record licenses; **huge — stream/metadata only for us** |
| **Journal open-access literature** | Composition tables, spectra figures, XRD phase fractions for Roman concrete, Egyptian blue, wootz, Stradivari varnish | Free (papers above); underlying raw spectra usually **not** deposited — see bottleneck |

## Full-scale scope (the top, not a pilot)

- **Every canonical lost-tech case** graded against the checker: recovered / partially recovered / speculation / null — Roman concrete, Antikythera, wootz, Egyptian blue, Stradivari varnish & wood treatment, Greek fire, plus the long tail the inventory surfaces (e.g., Roman marine concrete/seawater structures, Maya blue, Tyrian purple, flexible glass and other literary-only claims — literary-only = null until a sample exists).
- **Every major open heritage-data program** inventoried for what it actually holds in *measurement* data (CT volumes, meshes, spectra, composition tables) vs. mere photographs — photos alone cannot feed a reconstruction.
- Output: a living case register where each case carries its best public dataset, its precise open question, and its grade under the checker.

## First concrete executable step (with assets we already have) — EXECUTED as the first run

1. Inventory the public data (done — `runs/lost-technologies/REPORT.md`): sources, formats, licenses, sizes; famous cases with **no** public data named as findings.
2. Pick the first reconstruction target by three tests: (a) public data actually exists, (b) the open question is precise, (c) a computational first test is possible with our assets. **Picked: the Antikythera Mechanism's front Cosmos gearing** (decision memo in the report).
3. Calibration computation (done in the first run): verify that the two period relations read from the CT scans (Venus 289 cycles / 462 yr; Saturn 427 / 442) match modern measured synodic periods and factor into gear-feasible integers — the same two constraints any proposed reconstruction must satisfy. Result: both hold (residuals 11.0 and 7.4 days over 462/442 years); script saved in the run folder.
4. Next: full constraint search over the disputed front-gearing and Calendar Ring questions against the public CT-derived measurements (tooth counts, hole positions), scoring Freeth 2021 vs. rival models by *fit to measured data only*.

## The checker — real recovery vs noise

A claim counts as a **recovery** only if it passes ALL of:
1. **It starts from measured artifact data** (published CT/spectra/composition with a citable source), not from texts, tradition, or vibes alone.
2. **It makes a quantitative prediction** — a property value or range (strength, healing time, color coordinates, phase fractions, gear periods, acoustic response) stated *before* the test.
3. **A reconstruction reproduces that measured property under test** — physical test (Roman concrete standard) or, for mechanisms, exact fit to all surviving measured constraints (tooth counts, inscription numbers, available space) with no free parameters left unexplained.
4. Anything failing a test is **labeled speculation** in the register — including our own intermediate hypotheses. Greek fire is the standing example: interesting, unrecoverable, labeled.

## Honest risks & the real bottleneck

- **Most museum "open data" is photographs, not measurements.** The Met's 492k CC0 images and the British Museum's millions of records are invaluable culturally and nearly useless for reconstruction: no CT, no spectra, no composition. The measurement-grade subset (Antikythera deposits, FleX-ray CT, paper supplementary tables) is *tiny* by comparison. The inventory must not inflate photo counts into dataset claims.
- **Raw data often isn't deposited.** For Egyptian blue, wootz, and Stradivari, the papers are open but the underlying spectra/micrographs largely are not in repositories — the published tables and figures are the dataset. That caps computational re-analysis at what authors chose to print.
- **THE BOTTLENECK IS PHYSICAL VALIDATION — same shape as Frontiers 1–2.** Computation can rank reconstructions and kill bad ones (Stradivari-varnish style), but a materials recovery is only *confirmed* at a bench: a kiln, a furnace, a press. We have none in-house. Our deliverable is the graded register + the best-ranked, fully-specified reconstruction candidates, strong enough that a materials lab or a maker with a furnace can run the confirming test. The Antikythera target is the exception that makes it the right first pick: its checker is *mathematical fit to public measurements* — fully decidable with our compute.
- **Survivorship and fame bias.** The canonical cases are canonical because they were studied; the register grades what exists, and a famous case with no data (Greek fire) is recorded as a null, not quietly dropped.
- **License traps:** British Museum material is CC BY-NC-SA (no commercial use); Scan the World licenses vary per object; the Antikythera X-ray data carries Nikon Metrology courtesy terms alongside the CC BY deposits. Every inventory entry carries its license; nothing is bulk-downloaded (disk ~41 GB free; single heritage CT sets run 35–40 GB alone).

## Sources

- Seymour et al. 2023, *Science Advances* 9:eadd1602 — https://hdl.handle.net/1721.1/147056 ; MIT News summary: https://news.mit.edu/2023/roman-concrete-durability-lime-casts-0106
- Freeth et al. 2021, *Scientific Reports* 11:5821 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7955085/
- Pakzad et al. 2018, *PLOS ONE* (CT data availability, DOI 10.7910/DVN/UCXZWU) — https://pmc.ncbi.nlm.nih.gov/articles/PMC6226198/
- Antikythera Fragment A 3D model, Zenodo record 10284672 — https://zenodo.org/records/10284672
- Reibold et al. 2006, *Nature* 444:286 — https://pubmed.ncbi.nlm.nih.gov/17108950/
- Verhoeven 2007, "Pattern Formation in Wootz Damascus Steel" — http://web.tf.uni-kiel.de/matwis/amat/iss/kap_a/articles/verhoeven_2007.pdf ; Verhoeven 2018 review: https://link.springer.com/article/10.1007/s11837-018-2915-z
- McCloy et al. 2025, *npj Heritage Science* 13:202, DOI 10.1038/s40494-025-01699-7 — summary: https://research.wsu.edu/news/researchers-recreate-ancient-egyptian-blues
- Echard et al. 2010, *Angew. Chem. Int. Ed.* 49(1), DOI 10.1002/anie.200905131 — https://cordis.europa.eu/article/id/31556-study-reveals-secret-of-stradivaris-varnishes
- Smithsonian Open Access FAQ (CC0, formats incl. glTF/glb/OBJ) — https://www.si.edu/openaccess/faq
- Met Open Access API/dataset (CC0) — https://metmuseum.github.io/ ; https://github.com/metmuseum/openaccess
- Scan the World (16,000+ free objects) — https://artsandculture.google.com/partner/scan-the-world
