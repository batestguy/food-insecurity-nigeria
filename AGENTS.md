# Food insecurity in Nigeria: small-area estimation for 774 LGAs

**State file: `PLAN.md`.** Read it first: phases, status and the defect register live there. This file holds the rules,
verified facts and traps. `CLAUDE.md` only points here; do not add rules to it.

## Where things stand (2026-12-26)

- The paper is **with *Food Security* (Springer) as FOSE-D-26-01822**. Title: *Severe food insecurity in Nigeria's 774 local
  government areas: what state averages hide*. It replaces FOSE-D-26-01711, which is closed.
- **It must not be sent to any other journal while it is there.**
- The Journal of Mathematical Sciences (NMC Abuja) call was cancelled. That route is closed.
- Author: **Jerry Zachary Bannister** (family name *Bannister*), ORCID 0009-0002-3302-9558, sole author. Files from before
  2026-12-26 may carry the wrong order "Jerry Bannister Zachary".

## Which files are live

| Path | Status |
|---|---|
| `docs/resubmission-food-security/` | **live paper**, flat folder, own README |
| `docs/submission-food-security/` | first version, frozen as sent |
| `docs/manuscript/`, `paper.pdf`, `submission-email.txt`, `send_*.py` | NMC version, frozen as sent on 2026-11-24 |
| `docs/theory.tex` | frozen; holds two errors, corrected in the live folder's `theory.tex` |
| `data/derived/` | the artefacts behind every number |
| `.scratch/` | git-ignored: build helpers, portal evidence, private notes |

## Rules for this paper

1. **No number without the script that produced it.** After any edit to the text or tables run
   `python scripts/check_resubmission_numbers.py`; it must report 0 missing.
2. **Write for non-specialists.** Lead with who is food insecure and where. Proofs and technical detail go in the supplement.
3. **Say "we found no ...", never "first", "novel" or "no one has".**
4. **Every citation opened to at least its abstract**, metadata resolved through an API and never from memory; the citing
   sentence asserts no more than the abstract states. Anything unopened stays out. A citation rule protects nothing if the
   search is never run: a false claim about the Nigerian literature once passed because nobody searched.
5. **"High-burden" (more than half of households) is our line, not an official threshold.** Say so wherever it is used.
6. **The model does not extrapolate to a region with no data.** It understated the North East and North West by about half
   when they were hidden. Never present estimates for the 120 unsurveyed LGAs as observations.
7. **The pass marks were fixed before the tests; two of the four tests were not.** Never write that all four were.
8. **No disability variable enters this paper**, in any role.
9. **Editorial letters are confidential.** Keep decision letters, responses and cover letters out of tracked files.
10. The journal's system needs every source file at one level. Details are in `PLAN.md`.

## Build and check

    Rscript scripts/food_security_profile.R        # household and zone results (needs the licensed microdata)
    Rscript scripts/household_coefficients.R       # odds ratios; refit, asserts it matches the published model
    Rscript scripts/food_security_targeting.R      # state-rule results and Figures 1-3
    python  scripts/check_resubmission_numbers.py  # typed numbers against data/derived/
    cd docs/resubmission-food-security && pdflatex main && pdflatex main   # and the same for supplementary

`pdflatex` is TinyTeX, under `%APPDATA%\TinyTeX\bin\windows`. Never redirect its output to `main.out`; hyperref owns that name.

## CPI panel (kept, not used in this paper)

The next section documents the NBS price panel the project started from. It is built and verified, but no number in the paper
depends on it.

## Data source — settled, do not re-search

The only national state-level series is **Table 5, "Combined Urban And Rural State Consumer Price
Index"**, in NBS's monthly CPI workbook. It carries all 36 states plus Abuja, Food and All-Items
indices at t−12, t−1 and t, with month-on-month and year-on-year change — ten numbers per row.

- **Nov 2024 → Oct 2026**: Excel, one workbook per month, in the NBS microdata catalog (study
  `NGA-NBS-CPI`). Monthly ZIPs each contain both the xlsx and the PDF.
- **Before Nov 2024**: PDF only, but the text layer is clean and the state table is fully
  extractable. Verified on January 2024.
- **Rebasing break**: base changed from November 2009 to 2024 = 100 in January 2025. Pre-2025
  indices sit around 600–1100, post-2025 around 100–130. Levels never cross the break; growth
  rates only.

Four defects that will silently corrupt any panel built from this, all confirmed by reading the
files:

1. **NBS's own warning, printed under the table**: "Indices may not be used for inter-state price
   comparison because market baskets differ state to state." A cross-state model of index *levels*
   contradicts the source. Model growth rates and say why.
2. **Bauchi's Food at t−12 is Anambra's All-Items at t−12**, identical to every decimal, in the
   November 2024, June 2025 and October 2025 workbooks and in the January 2024 PDF. The error
   predates the rebasing and survives it. One of those two cells is wrong; do not use either
   without checking against the published report text.
3. **State spellings drift between months**: `Nassarawa` (June 2025) versus `Nasarawa` (October
   2025); the FCT is `Abuja`, never `FCT`. Eleven of the 37 rows are multi-word names.
4. **Workbooks carry leftover old-base tables** alongside the new ones, so the base year has to be
   read from the table heading, not assumed from the file date.

Five more, learned the hard way while building the panel (`data/panel/qc_flags.csv` carries these as
data):

5. **April 2025's workbook is corrupt at row level.** The chain test — file(t)'s previous-month column
   against file(t−1)'s current-month column — agrees 72–74 of 74 for every consecutive pair except
   2025-04→2025-05, which scores 13 of 72. The Benue and Borno rows carry each other's numbers. Trust
   the May file's lookback, not the April file.
6. **December 2024 gets duplicated** if you parse both the PDF and the xlsx, which is tempting because
   both exist. Key duplicates on (jurisdiction, month, series) only — a key that includes the source
   file passes while the table is double-weighted.
7. **PDFs print month-on-month before year-on-year; the workbooks print annual first.** A parser that
   assumes one order silently swaps the two change columns.
8. **The PDF parser is calibrated**: on December 2024 the PDF and xlsx agree to within 0.05, which is
   the PDF's one-decimal rounding. Use that as the standard when extending backwards.
9. **Pre-Nov-2024 months are one request each**, not a crawl: the e-library exposes
   `nigerianstat.gov.ng/download/<id>` for every report, and the saved listing
   (`data/raw/nbs/_elibrary_search_cpi.html`) already holds 1,695 ids including 152 CPI reports back
   past 2020. One month is legacy `.xls` — do not assume an `.xlsx` extension.

Rejected alternatives, so nobody spends a day on them again: the WFP food-price dataset on HDX has
91,216 rows but only Borno, Yobe and Adamawa since 2024 — 3 of 37 states; Kaggle copies are
national aggregates. Neither supports a spatial model.

**Panel status, 2026-11-22 — built, do not rebuild.** 5,992 rows, 81 of 82 months (2020-01 to
2026-10), 37 jurisdictions, no duplicate keys. Verified by the annual-change identity (index against
the same month a year earlier) on 3,918 cells: the only 72 failures are all in 2026-02, whose published
year-ago column is lagged. January 2025 was recovered from a lookback column. April 2025 is
quarantined in `data/panel/quarantined.csv`. 2022-08 is missing Cross River because the PDF breaks the
name across lines. `qa_panel.py` is still the old version — it does not apply the quarantine or print
the annual test.

## Outcome and state-level facts (decided 2026-11-22)

The paper is a small-area estimation of **severe household food insecurity** from the NDHS 2024,
not the CPI panel. The CPI panel is retained only as a possible area-level covariate. Measured on
the microdata:

| | |
|---|---|
| national severe food insecurity | 31.3% (Rasch probability, the survey office's construct) |
| national, raw score 4 or more of 8 | 68.9% |
| national, raw score 6 or more of 8 | 56.5% |
| national, all 8 items affirmed | 29.0% |
| across the 37 states, all 8 affirmed | 4.6% (Niger) to 85.0% (Yobe), median 23.5% |
| across the 37 states, Rasch severe | 7.7% (Niger) to 65.6% (Yobe) |
| Moran's I, Rasch severe | 0.204, permutation p = 0.018 (9,999 draws, seed 20261028) |
| Moran's I, moderate-or-severe | −0.012, p = 0.427 |

**Two different constructs, and the difference matters.** `hfs_sev` is a Rasch probability that takes only
six distinct values, one per raw score; its mean (31.3%) is the survey office's severe prevalence, while
thresholding it at 0.5 selects only households affirming all eight items (29.0%). The FAO raw-score
cut-off of six or more gives 56.5%, which is not the same quantity. Item coding is verified correct: the
affirmation rate falls monotonically from 71% (worried about food) to 33.5% (did not eat for a whole day),
with no inversions.

The spatial structure sits in the severe tail, not in the broad measure, which is near its ceiling.
That is the empirical case for a heavy-tailed spatial model, and it is the paper's opening. The
Fay–Herriot attempt in the Curb Cut project failed all 26 candidate models on a pre-declared
normality diagnostic at 37 areas — do not repeat it at state level.

## Environment (pinned)

- R 4.5.2 at `C:\Program Files\R\R-4.5.2\bin\Rscript.exe`
- INLA 25.10.19, installed as a Windows binary (the source build is 26.08.07 and compiles for an hour)
- available: fmesher, inlabru, INLAspacetime, spdep, sf, igraph, renv
- packages warn they were built under R 4.5.3 — benign, they load and fit
- verified by fitting BYM2 on the real 37-state graph: 86 adjacencies, one component, 20 seconds

## Two traps in the DHS files

1. **`hfs_sev` and `hfs_mod` are probabilities scaled by 1e8.** Raw values reach 73,982,261. Divide by
   1e8. Read naively the national mean is 31 million percent.
2. **State codes are geopolitical-zone ordered, not alphabetical.** Read the labels from the file
   (`meta.variable_value_labels["shstate1"]`) rather than asserting a map: an alphabetical guess
   correlates −0.11 with the true estimates, while the resolved map reproduces the project's own
   disability aggregates at 0.9996.

## Novelty — settled by the literature, do not overclaim

Verified by DOI (OpenAlex, 2026-11-22). The method is **not** novel and the paper must not say it is:

- *Mapping food insecurity in the Brazilian Amazon using a spatial item factor analysis model*,
  Annals of Applied Statistics 2025, `10.1214/25-aoas2072` — already models food insecurity from
  household experience items spatially, and predicts where nobody was surveyed.
- *A Bayesian hierarchical model for disease mapping that accounts for scaling and heavy-tailed latent
  effects*, Statistical Methods in Medical Research 2024, `10.1177/09622802241293776` — already the
  heavy-tailed scale-mixture spatial model with outlier detection.
- *A Beta–Beta Prime Model for Rates and their Precision for Small Area Estimation: An Application to
  Brazilian Food Insecurity Index*, JSSAM 2025, `10.1093/jssam/smaf002` — food-insecurity small-area
  estimation is an active niche, and Brazil has two papers in it.
- *A spatial autoregressive random forest algorithm for small-area spatial prediction*, Annals of
  Applied Statistics 2025, `10.1214/24-aoas1969` — spatial ML for small-area prediction already exists,
  so it is the natural anchor for any ML comparison.

**The defensible claim is narrow, and narrower than it was this morning (corrected 2026-11-23 after
reading the closest paper in full).** Chacón-Montalván et al. (2025, *Annals of Applied Statistics*,
`10.1214/25-aoas2072`) **does** report threshold-exceedance probabilities: it maps `Pr(θ_k(s) > 0)`,
applies a 0.7 rule, labels hotspots, and counts them (4 in the full data, 1 dry season, 4 rainy). So "none
of the closest published models report exceedance probabilities" is **false** and must not appear.

What is still not published, each checkable against that paper's text:
- estimates at **administrative-area** level at all — its output is a continuous point-referenced surface
  inside one municipality, with the finest administrative unit being 8 census sectors;
- an exceedance probability for a **prevalence** threshold — its threshold is `θ > 0` on a latent factor
  scale, i.e. "above the mean", not "more than half of households";
- **any uncertainty statement about the count** of areas above a line — the hotspot count is reported
  descriptively, with no interval;
- **any out-of-sample validation** — only DIC and MCMC diagnostics; `not found in text`.

So the claim is: *we found no published estimates of household food insecurity at local-government level
for Nigeria, and in the closest paper we were able to read in full, no administrative-area estimates and no
out-of-sample validation.* Novelty by absence, worded as "we found none", never as "no one has". The paper's
methodological weight therefore sits on the sharp bounds and the calibration protocol, not on the exceedance
idea — which is where our evidence actually is.

**The second closest paper could not be read at all (2026-11-23).** *Moura, Pereira and Silva, "A Beta–Beta
Prime Model for Rates and their Precision for Small Area Estimation", JSSAM 14(2): 430–451,
`10.1093/jssam/smaf002`* is closed access: Unpaywall, OpenAlex and Semantic Scholar all report
`is_oa: false`, the publisher returns 403 to automated requests, and twenty-nine routes found no copy. Its
abstract describes a food-insecurity index estimated at small-area level in one Brazilian state, which is
close enough to our contribution that it **must be acknowledged in the Introduction**, and far enough from
verified that **nothing may be asserted about what it contains**. Absence from an abstract is not evidence of
absence from the paper. Full analysis in `.agent/T23-paper2.md`. To close it: an interlibrary loan or a
three-line request to the authors.

The Moran's I of 0.011 in `MathematicsApplied Paper.txt` traces by content to a 2026 policy-journal
paper whose abstract does not contain the number. It is unverified and irrelevant now: we computed our
own from the microdata.

**Outcome definition resolved by evidence.** The "six or more of eight items means severe" rule has no
citable source. The Rasch/probability route is the sourced one. So severe food insecurity is
`hfs_sev >= 0.5`, which in this file is exactly the households affirming all eight items (29.0%). Both
descriptions are true; use whichever reads more clearly, and cite the survey office's construct.

## Theory annex — verified, and it constrains the paper

`.agent/T5-theory.md` holds four propositions with proofs and numeric checks. All four are **classical**,
correctly attributed (Manski–Lerman; Prentice–Pyke; Kish; Fay–Herriot; Rao–Molina; Prasad–Rao; Manski;
Manski–Pepper; Berger). Our contribution is the application, never the estimator.

Two results change how the paper must be framed:

1. **At state level, small-area estimation is very nearly a no-op.** Fay–Herriot on the 37 states gives
   σ̂²_u = 0.0313 and a shrinkage weight γ with median **0.9866**: the model moves the direct estimate by
   0.0026 on average, maximum 0.020. With ~1,000 households per state the direct estimates are already
   more precise than the between-state spread. **The value is at LGA level, where ψ is large.** A
   state-level-only paper invites exactly this objection, so do not write one.
2. **What is identified at LGA level is now measured, and it is 89% of people.** The person file has no
   LGA, ward or enumeration-area variable — geography stops at state, with `hv001` the cluster and `hv023`
   the 74 design strata. Clusters were mapped to the 774 LGAs from the geocoded coordinates
   (`scripts/lga_assign.R`, with the survey's state authoritative over the polygon's). Result: **120 LGAs
   (15.5%) hold no cluster, but only 11.04% of the population lives in them**, so the identified-set width
   is about a ninth of people, not a sixth of places — *unclustered LGAs are systematically smaller*. Quote
   the population version; the width is a statement about people. `p_count = 0.8450`, `p_population = 0.8896`.
   DHS's own readme settles the wording: displacement is *"restricted so that the points stay within …
   the admin2 area"*, so a cluster is guaranteed inside its own LGA and the residual error is that our
   geoBoundaries polygons are not DHS's. Never write "displaced coordinates may cross LGA borders".

Also: the earlier `MSE = γψ + (1−γ)²σ²_u` was wrong — it equals `γψ(2−γ)` and overstates by up to 2×.
The correct result is `γψ` (plus `g₂` when `β` is estimated). And the Kish design-effect formula brackets
the truth here rather than matching it (6.63 unstratified, 2.73 within stratum, 4.935 actual): report it
as a benchmark, not an identity.

## Open

- ~~Needs the user: `NGGE8AFL.ZIP`~~ **Done 2026-11-22.** Both geographic files were downloaded and
  verified: `NGGE8AFL.ZIP` (137,509 bytes, `b02e1923…6741`) and `NGGC8AFL.ZIP` (1,337,762 bytes,
  `f813b71b…7713`), unpacked to `data/restricted/dhs-2024/ge/`. Join verified: **1,380 geocoded clusters
  against 1,380 microdata clusters, zero either side**, all 176,045 person records mapped.
  The mechanism, which cost an hour to learn: sign in, then **select a project** (`proj_id`; Curb Cut is
  246118) — until a project is selected the dataset page serves plain text with **no links at all**, which
  reads exactly like a permission refusal and is not. Then open the dataset page **with `?flag=1`** or the
  file-list module throws "Error in custom script module". Anchors are
  `/customcf/legacy/data/download_dataset.cfm?Filename=…&surv_id=609`. Driver: `scripts/dhs_final.py`.
  Delete `%LOCALAPPDATA%\Temp\opencode\dhs_cookies.json` and the `brave-dhs-profile` folder — both hold the
  session.
- **Data-use scope, decided 2026-11-22: the outcome is food insecurity.** The DHS registration is
  titled "Curb Cut: disability prevalence and poverty in Nigeria", so the project description must be
  amended on the DHS site (an edit to the existing project, not a new registration), and a PDF of the paper
  sent to references@dhsprogram.com on publication. **Amendment still outstanding on 2026-12-26.** Text
  ready in `.scratch/dhs-amendment.txt`; the author logs in himself. **No disability variable enters this paper
  at all** - not as outcome, not as covariate, not in the discussion. Do not re-litigate this framing.
- **Repository.** Public at https://github.com/batestguy/food-insecurity-nigeria (`main`). **Code is MIT,
  results and documentation are CC BY 4.0** (`DATA_LICENSE.md`). Licensed microdata, household-level
  tables, raw downloads, the journal's poster image and the AI critique are all excluded by `.gitignore`
  and were audited against the pushed ref. The DHS account email survives in commit `9dce997` — redacted
  from the tree in `103dd3a`, but removing it from history needs an authorised force-push.
