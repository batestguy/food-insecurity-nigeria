# Food Security (Springer) submission version

> **Superseded on 26 December 2026.** The current paper is in `docs/resubmission-food-security/`. This folder is the first
> version, kept as it was sent; the text below describes it as of 12 December 2026. Known errors are listed in the current README.

This directory is a **second, reformatted version** of the manuscript in
`docs/manuscript/`, prepared for *Food Security* (Springer, ISSN 1876-4517). The
NMC Abuja version is untouched: `docs/manuscript/` and `paper.pdf` at the repo
root are still exactly what was emailed on 2026-11-24.

**This replaced the NMC version.** The Journal of Mathematical Sciences (NMC
Abuja) call for papers was cancelled, which is why the 2026-11-24 submission drew
no reply; the NMC route is closed and no withdrawal is needed. The NMC files are
kept only as the record of what was emailed.

## What changed, and why

The requirements below were read from
<https://link.springer.com/journal/12571/submission-guidelines> on 2026-12-05.

| Requirement | NMC version | This version |
|---|---|---|
| Line numbers | none | `lineno`, mandatory — the journal returns manuscripts without them |
| Abstract | 235 words, three paragraphs, journal allows 250 | 236 words, **one paragraph** (the journal forbids successive paragraphs) |
| Section order | Introduction, Methods, Results, Discussion, Conclusions, Declaration, References | Introduction, **Materials and Methods**, Results, Discussion, **Declarations**, References — no Conclusions section, because the prescribed Research Article format has none |
| Body length | none set, 28 pp | **6,770 words**, target "approximately 8,000" excluding abstract, keywords, references, figures and tables |
| Proofs | in the body (`docs/theory.tex`) | moved to `supplementary.tex`, submitted as Supplementary Information |
| Keywords | 7 | 5 (journal asks for 4–6) |
| Title | 24 words | unchanged, inside the 25-word limit |
| Running title | none | "Sharp bounds for a count of areas above a threshold" (54 characters) |
| Spelling | mixed | British throughout |
| Declarations | one Declaration section | Funding, Competing interests, Ethics approval, Consent, Data availability, Code availability, Authors' contributions, Acknowledgements |
| Author bio + photo | not required | required by the journal, template in `author-bio-TEMPLATE.txt` |
| Suggested reviewers | not required | `suggested-reviewers.txt` |

Nothing was added to the argument. The cuts are of repeated explanatory
paragraphs; every headline number in the abstract, results, discussion and
theory table survives.

## Files

| File | Contents |
|---|---|
| `main.tex` | preamble, title page, single-paragraph abstract, keywords, the 20-item APA 7th reference list |
| `introduction.tex` | ~1,175 words |
| `methods.tex` | Materials and Methods, ~2,486 words, Propositions 1 and 2 stated in the body |
| `results.tex` | ~1,848 words, two tables, four figures |
| `discussion.tex` | ~1,261 words, absorbs the old Conclusions |
| `declarations.tex` | the journal's required statements |
| `supplementary.tex` | standalone SI; `\input{../theory.tex}` unchanged, so the proofs are the verified ones |
| `lineno.sty` | vendored from CTAN because this TinyTeX has no `tlmgr`-installable copy; required for line numbers |
| `wordcount.py` | counts body words against the 8,000 limit; exits non-zero if over |
| `cover-letter.txt`, `suggested-reviewers.txt`, `author-bio.txt` | submission materials |

## Build

```
cd docs/submission-food-security
pdflatex main.tex && pdflatex main.tex
pdflatex supplementary.tex && pdflatex supplementary.tex
python wordcount.py
```

Produces `main.pdf` (19 pp) and `supplementary.pdf` (7 pp). Both build with exit
0 and no LaTeX warnings, no overfull boxes and no undefined references as of
2026-12-05. `pdflatex` is at
`C:\Users\TOSHIBA\AppData\Roaming\TinyTeX\bin\windows\pdflatex.exe`.

## Still outstanding before this can be sent

1. **Supply a photograph.** The biography is final (`author-bio.txt`, 107 words,
   no blanks: Senior Statistician, Academic Planning and Quality Assurance, ATBU).
   No AI-use statement is included: the author has declined it as unnecessary.
2. **Confirm one reviewer address** — the list in `suggested-reviewers.txt` now
   carries a checked affiliation and a sourced address for each name, except
   Wakefield's, who moved to UBC in September 2026 and whose UBC address may
   differ from the UW one given.
3. **Confirm the ethics statement** is true of the author's institution, as for
   the NMC version.
4. **Amend the DHS project description** to cover a food-insecurity outcome, as
   required by the DHS data-use terms.
