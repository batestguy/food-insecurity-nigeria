# Severe food insecurity in Nigeria's 774 local government areas: what state averages hide

Manuscript submitted to *Food Security* (Springer), December 2026. The earlier version is in
`docs/submission-food-security/`. All files sit in one folder because the journal's system cannot build from subfolders.

| Purpose | Files |
|---|---|
| Manuscript | `main.pdf`; `main.tex`, `introduction.tex`, `methods.tex`, `results.tex`, `discussion.tex`, `declarations.tex`, `lineno.sty`, `fig_map.pdf`, `fig_states.pdf`, `fig_count.pdf` |
| Supplementary Information | `supplementary.pdf`; `supplementary.tex`, `theory.tex`, `fig_estimates.pdf`, `fig_feasible.pdf` |
| All sources, flat | `latex-sources.zip` |

## Reproduce (repository root)

    Rscript scripts/food_security_profile.R         # household and zone results
    Rscript scripts/household_coefficients.R        # odds ratios (refit, checked against the published fit)
    Rscript scripts/food_security_targeting.R       # state-rule results, Figures 1-3
    python  scripts/check_resubmission_numbers.py   # typed numbers against the saved results
    cd docs/resubmission-food-security && pdflatex main && pdflatex main && pdflatex supplementary && pdflatex supplementary

The three R scripts need the licensed DHS microdata, which is not in this repository. The Python check does not.

## Corrections to the earlier version

- The pass marks for the four model tests were fixed before any test ran. The third and fourth tests were designed
  after the first two had reported, each before it was run. The earlier text said all four were fixed in advance.
- `theory.tex` here corrects two statements in `docs/theory.tex`: one line of a worked example, and a remark that the
  identified sets are nested (they shift with the threshold but are not nested). No reported result changes.
