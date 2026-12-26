# Severe food insecurity in Nigeria's 774 local government areas: what state averages hide

The paper, code and area-level results: how common severe food insecurity is in each local government area (LGA), estimated
from 39,877 households in the 2024 Nigeria Demographic and Health Survey with a Bayesian spatial model in R-INLA.

**The short version.** Nearly three in ten Nigerian households were severely food insecure in 2023–24. In about 115 of the
774 LGAs it was more than half of households, and close to half of those LGAs sit in states whose average looks better. Choosing
states by their average would miss them. The repository also shows how sure we can be of that count, and where we cannot be.

📄 **Current manuscript (December 2026):** [`docs/resubmission-food-security/main.pdf`](docs/resubmission-food-security/main.pdf) · **Earlier version:** [`paper.pdf`](paper.pdf) · 🎬 **Two-minute video summary:**
[`walkthrough-2026-12.mp4`](https://cdn.jsdelivr.net/gh/batestguy/food-insecurity-nigeria@main/walkthrough-2026-12.mp4) ([transcript](CREDITS-walkthrough.md#transcript))

<p align="center">
  <a href="docs/resubmission-food-security/main.pdf"><img src="docs/figures/paper_page1.png" width="460" alt="First page of the current manuscript, Severe food insecurity in Nigeria's 774 local government areas: what state averages hide, by Jerry Zachary Bannister, with its abstract and keywords"></a>
</p>

---

## Main findings

| Question | Answer | Artefact in `data/derived/` |
|---|---|---|
| How many households are severely food insecure? | 29.1% (28.1–30.1) | `fs_profile_households.csv` |
| Does it follow poverty? | 46.4% of the poorest fifth, 10.5% of the richest | `fs_profile_households.csv` |
| Where is it worst? | North East 52.0%, North West 41.7%; North Central lowest at 16.0% | `fs_profile_households.csv` |
| In how many LGAs are more than half of households affected? | **115 (101–130)**, home to about 28 million people | `fs_targeting.json` |
| Where are those LGAs? | 93% in the North East and North West | `fs_profile.json` |
| How many would a state-average rule miss? | **52 (40–64)**, or 45%, home to about 12 million people | `fs_targeting.json` |
| What if nothing is assumed about the 120 unsurveyed LGAs? | anywhere from **87 to 231** | `identif_bounds.json` |
| Can the model fill in a region with no data? | **No.** With the North East hidden it predicted 24.7%; households had reported 54.8% | `fs_targeting.json` |

We call an LGA **high-burden** when more than half of its households are severely food insecure. That is this project's line, not
an official threshold. The state-average rule is an illustration
(support every LGA in the five states where at least half of households are affected), not the practice of any agency. Population
figures are 2020 projections.

## Who is severely food insecure

| Household group | Severely food insecure (95% CI) | Share of all severely food insecure |
|---|---|---|
| **All households** | **29.1%** (28.1–30.1) | 100% |
| North East | 52.0% (48.8–55.2) | 26.6% |
| North West | 41.7% (39.6–43.9) | 36.7% |
| South East | 19.8% (18.1–21.6) | 5.9% |
| South West | 19.4% (17.8–21.2) | 13.3% |
| South South | 17.1% (15.4–19.0) | 7.6% |
| North Central | 16.0% (14.6–17.5) | 9.9% |
| Poorest fifth | 46.4% (44.0–48.7) | 31.9% |
| Second fifth | 38.0% (35.7–40.3) | 26.1% |
| Middle fifth | 30.4% (28.6–32.2) | 20.9% |
| Fourth fifth | 20.3% (19.0–21.8) | 14.0% |
| Richest fifth | 10.5% (9.4–11.6) | 7.2% |

Survey-weighted; `fs_profile_households.csv` has the remaining groups. The two northern zones at the top hold 40% of households
but 63% of those severely food insecure. *Severely food insecure* means the household said yes to all eight food-insecurity
questions, from worrying about food to going a whole day without eating.

## Where the high-burden areas are

![Two maps of Nigeria's 774 local government areas. Left: estimated share of households severely food insecure, highest in the North East and North West. Right: probability that more than half of households are affected, highest in Yobe and Taraba. White dots mark the 120 areas where no household was surveyed.](docs/figures/severe_food_insecurity_map.png)

| Zone | LGAs | Unsurveyed | High-burden LGAs, expected (95% interval) |
|---|---|---|---|
| North East | 112 | 14 | 56 (49–64) |
| North West | 186 | 32 | 51 (40–62) |
| South East | 95 | 12 | 3 (0–6) |
| South South | 123 | 24 | 2 (0–5) |
| South West | 137 | 25 | 2 (0–4) |
| North Central | 121 | 13 | 1 (0–4) |
| **Nigeria** | **774** | **120** | **115 (101–130)** |

It is easier to say how many than to name them. Only 32 LGAs have a probability above 95% of being high-burden, 509 are below 5%,
and the other 233 are not settled by the survey. The total also depends on the line: 196 (180–213) at 40% of households, 61 (51–73)
at 60%.

## What state averages hide

![One row per state, from Yobe at the top to Niger at the bottom. A black diamond marks the state average and small dots mark its local government areas. Orange dots, areas where more than half of households are affected, appear in several states whose average is below half, including Bauchi, Borno, Sokoto and Adamawa.](docs/figures/state_averages_and_lgas.png)

In five states at least half of households were severely food insecure: Yobe, Taraba, Zamfara, Kano and Gombe. Supporting all 102
LGAs in those states, and none elsewhere, would reach about 63 high-burden LGAs (55–71) and miss about 52 (40–64). Of the LGAs
chosen, 38% (30–46%) would not be high-burden. Bauchi's average was 46%, but its LGAs ranged from 26% to 76%.

## Areas that were never surveyed

![Three bars. Surveyed areas only: 87 to 111 high-burden areas. All 774 areas with the model filling the gaps: 101 to 130. All 774 areas with nothing assumed about the 120 unsurveyed ones: 87 to 231.](docs/figures/high_burden_count_range.png)

No household was interviewed in 120 LGAs, which hold 11.04% of the population. If nothing is assumed about them, the number of
high-burden LGAs could be anywhere from **87 to 231**. Of that 144-wide range, 120 is missing information and not statistical noise.

## How far the estimates can be trusted

Areas were hidden from the model, predicted, and compared with what their households had reported. All four tests are shown whether
they passed or failed. The pass marks (coverage 90–98%, average error within ±0.15, spread of errors 0.85–1.15) were fixed before
any test ran and never changed. Two of the tests, the second and third rows, were added after the other two had reported, each
specified before it was run. An asterisk marks a failure.

| What was hidden | Hidden neighbours per LGA | Coverage | Average error | Spread of errors |
|---|---|---|---|---|
| Scattered LGAs, neighbours kept | 0.8 | 94.0% | −0.05 | 1.11 |
| LGAs placed like the unsurveyed ones | 0.95 | 89.0%* | −0.06 | 1.18* |
| LGAs with more neighbours hidden | 1.7 | 90.0% | −0.07 | 1.18* |
| A whole geopolitical zone | 5.4 | 77.5%* | −0.65* | 1.65* |

The estimates are dependable near surveyed places and not far from them. With the North East hidden the model predicted 24.7%
where households had reported 54.8%; for the North West, 21.2% against 41.6%. Intervals for unsurveyed LGAs should be widened by
about 18%. None of these tests validates the interval for the count.

## Technical detail

This part follows the [supplement](docs/resubmission-food-security/supplementary.pdf).

### The model

Household-level binomial with a BYM2 spatial field and an IID cluster effect:

$$
\mathrm{logit} \Pr(Y_h = 1) = \mathbf{x}_h'\boldsymbol{\beta} + u_{s(h)} + v_{c(h)},
\qquad
u_s = \sigma_u(\sqrt{\phi} \tilde{u}_s + \sqrt{1-\phi} \epsilon_s),
$$

with $\tilde{u}$ an intrinsic CAR field on the queen-contiguity graph (774 nodes, 2,230 edges, one
connected component), $\epsilon$ IID, and $v$ an IID effect for the 1,380 survey clusters. Ten design
columns from eight household covariates; no area-level covariates in the primary model.

Posterior summaries: precision for the LGA field 0.904, **φ = 0.971 (0.902–0.997)** — the between-area
variation is almost entirely spatially structured, the opposite of what the state-level analysis found —
cluster precision 4.784, WAIC 37,942.17, mode status 0. There are 20,000 joint draws; the BYM2 field is
read from prediction rows rather than reconstructed from the latent blocks.

### Why the count needs more than separate area estimates

Let $I_s(c) = \mathbf{1}\lbrace \theta_s > c \rbrace$ and $C(c) = \sum_{s=1}^{n} I_s(c)$. With marginals
$p_s = \Pr\lbrace I_s(c)=1 \rbrace$ and pairwise probabilities $P_{st} = \Pr\lbrace I_s(c)=1, I_t(c)=1 \rbrace$,

![The mean is the sum of the marginal probabilities; the variance adds twice the sum over pairs of (P_st - p_s p_t)](docs/figures/eq_count_identity.png)

The mean is fixed by the marginals alone, because expectation is additive. The variance is not: it needs
the pairwise terms, which no set of area-by-area estimates reports.

The sharp bounds given the marginals only, with $S=\sum_s p_s$, $k=\lfloor S \rfloor$ and $f = S-k$:

$$
f(1-f) \le  \mathrm{Var}(C) \le  \sum_{s,t}\min(p_s,p_t) - S^2 .
$$

For this application that is $\mathrm{Var}(C) \in [0.0244,\ 5492.63]$, i.e.
$\mathrm{sd}(C) \in [0.156,\ 74.11]$. **The model's variance of 54.509 sits 0.99% of the way up its
own feasible range** — so the interval 101–130 is a property of the model's dependence structure, not
something the data determine.

![The 774 area estimates, ordered, with the 120 unclustered areas drawn separately](docs/figures/fig1_lga_estimates.png)

*Posterior mean prevalence by LGA, ordered, with 95% intervals. Areas with no sampled cluster (dashed) are
drawn separately from those with at least one.*

![Feasible variance range against the fitted value](docs/figures/fig2_feasible_variance.png)

*The feasible range of the count's variance given the marginals, on a log axis so the fitted value is not
flattered by the much larger upper bound.*

A method treating LGAs as independent would put the standard deviation of the count at 6.345 instead of 7.383, about 14% too
small. The ratio of the pairwise term to the independent term is 0.354, and 0.187 with an exchangeable area effect.

## Reproducing

R 4.5.2 with R-INLA 25.10.19, `sf`, `spdep`; Python 3.14 with `pyreadstat`, `pandas`, `numpy`, `pyproj`.

```
python scripts/build_analysis_households.py   # analysis dataset (needs the licensed microdata)
python scripts/extract_fi_state.py            # direct state estimates
Rscript scripts/lga_assign.R                  # clusters -> LGAs
Rscript scripts/lga_dataset.R                 # population denominators, household merge
Rscript scripts/lga_model.R                   # the fit and the count functional (~35 min)
Rscript scripts/identif_bounds.R              # identification bounds (5 s, reads the saved draws)
Rscript scripts/theory_counts.R               # the four propositions, checked numerically
Rscript scripts/calibration_spatial.R         # design 1: whole region removed
Rscript scripts/calibration_lga_cv.R          # design 2: single areas, neighbours kept
Rscript scripts/calibration_matched_exposure.R
Rscript scripts/calibration_exact_exposure.R  # design 4: the 120 areas' own exposure
Rscript scripts/make_figures.R                # the two figures under Technical detail
Rscript scripts/food_security_profile.R       # results by household group, zone and state
Rscript scripts/household_coefficients.R      # odds ratios (refit, checked against the published fit)
Rscript scripts/food_security_targeting.R     # state-average rule and the paper's three figures
python scripts/check_resubmission_numbers.py  # 61 typed numbers and table rows against the saved results
```

The last command needs no licensed data, so anyone can run it.

Every number in this file is produced by one of those scripts and stored as JSON or CSV under `data/derived/`.

## Repository map

| Path | Contents |
|---|---|
| `docs/resubmission-food-security/` | **Current paper** and supplement, with sources |
| `docs/submission-food-security/` | First *Food Security* version, kept as sent |
| `docs/manuscript/`, `paper.pdf` | Earliest version, written for a call that was later cancelled |
| `docs/theory.tex` | Propositions and proofs, first version. Two statements in it are wrong; the corrected copy is in the current paper's folder |
| `data/derived/` | Area-level results as JSON/CSV — the artefacts behind every number above |
| `data/public/` | Boundaries and other redistributable inputs |
| `scripts/` | One script per stage, as listed above |
| `AGENTS.md` | Rules, verified facts and data traps for anyone (or any tool) working on this repository |
| `PLAN.md` | Phase-by-phase state, defect register, what remains unproven |
| `.agent/` | Ticket reports: what was asked, what was verified, what is still open |

## Data and licences

**Code is MIT. Results, documentation and write-ups are CC BY 4.0** — see `DATA_LICENSE.md`.

| Input | Source | Licence |
|---|---|---|
| NDHS 2024 microdata | [DHS Program](https://dhsprogram.com/) | DHS data-use agreement; **not redistributed here** |
| LGA and state boundaries | geoBoundaries | CC BY 4.0 |
| LGA population | COD-PS (NBS/UNFPA), 2020 projections | CC BY-IGO |

## Limitations, stated plainly

- **The survey design is not in the likelihood.** Weighted national prevalence is 29.10%, the fitted
  unweighted quantity 27.74%. The estimates describe the unweighted sample.
- **The count interval is not validated** by any of the four calibration designs.
- **No regional extrapolation.** A held-out region is predicted near 0.13–0.28 whatever the truth.
- **No calibrated map for the 120 unclustered areas**, and no way to score them: no truth exists for them.
- **LGA assignment** uses geoBoundaries polygons, not the survey's own boundaries; population denominators
  are 2020 projections from the 2006 census.
- **Area covariates are inert**: 19 of 20 coefficient intervals contain zero. Nightlights, travel time and
  livestock could not be interpolated from 1,380 sample points at all — the variables that most plausibly
  drive food insecurity are the ones this design cannot recover.
- The pairwise variance term is 14.2 ± ~1.7 (split-half 13.37 against 15.12 at 20,000 draws).

## Prior work, and what is claimed

Estimates for Nigeria exist at two levels: single-LGA cross-sectional surveys (Egor, Edo State; Akinyele,
Oyo State) and a mapping of household food insecurity across the 109 senatorial districts from the 2018/19
NLSS. What we did not find is a set of estimates for the **national set of 774 LGAs**, and any published
interval for the **count** of areas above a threshold. The claim is worded that way, and deliberately not
as "novel" or "first".

## Citing

```bibtex
@unpublished{bannister2026severe,
  author = {Bannister, Jerry Zachary},
  title  = {Severe food insecurity in Nigeria's 774 local government areas: what state averages hide},
  year   = {2026},
  note   = {Manuscript submitted for publication},
  url    = {https://github.com/batestguy/food-insecurity-nigeria}
}
```

Please also cite the survey; see `DATA_LICENSE.md`.

## Status

**Submitted to *Food Security* (Springer) on 26 December 2026. It has not been accepted or published.** Earlier versions had a
different title and focus. What was wrong in them and has been corrected is listed in the
[current paper's README](docs/resubmission-food-security/README.md). `PLAN.md` carries the state and the defect register;
`.agent/` holds the per-ticket verification reports.
