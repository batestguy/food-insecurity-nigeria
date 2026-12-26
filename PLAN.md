# PLAN.md — state of the food-insecurity small-area paper

This is the **state file**. `AGENTS.md` holds the rules, traps and settled decisions; this file holds
where the work actually stands, what each phase must produce, and what to do when one fails.

Update it whenever a ticket finishes. If a phase changes status, the change goes here first.

Last updated: 2026-12-26. The rewritten paper is with *Food Security* as **FOSE-D-26-01822**, status *New Submission*.

---

## 2026-12-26 — paper rewritten and submitted to Food Security as FOSE-D-26-01822

**State: with the journal, status *New Submission*. Nothing to do on the paper until the editors write.** It replaces
FOSE-D-26-01711, which is closed. The decision letter is confidential, so its content, the response letter and the cover letter
stay local (`.scratch/private-notes-2026-12-26.md`, and the files listed in `.git/info/exclude`). Do not copy them into a tracked file.

**Paper:** `docs/resubmission-food-security/`, "Severe food insecurity in Nigeria's 774 local government areas: what state
averages hide". 17 pp, about 4,500 body words, 34 references (15 from *Food Security*), three new figures, 9-page supplement.
The model and data are unchanged; the questions, results reported, literature and language are new.

| New result | Value | Artefact (`data/derived/`) |
|---|---|---|
| Poorest / richest fifth of households | 46.4% / 10.5% | `fs_profile_households.csv` |
| High-burden LGAs in the North East and North West | 107 of 115 (94-120), 93% | `fs_profile.json` |
| High-burden LGAs missed by choosing the 5 states at or above half | 52 (40-64), 45% | `fs_targeting.json` |
| People living in the missed LGAs (2020 projections) | 12.5 million (9.5-15.5) | `fs_targeting.json` |
| North East hidden from the model: predicted / reported | 24.7% / 54.8% | `fs_targeting.json` |

**Checks:** `household_coefficients.R` refit reproduces WAIC 37,942.17; `check_resubmission_numbers.py` 61 strings, 0 missing;
clean build exit 0; the journal's own PDF (29 pp) read before approval. Code and results pushed as `5045340`.

**Errors of the first version, corrected in the new one**
1. "All four designs were fixed before the runs" was false. The pass bands were; T16 and T17 were designed after T12 and T13
   had reported, each before it was run.
2. `docs/theory.tex` says the identified sets are nested (they shift, with equal width) and miscomputes one line of the converse
   remark. That file is unchanged; the corrected copy is `docs/resubmission-food-security/theory.tex`.
3. The author's name was in the wrong order. It is **Jerry Zachary Bannister**.
4. Three reference years.

**Not verified:** the journal's guideline page returned HTTP 503 all day, so the format rests on notes taken 2026-12-05. For the
references added in this version the abstract was read, not the full text.

**Editorial Manager, learned the hard way:** the upload field takes one file at a time; a first file can lose its item type, so
re-read the grid; `.tex` files typed as Electronic Supplementary Material are not built, so attach `supplementary.pdf` too; do not
attach `main.pdf` beside `main.tex`, or the paper prints twice; the author logs in himself.

**Open**
- ~~DHS project description~~ **Done 2026-12-26, after submission.** Food insecurity was added to the existing project on the DHS
  site; the original text was kept, and the saved version was reopened and matched. Nigeria access is unchanged.
- AI-use statement: none, by the author's decision (2026-12-05, repeated 2026-12-26).
- Send a PDF to references@dhsprogram.com when the paper is published.

---

## 2026-12-12 — bundle did not build; flat bundle built and verified

Mail checked via Gmail search for FOSE-D-26-01711 (4 conversations). Newest, 12 Dec 2026 03:18, from Food Security (`em@editorialmanager.com`), signed Raiza Mae Ramirez, JEO Assistant. Only defect listed, verbatim: "The Latex bundle did not build properly during the technical checking process. Kindly reupload the files."

**Cause.** The 10 Dec upload attached the `.tex` files and the four figure PDFs individually, but `results.tex` points to `figures/fig_....pdf`, and the zip carried a `figures/` subfolder. Editorial Manager warns it cannot process a zip containing subfolders, and its build needs all source and figure files at one level with bare figure names. Those two facts together explain the failed build. The journal letter gives no build log, so the cause is strongly supported by EM documentation but not confirmed by a journal log.

**Fix built 2026-12-12** (script `.scratch/build_flat_bundle.py`, scratch): staged folder `.scratch/flat-bundle/` with 13 files at one level — six manuscript `.tex`, `supplementary.tex`, `theory.tex`, `lineno.sty`, and the four figure PDFs. Staged copies rewrite `figures/fig_....pdf` to bare `fig_....pdf` and `\input{../theory.tex}` to `\input{theory.tex}`. Repo originals in `docs/submission-food-security/` are unchanged. Old zip backed up to `.scratch/latex-sources-old.zip`; new flat `docs/submission-food-security/latex-sources.zip` written with no subfolder and no `README.txt`.

**Verified by clean-room compile** in `.scratch/flat-bundle/` only: `pdflatex main.tex` twice, exit 0 both passes; `pdflatex supplementary.tex` twice, exit 0 both passes; no undefined references, no missing figures; `main.pdf` 493,114 bytes, `supplementary.pdf` 283,255 bytes.

**Still to do.** Author logs in to Editorial Manager himself (agent must not see or type credentials). In FOSE-D-26-01711, replace the faulty source items with the flat files or the flat zip, set item types and order (main `.tex` first, style file, then figures), build PDF for approval, view, approve, and confirm the new status. No login was attempted in this session; CDP port 9333 was empty, so no live EM session was available.

---

## 2026-12-12 (later, completed) — flat sources uploaded, PDF built, record approved

The author logged in himself in a dedicated Edge window (agent never saw or typed credentials).
FOSE-D-26-01711 was found under **Incomplete Submissions (1)** and opened via *Edit Submission*.
Server copies were downloaded first and the fault was confirmed on the server itself: `results.tex`
still pointed to `figures/fig_....pdf` and `supplementary.tex` still did `\input{../theory.tex}`.

**Removed in EM:** the 11 Dec Word file (`upload-11af2bd4ca21299c.docx`, typed as abstract),
the faulty `results.tex`, and the faulty `supplementary.tex` (removal needed the page's own
jQuery UI dialog — the Proceed button; plain form submits do nothing). **Uploaded from the flat
staging folder** `.scratch/flat-bundle/`: corrected `results.tex` (Manuscript) with bare figure
names, corrected `supplementary.tex` (Electronic Supplementary Material) with `\input{theory.tex}`,
and `abstract.txt` (abstract). Item types were set via the page's jQuery change handler and verified
in the grid. The flat `latex-sources.zip` was **not** uploaded: the blueimp `#fileInput` would not
accept the `.zip` in this Edge build even though it accepted nine other files; the loose flat
sources are the build input, so the zip is a bonus, not a blocker.

**Built and approved 2026-12-12.** The wizard was walked (all steps Completed) and
*Build PDF for Approval* clicked. The first click returned *“File-related information is missing”* — a
wizard-side check — but the PDF still built: status moved *Building PDF* → *Needs Approval*.
*View Submission* downloaded the built PDF (`FOSE-D-26-01711.pdf`, 2,010,280 bytes, 46 pages —
main + supplement, doubled by EM). The figure pages were inspected as rendered images: Figure 1
shows the crisis line and both area groups, Figure 2 shows sd from 0.156 to 74.11 with the fitted
model near the lower end, Figure 3 shows 87–231 against 101–130, and Figure 4 shows the four
holdout designs against the 0.90–0.98 band. Tables 1 and 2 also rendered correctly. *Approve
Submission* was clicked and the *“Are you sure…”* dialog confirmed with OK. EM returned: **“Thank
you for approving the changes to … by the Editorial Office.”** Author Main Menu after approval:
*Sent Back (0)*, *Incomplete (0)*, *Waiting for Approval (0)*, *Submissions Being Processed (2)*.
FOSE-D-26-01711 stands there as **New Submission**, initial date submitted **12 Dec 2026**, alongside
FOSE-D-26-01687 (*Editor Assigned*). Drivers: `.scratch/em12_*.py` (scratch, git-ignored).
No reply e-mail has been sent.

---

## 2026-12-10 (later, completed) — editable sources attached, record approved and resubmitted

The author logged in himself in a dedicated Edge window (agent never saw or typed credentials;
the automated-Chrome windows rendered dark/uneditable on this machine and were abandoned —
EM's own screenshots render bright, a local GPU/display fault in those windows, not the site).
FOSE-D-26-01711 was found under **Submissions Sent Back to Author (1)** — *Waiting for Author's
Approval* reads (0) because the office sent it back rather than parking it in Waiting — opened via
*Edit Submission* (`submit_revision.asp?msid={634EED74-…}`), Article Type left as selected, then
*Attach Files*. EM's upload widget is the dynamic (blueimp AJAX) `#fileInput` (`upload_file`),
not the static `#fileInput2`/`btnSubmit` form; `set_input_files` alone does not populate
`#fileInput.files` in this Edge build — the trigger that works is set files + jQuery `change`,
then poll `currentlyUploading`/`numFilesToUpload` and the grid rows (filename+size+date) until settle.
Driver: `.scratch/em_upload2.py` (scratch, git-ignored).

**Attached and verified in the grid (10 Dec 2026), per-row item types set and re-read:**
`main.tex`, `introduction.tex`, `methods.tex`, `results.tex`, `discussion.tex`, `declarations.tex`
→ Manuscript; `lineno.sty` → LaTeX Supporting File(s); the four `fig_*.pdf` → colour figure;
`supplementary.tex` + `theory.tex` → Electronic Supplementary Material; `abstract.txt` → abstract.
Pre-existing items kept: `main.pdf`, `supplementary.pdf`, passport photo, `author-bio-plain.txt`,
`abstract-jzb.txt`. The bio re-upload was correctly blocked as a duplicate filename (the editable
bio was already attached). `latex-sources.zip` as Compressed File was unpacked by EM, which then
warned *“Unsupported LaTeX Submission Format — cannot process a zipfile containing one or more
subfolders”* (ours has `figures/`) and left a stray `README.txt` row typed “Choose” — harmless to
the build; the individual editable files above are what the letter asked for. On the final re-check
that stray row was already gone (19 rows, zero “Choose”, zero warnings).

**Walked and approved 2026-12-10 on the author's explicit instruction** ("Please check if everything
is fine then do all, I approve"). Attach Files → General Information (classifications
60.070/60.100/60.120) → Review Preferences (Wakefield, Chacón-Montalván, Giorgi, Moraga) →
Additional Information (NMC disclosure, no special issue, Research Square consent) → Comments →
Manuscript Data (title, abstract, five keywords, one author **Jerry Zachary Bannister**, funding
not available) → *Build PDF for Approval*. EM built the PDF (status *Building PDF* → *Needs Approval*),
required *View Submission* before approval (the built PDF downloaded), then the warning *"Are you
sure you want to approve this submission?"* was confirmed. EM returned: **“Thank you for approving
the changes to … by the Editorial Office.”** Author Main Menu after approval: *Submissions Sent Back
to Author (0)*, *Waiting for Author's Approval (0)*, *Submissions Being Processed (2)* — the record is
back with the editorial office. Drivers: `.scratch/em_checkapprove.py`, `em_advance3.py`, `em_walk.py`,
`em_viewapprove.py`, `em_finalok.py`, `em_status.py` (scratch, git-ignored). No reply e-mail has been
sent; one may optionally be sent to the editorial office confirming resubmission with sources.

---

## 2026-12-10 — Editorial Office sent FOSE-D-26-01711 back: editable sources required

E-mail from Raiza Mae Ramirez, JEO Assistant, *Food Security*
(`em@editorialmanager.com`), **10 December 2026, 04:38**, subject
“FOSE-D-26-01711 - The Editorial Office has to send back your manuscript”.
It is the only defect listed in the letter. Verbatim:

> • Kindly use an editable source file for your manuscript files (Abstract,
> Manuscript, Author's bio, etc) for us to be able to proceed with your
> submission. If you used LaTeX please be sure to send all LaTeX support
> files (e.g., .cls; .sty; .bst; .bib; etc.) along with the main LaTeX
> file(s) and figure file(s).

The letter directs the author (username `batestguy`,
<https://www.editorialmanager.com/fose/>) to **Submissions Waiting for
Author's Approval** → *Edit Submission* → make the changes → *Approve
Submission*. No deadline is stated in the letter. This explains the 9 Dec
outcome: PDFs plus a note offering sources “on request” is not what the
office asked for.

**Defect in the old package.** The previous `latex-sources.zip` was never
uploaded (the 9 Dec entry below records the loose sources being removed),
and it would not have compiled on the journal's side anyway:
`supplementary.tex` does `\input{../theory.tex}`, and `theory.tex` was
not in the zip.

**Rebuilt 2026-12-10** (`docs/submission-food-security/latex-sources.zip`,
145,322 bytes, 17 entries): `main.tex`, `introduction.tex`, `methods.tex`,
`results.tex`, `discussion.tex`, `declarations.tex`, `lineno.sty`,
`abstract.txt`, `author-bio-plain.txt` (the 111-word bio as uploaded,
wheelchair-user sentence included), the four figure PDFs under
`figures/`, `supplementary.tex` with its input rewritten to
`\input{theory.tex}`, `theory.tex` beside it (staged copy only —
`docs/theory.tex` in the repo is untouched), and a `README.txt` with the
build order. No `.cls`/`.bst`/`.bib` exists to send: the manuscript uses
the base `article` class and an embedded bibliography in `main.tex`.

**Verified by clean-room compile** in an isolated folder containing only
the staged package (`.scratch/latex-package/build-test/`):
`pdflatex main.tex` ×2 and `pdflatex supplementary.tex` ×2, both exit 0,
zero undefined-reference/rerun warnings, zero overfull boxes; rebuilt
PDFs are the same byte size as the submitted ones (493,138 and 283,255
bytes; hashes differ only by PDF metadata/timestamps). Builder:
`.scratch/build_sources.py` (git-ignored scratch, not part of the repo).

**Still for the author — not done here.** Log in to Editorial Manager,
open FOSE-D-26-01711 under *Submissions Waiting for Author's Approval*,
*Edit Submission*, and replace/add the editable items (`.tex` sources and
figures, supplement + `theory.tex`, editable abstract and bio texts;
keep the PDFs as the viewable files), then *Approve Submission*. If this
install rejects `.tex` item types as Snapp did on 2026-12-05, upload
`latex-sources.zip` as the supporting file and/or send it to the
editorial office — the letter's wording is the authority, so try the
editable items first. Do not reintroduce the phantom second author or
the wrong name order fixed on 9 Dec. No login was attempted, nothing was
uploaded, and no reply e-mail has been sent.

Also unrelated and still outstanding: the DHS project-description
amendment (see Resume section below).

---

## 2026-12-09 — submitted to Food Security as FOSE-D-26-01711

The Editorial Office e-mailed on **8 December 2026** that the record begun on 5 December
(`FOSE-S-26-02372`) was still **incomplete**, with a 14-day window before it would be removed. The
record was opened from the author's Editorial Manager account and completed field by field.

**Defects found in the saved draft, and fixed:**

| defect | what it would have done | fix |
|---|---|---|
| 11 uploaded files (`main.tex`, five section `.tex`, `lineno.sty`, four figure PDFs) had **no item type** | this was the actual reason the Attach Files step never completed; the wizard would not advance | the loose sources were removed: this install offers no “LaTeX supporting file” type for `.tex`, and `results.tex` was missing from the set anyway. The submitted artefacts are `main.pdf` + `supplementary.pdf`; the sources are offered on request in the comments box |
| the `abstract.txt` item carried the author as **“Jerry Bannister Zachary”** | the wrong name order in the first page of the built PDF, against the ORCID authority | replaced with a corrected `abstract.txt` (the journal rejects a second upload of the same filename, so it was uploaded as `abstract-jzb.txt` and the old item removed) |
| a **second author “Jerry Bannister”** had been auto-created from the metadata | a phantom co-author on the submission and in the built PDF | removed; one author, Mr Jerry Zachary Bannister (corresponding, first) |
| abstract metadata field empty | required | filled with the 236-word single paragraph |

**Metadata submitted:** Research article; classifications 60.070 Agricultural Statistics,
60.100 Assessment of food insecurity, 60.120 The geography of food insecurity; five keywords;
four suggested reviewers (Wakefield, Chacón-Montalván, Giorgi, Moraga, addresses as verified
2026-12-05); funding “not applicable / no funding received”; no special issue; manuscript not under
consideration elsewhere, with the cancelled NMC call disclosed in full in the questionnaire.

**Result:** the PDF was built, the author approved it, and the portal returned
**“Thank you for approving”**. The record now stands in *Submissions Being Processed* as
**FOSE-D-26-01711**, initial date submitted **9 December 2026**.

---

## 2026-12-05 — Food Security version prepared (venue change in preparation, not yet executed)

**Decision of record: the venue is now *Food Security* (Springer, ISSN 1876-4517).** The Journal of
Mathematical Sciences (NMC Abuja) call for papers was **cancelled** — that, not a lost e-mail, is why the
2026-11-24 submission drew no reply. The NMC route is closed, so no withdrawal is needed and no letter was
sent; `nmc-status-email.txt` was deleted as obsolete. *Food Security* is free on the subscription route,
36 days median to first decision, and has published the closest small-area food-insecurity work
(`10.1007/s12571-024-01494-5`). Nothing has been sent to Springer yet: the paper cannot be described as
unpublished-elsewhere until the author says the NMC route is abandoned, which the cancellation settles, but
the biography, photograph and reviewer addresses below do not exist yet.

**What was built.** `docs/submission-food-security/` — 19 pp, exit 0, no LaTeX warnings, no overfull
boxes, no undefined references; `supplementary.pdf` 7 pp on the same build. The NMC files in
`docs/manuscript/` and `paper.pdf` are unchanged.

| change | why |
|---|---|
| line numbers added (`lineno`) | mandatory; without them Springer returns the manuscript |
| abstract to one paragraph, 236 words | the journal forbids successive paragraphs; 150–250 allowed |
| Methods renamed "Materials and Methods"; **Conclusions section removed**, its content absorbed into Discussion | the prescribed Research Article format has no Conclusions section |
| proofs moved to `supplementary.tex` | body now **6,770 words** against "approximately 8,000" |
| keywords 7 → 5; running title added; British spelling throughout | journal requirements |
| Declarations split into Funding / Competing interests / Ethics / Consent / Data / Code / Contributions / Acknowledgements | journal requirements |
| `cover-letter.txt`, `suggested-reviewers.txt`, `author-bio-TEMPLATE.txt` | submission materials the journal requires |

**`lineno.sty` is vendored** in that directory: this TinyTeX has no working `tlmgr` (pubkey missing), so
the package was fetched from CTAN and sits beside `main.tex`. The NMC build never needed it.

**What this does not do.** It does not create a Springer account. **AI-use disclosure: declined by the
author on 2026-12-05** — no statement is made in the manuscript and the question is closed.

**Biography, final 2026-12-05.** `author-bio.txt`, 107 words, no blanks: Senior Statistician, Academic
Planning and Quality Assurance, Abubakar Tafawa Balewa University. The degrees sentence was removed rather
than left blank — the paper does not establish them and none may be asserted; the note in the file says how
to add one sentence back if the author wants it. The photograph is still the author's to supply.

**Reviewer list, verified 2026-12-05 — the first draft named a dead man.** Dr Hukum Chandra (ICAR-IASRI)
was suggested as the food-insecurity reviewer; ICAR-IASRI's Annual Report 2022 records a posthumous
certificate of appreciation to him and its project table lists him as "expired as on 26.04.2021", and the
ISI runs a Hukum Chandra Memorial Prize for 2026. A memorial biography still circulating in the present
tense is what made the error easy. Two further corrections came from the same pass: **Wakefield moved from
the University of Washington to UBC on 1 September 2026** (UW now lists him only as Affiliate Professor,
and still publishes `jonno@uw.edu`), and the closest paper's first author is **Erick** A. Chacón-Montalván,
not Emanuele — Emanuele Giorgi is his co-author, and the earlier draft had merged the two names. Chandra is
replaced by Giorgi (Birmingham, `e.giorgi@bham.ac.uk`, from his own CV dated 2026-10-22); Chacón-Montalván's
address `erick.chaconmontalvan@wur.nl` comes from the CRAN record of `spifa` (2026-10-22), which also shows he
has moved from KAUST to Wageningen. Every name in `suggested-reviewers.txt` now carries its source.

**Zenodo DOI: blocked on the author, not on the repository.** The GitHub account is authenticated as
`batestguy` and no release exists, but the repository has **no webhooks at all**, so the Zenodo integration is
not enabled and a release cut today would mint no DOI — it would only publish a version with no identifier.
The deposit is therefore a two-minute action in his own browser: sign in to Zenodo with GitHub, open
Settings → GitHub, flip `batestguy/food-insecurity-nigeria` on, then cut the release; Zenodo reads
`.zenodo.json` for the metadata, which is already written and validated. Nothing was released.

**Submission attempted 2026-12-05 — blocked at authentication, not at the form.** The journal does **not**
use Editorial Manager: `editorialmanager.com/foodsec` redirects to the Aries corporate homepage. The real
entry point is Springer Nature's Snapp system, `submission.springernature.com/new-submission/12571/3`
(submission type `3`), which returns *"Log in, or register a new account to continue with your submission to
Food Security"* with three routes: e-mail address + Continue, Continue with Google, Continue with ORCID.
None can be taken automatically. The e-mail route needs the Springer Nature password, the ORCID route needs
the ORCID password (ORCID pre-fills `jzbannister@atbu.edu.ng` but nothing else), and the Google route hits
`accounts.google.com` with an **empty** sign-in field — the saved mail profile holds no live Google session,
so there is no way in without a secret only the author possesses. A headed browser is therefore left open on
that page with the address filled in. Everything the form will ask for is staged on disk; the form itself has
not been seen beyond the gate.

**Next actions, in order.** (1) Supply a photograph and confirm Wakefield's current address. (2) Confirm the
ethics sentence. (3) Amend the DHS project description. (4) Enable the Zenodo integration and cut the
release. (5) Submit to *Food Security* as a Research Article, with the manuscript, the LaTeX source, the
Supplementary Information and the cover letter.

---

## Resume here — read this first next session

**One paragraph of orientation.** The paper is a Bayesian small-area study of **severe household food
insecurity in Nigeria** from the 2024 DHS, fitted in R-INLA, written for the **Journal of Mathematical
Sciences** (NMC Abuja, Vol. 8 Issue 1, deadline **30 December 2026**, free, submitted by email to the editor
on the call-for-papers poster). Its contribution is not the estimator — that is published work — but three
things that are ours to defend: **sharp bounds on the variance of the count of areas above a threshold given
only the marginals**, a **spatial cross-validation protocol with pass rules fixed in advance and applied in
four designs**, and a **partial-identification statement** for the areas with no cluster. The Nigerian
application is the demonstration, not the claim. The repository is public at
**https://github.com/batestguy/food-insecurity-nigeria** (`main`). Nothing is running and nothing is queued
at the end of this session.

**What the session of 2026-11-24 did, in one place.** The manuscript is now complete and has been read
on screen page by page. In order:

1. **The four figures were inspected for the first time** and had four faults: the vertical axis title of
   `fig_estimates` was drawn horizontally (because `par(las = 1)` also governs `mtext`), row labels in two
   figures were clipped mid-word, a calibration label asserted "fails all three criteria" beside a design
   that passes one of them, and the crisis-line label sat on top of the data. All repaired;
   `make_figures.R` now carries a `stopifnot` that refuses to build if its verdicts disagree with
   `tab:calibration`.
2. **A number disagreement was found and settled**: the manuscript said the single-area calibration design
   ran at exposure 0.88; the artefact and the calibration script's own header say 0.823. The text was
   corrected in three places, not the figure.
3. **Discussion, Conclusions, Declaration and the abstract were written** (1,178 / 244 / 143 / 235 words)
   and verified. The abstract arrived with **five unescaped `%`**, which in LaTeX deletes the rest of the
   line; one of them would have removed the entire results paragraph without an error message.
4. **The novelty claim was found to be false and corrected.** A Nigerian literature search had never been
   run. It found Jerumeh (2024) mapping food insecurity across 109 senatorial districts, Omuemu et al.
   (2012) in Egor LGA, Kayode and Alabi (2025) in Akinyele LGA, and Osung (2026) predicting household food
   insecurity **from the same 2024 NDHS module this paper uses**. The claim is now: no estimates for the
   national set of 774 LGAs, and no published interval for the count.
5. **References went from four to twenty**, the new ones dated 2022 or later except BYM2 (2016) and INLA
   (2009), which the paper uses and previously did not cite. Standard in item 7 above.
6. **Five layout faults were removed** (keywords overrun, a file-path sentence 5.4 cm off the page, two
   tables too wide, a path in the theory section), and three of four figures were given the in-text
   cross-references the journal requires.
7. **Length was reviewed**: the poster sets no page limit; two redundant pieces were cut, 29 → 28 pages.

**Still outstanding, and both are user actions:** confirm the Declaration's ethics sentence is true of the
author's institution, and amend the DHS project description to cover a food-insecurity outcome before the
paper is sent anywhere.

**What the session of 2026-11-23 established, in one place.** Everything below was recomputed by the
secretary from artefacts, not taken from an agent's summary. Where a number and its caveat are inseparable,
they are written together so no draft can separate them.

| what | value | where |
|---|---|---|
| count of LGAs above 50%, model | **114.975**, 95% interval **101–130**, sd 7.383 | `count_functional.json` |
| variance split | independent 40.258, pairwise 14.248, ratio 0.354; comparator ratio 0.187 | same |
| **what the marginals alone permit** | `Var(C)` in **[0.0244, 5492.63]**, sd **[0.156, 74.11]**; the model sits **0.99% of the way up** | `theory_counts.R` |
| **what the design can place** | **87 to 231**, width 144, of which **120 is assumption** | `identif_bounds.json` |
| population share in a crisis area | observed 13.72%; identified **10.63% to 24.90%** | same |
| calibration, whole region removed | coverage **0.775**, mean z −0.654, sd 1.648 | `calibration_summary.json` |
| calibration, one area, neighbours kept | coverage **0.940**, mean z −0.052, sd 1.111 | `calibration_lga_cv.json` |
| **calibration at the 120 areas' own exposure** | coverage **0.890**, mean z −0.058, sd 1.178 | `calibration_exact.json` |
| inflation factor for unsampled areas | **k = 1.178**, coverage after widening 0.940, out-of-fold 0.875/1.000/0.925/0.975/0.950 | same |
| area covariates | 3 of 8 could not be interpolated; the 5 that could are **inert — 19 of 20 coefficient intervals contain zero** | `calibration_cov_summary.json` |

**The manuscript as it stands.** Builds with `pdflatex`, three passes, **28 pages**, exit 0, no undefined
references, **no LaTeX warnings, zero overfull boxes**. Complete: all seven required sections, the abstract
and the references. Length was reviewed on 2026-11-24 against the call-for-papers poster, which **states no
page limit**; two redundant pieces were removed (one list, one table) and a third proposed cut was refused
because the proposition it would have removed is what the threshold table rests on.

| file | content | words |
|---|---|---|
| `docs/manuscript/main.tex` | preamble, title, author block, abstract placeholder, MSC codes, section includes | — |
| `docs/manuscript/introduction.tex` | done, verified | ~1,258 |
| `docs/manuscript/methods.tex` | done; includes `docs/theory.tex` before Computation | ~2,112 |
| `docs/theory.tex` | four propositions, lemmas, proofs, numerical table, attribution | ~2,428 |
| `docs/manuscript/results.tex` | done; two tables, four figures | ~2,100 |
| `docs/manuscript/discussion.tex` | **done 2026-11-24** (T29); ends on the unweighted likelihood | 1,178 |
| `docs/manuscript/conclusions.tex` | **done 2026-11-24** (T30) | 244 |
| `docs/manuscript/declaration.tex` | **done 2026-11-24** (T30) | 143 |
| `docs/manuscript/abstract.tex` | **done 2026-11-24** (T31); input by `main.tex` inside the abstract environment | 235 |
| `paper.pdf` | the built copy at the current state, committed so the submitted artefact is the one in the repo | 28 pp |
| `docs/manuscript/figures/*.pdf` | four vector figures from `scripts/make_figures.R`, **inspected and repaired 2026-11-24** | — |

**The claim, exactly as it may be written, and nothing stronger — REVISED 2026-11-24.**
> We found no estimates for the national set of 774 local government areas, and no published interval
> for the count of areas above a threshold.

**Why it changed, and this is the most important correction of the project.** The previous wording —
"we found no published estimates of household food insecurity at local-government level for Nigeria" —
was **false**, and it survived in the Introduction and Discussion for a day. A literature search had
never been run on the Nigerian application; the novelty position was built from four international
method papers. The search, run on 2026-11-24 while verifying citations, found:

- **Omuemu, Otasowie and Onyiriuka (2012)**, Egor LGA, Edo State: 61.8% of 416 households.
- **Kayode and Alabi (2025)**, Akinyele LGA, Oyo State: prevalence and correlates among women.
- **Jerumeh (2024)**, *GeoJournal* 89(4), Article 154: maps household food insecurity across the **109
  senatorial districts** from the 2018/19 Nigeria Living Standard Survey, 28 hotspots and 19 coldspots,
  spatial dependence between neighbouring districts, spatial regression for determinants. Paywalled;
  **only its abstract was read**, and the paper says so.

So estimates at local-government level do exist, one area at a time, and one paper maps Nigeria
nationally at a level above the LGA. What does not exist, so far as we can find: estimates for the
**national set** of 774 LGAs, any interval for an area, and any uncertainty statement for a count of
areas above a threshold. Senatorial districts are 109 units and nest above the 774 LGAs.

"First", "novel", "unprecedented" and "no one has" remain forbidden. The closest paper for *method*
(`10.1214/25-aoas2072`) still publishes exceedance probabilities, a 0.7 rule and hotspot counts of
4/1/4, and the Introduction says so before narrowing. The second Brazilian paper
(`10.1093/jssam/smaf002`) is closed access, **unread**, one sentence of acknowledgement, no assertion
about its contents.

**Do this first next session, in this order.**

1. **The four figures — DONE 2026-11-24, and they had four faults.** Recorded so nobody repeats them:
   the vertical axis title of `fig_estimates` was drawn *horizontally* because `par(las = 1)` applies to
   `mtext()` too, so it ran off the left edge and printed as "…nce" — widening the margin did nothing,
   the `las = 0` on that one call is the fix. Row labels in `fig_calibration` and `fig_identified` were
   clipped mid-word and needed wider left margins. **`fig_calibration` printed "fails all three criteria"
   beside the exact-exposure design, which passes the mean check** — the label was keyed off coverage
   alone; it now computes failures from all three criteria, and a `stopifnot` makes the script refuse to
   build if its verdicts disagree with `tab:calibration`. The crisis-line label sat on top of the data and
   was moved. All four were re-inspected as rendered images after repair.
2. **Discussion** — done 2026-11-24 (T29). <s>the interpretation, the limits, and the four things the paper
   does not claim.</s> See `.agent/T29-report.md`.
3. **Conclusions** — **done 2026-11-24** (T30), 244 words: the count as a distinct posterior quantity,
   the 14% independence shortfall, the feasible sd range, the identification statement, the calibration
   result, and the transfer claim with no novelty.
4. **Declaration** — **done 2026-11-24** (T30), 143 words: competing interests, funding (none), ethics,
   data availability with the repository and both licences, acknowledgement. **The author must confirm
   the ethics sentence is true of his own institution**; it is the standard statement for de-identified
   DHS secondary data but the secretary cannot verify it. The DHS project-description amendment is
   still outstanding and is a user action, deliberately not mentioned in the paper.
5. **Abstract last**, ≤ 250 words, single-spaced. **Done 2026-11-24** (T31), 235 words. It carries the
   count, the 101–130 interval with its dependence caveat beside it, the 0.156–74.11 feasible range, the
   87–231 identified count, and the 0.890 coverage figure with the statement that the count interval is
   not what those tests validate. **Trap paid for once:** the draft arrived with five unescaped `%`
   signs, each of which silently comments out the rest of its line — the results paragraph of the abstract
   would have vanished with no error message. Check every `%` and `&` in a new `.tex` file before building.
   The `article` class also sets the abstract in smaller type; the environment is redefined in `main.tex`
   so the abstract is 12 pt, as the poster requires.
6. **References**, APA 7th. **Four entries only**, each verified: Chacón-Montalván et al. (2025);
   Moura, Pereira and Silva (2025); Michal, Schmidt, Freitas and Cruz (2024); MacBride, Davies and Lee (2025).
   The theory section carries no bibliography on purpose — six sources could not be opened, so their results
   are proved in the text instead. **Typed in 2026-11-24 and each entry's metadata re-read from the
   publisher's deposited record (Crossref), not from memory** — the Chacón-Montalván entry has seven
   authors, so initials could not have been guessed safely. The list is set ragged-right: justified, one
   DOI broke across lines as "https:" / "//doi.org". No `\cite` commands exist anywhere in the paper;
   citations are by name in prose.
7. **Formatting check against the poster**: 12 pt, A4, abstract ≤ 250 words, corresponding author first,
   Table/Figure numbering, section order Introduction → Methods → Results → Discussion → Conclusions →
   Declaration → References. Then send to the editor named on the poster.

**Traps, all of them paid for once already.**

- **Cluster counts.** `lga_estimates.csv` has a column named `n_clusters` that duplicates `n_households`
  (identical in all 774 rows). `lga_coverage.csv` carries the **pre-correction** assignment (123 empty LGAs,
  not 120). The only correct source is `cluster_lga_fixed.csv`: 654 LGAs with at least one cluster, 120 with
  none, 1,380 clusters. Three files have now carried a wrong cluster count; do not make it four.
- **Coverage is not "the direct estimate inside the model interval".** That check under-covers by construction.
  Coverage is the share with `|z| ≤ 1.96` on the combined variance. The Methods says so; do not let a draft
  soften it.
- **Never write "coverage declines with exposure".** The three designs between 0.82 and 1.67 exposure give
  0.940, 0.890 and 0.900 — within noise. The supported contrast is single-area interpolation against
  whole-region extrapolation.
- **The count interval never appears without its caveat** in the same paragraph: the marginals permit sd from
  0.156 to 74.11, so 101–130 is a property of the model's dependence structure, not of the data.
- **No area covariates in the primary model.** Every headline number comes from the fit with household
  covariates only. The five area covariates were a separate experiment that found nothing.
- **No citation that has not been opened.** The reference list is four entries and should stay small. Naming a
  classical result in passing is not a citation; asserting a specific paper contains it is.

**References: twenty, and two of them change the argument.** Osung (2026, *PLOS One*) predicts
household-level food insecurity **from the same 2024 NDHS module this paper uses**, with cluster-grouped
out-of-sample validation and open geospatial layers; it is the closest work on our data and the paper
must keep the distinction — household prediction, not area-level prevalence. Villacis, Mayorga and Mishra
(2022, *Food Policy*) tie experience-based food insecurity in Nigeria to agricultural productivity.
Neither was found until 2026-11-24, because the search had never been run. See item 7 above for the
citation standard, and note that Yilema et al. (2022) and Villacis et al. (2022) are cited **title-only**,
no abstract being obtainable.

**The descriptive numbers, all reproducible from `scripts/lga_model.R` and `scripts/extract_fi_state.py`:**

| | |
|---|---|
| National severe food insecurity (`hfs_sev ≥ 0.5`) | 29.10% weighted, 27.74% unweighted |
| States | 4.6% (Niger) to 85.0% (Yobe), median 23.5% |
| LGAs above 50% | **115 of 774** (14.9%), 95% interval 101–130, sd 7.38 — **the interval is model-dependent: given the marginals alone, sd(C) could be anywhere from 0.16 to 74.11** |
| Variance, independent term | 40.26 (sd 6.34) |
| Variance, pairwise term | **14.25**, ratio 0.354 |
| Same ratio with an exchangeable area effect | **0.187** — so about half the pairwise term is geography |
| LGAs decided above / below / undecided | 32 / 509 / **40 in the 0.40–0.60 band** |
| LGAs with no cluster | 120 (15.5%), holding **11.04% of the population** |
| **Count the design cannot place** | **87 to 231** — the 101–130 sits inside it; 120 of the 144-wide interval is assumption |
| Moran's I, severe / moderate-or-severe | 0.204 (p = 0.018) / −0.012 (p = 0.427) |

**Do this first, in this order.**

1. **P6 — identification bounds.** ~~Done 2026-11-23.~~ See P6 below; 87 to 231.
2. **P7b — calibration.** ~~Done.~~ Four designs, all pre-declared, all reported whether they passed or failed.
   See P7b below. **The count interval is still unvalidated** and the paper says so.
3. **P8 — benchmarks.** **Not done and now optional.** Gradient boosting under the same spatial folds
   (`scikit-learn` 1.9 is installed; LightGBM, XGBoost, PyTorch and `mapie` are **not**). Worth doing only if
   time remains after the manuscript is complete: it would turn "our model's intervals under-cover" into "this
   class of method, as usually reported, under-covers", which is a larger claim. It must not delay the draft.
4. **The manuscript.** Introduction, Methods, theory and Results are written. Discussion, Conclusions,
   Declaration, the abstract and the references are not. See the ordered list at the top.

**Commands that build things** (all run from the repo root; all paths are relative):

```
python scripts/build_analysis_households.py     # analysis dataset, prints retention and prevalence
python scripts/extract_fi_state.py              # direct state estimates, both estimands
Rscript scripts/lga_assign.R                    # clusters to LGAs (sf; python has no shapely)
Rscript scripts/lga_dataset.R                   # population denominators, household merge
Rscript scripts/lga_model.R                     # THE RESULT: fit + count functional (~35 min)
Rscript scripts/identif_bounds.R                # identification bounds, 5 s, reads the saved draws
Rscript scripts/theory_counts.R                 # the four propositions checked numerically, 0.3 s
Rscript scripts/lga_covariates.R                # the area covariate surface + its cross-validation
Rscript scripts/calibration_spatial.R           # calibration design 1: whole region removed
Rscript scripts/calibration_lga_cv.R            # calibration design 2: single areas, neighbours kept
Rscript scripts/calibration_matched_exposure.R  # design 3: matched exposure
Rscript scripts/calibration_exact_exposure.R    # design 4: the 120 areas' own exposure
Rscript scripts/calibration_covariates.R        # the covariate refit (finds nothing, by design)
Rscript scripts/make_figures.R                  # the four manuscript figures
Rscript scripts/moran_fi.R                      # Moran's I on the state estimates
python scripts/qa_panel.py                      # legacy: CPI panel checks
```

Build the manuscript from `docs/manuscript/`: copy `main.tex`, the section files and `docs/theory.tex` into
one directory with `figures/`, then `pdflatex main.tex` **twice** (once leaves cross-references undefined).
`pdflatex` lives at `C:\Users\TOSHIBA\AppData\Roaming\TinyTeX\bin\windows\pdflatex.exe`. `siunitx` is **not**
installed in that distribution; do not add it back.

`lga_model.R` takes about 35 minutes: a 60-second fit, then ~14 minutes of draws per model (two models).
Run it detached (`Start-Process`), because a shell background job dies with the session — that happened once.

**Environment.** R 4.5.2 at `C:\Program Files\R\R-4.5.2\bin\Rscript.exe`; INLA 25.10.19 as a Windows
binary (the source build is 26.08.07 and compiles for an hour); `sf`, `spdep`; Python 3.14 with
`pyreadstat`, `pandas`, `numpy`, `sympy`, `pyproj`. Playwright is installed for Python but the MCP browser
is `--headless --browser chrome`, so it cannot show anything to the user.

**Do not repeat these.** Do not use `fies_score >= 6` as the outcome (uncitable). Do not treat `hv225`
blanks as missing — they mean "no toilet", and reading them as missing deleted the poorest quarter of the
sample. Do not reconstruct the BYM2 field from `inla.posterior.sample` — use prediction rows. Do not claim
a new estimator: all four propositions are classical. **Do not use any disability variable anywhere.**

**Waiting on the user.**
- ~~**Look at the four figures.**~~ **Done by the secretary 2026-11-24** — four faults found and repaired;
  they are listed under "Do this first" above. The author may still want a glance at `fig_estimates.pdf`.
- **Amend the DHS project description** to cover a food-insecurity outcome (an edit to the existing
  registration), and send a PDF of the paper to `references@dhsprogram.com` once it is accepted or submitted.
- Decide whether to rewrite history to remove the account email that survives in commit `9dce997`
  (redacted from the working tree in `103dd3a`; force-push was gated, so it needs explicit authorisation).
- The local folder is still `ConferenceMaths`; the repo is `food-insecurity-nigeria`. The scripts are
  path-portable, so the rename is safe whenever.

**Declined, so do not reopen.** Requesting a copy of the closed-access Brazilian paper: the author has said no
one replies. Paper 2 stays unread and the claim is written to survive that.

**Unproven, stated plainly.** The survey design is not in the likelihood (unweighted 27.74% against weighted
29.10%). The count interval has never been validated. Regional extrapolation fails and the paper says so. The
120 unclustered LGAs cannot be scored against truth because none exists for them. LGA assignment relies on
geoBoundaries polygons, not DHS's, and population denominators are 2020 projections from the 2006 census. The
pairwise variance term is 14.2 ± ~1.7 (split-half 13.37 against 15.12 at 20,000 draws). The literature
position rests on one paper read in full, two abstracts, and one paper that could not be obtained.
**The figures have now been inspected once, by the secretary, on screen at 220 dpi — not on paper.**

---

## Status at a glance

| Phase | What it settles | Status | Artefact |
|---|---|---|---|
| P0 | Documentation, decisions, traps | **done** | `AGENTS.md`, this file, `data/derived/covariate_spec.md` |
| P1 | Data access: cluster coordinates + geospatial covariates | **done** | `data/restricted/dhs-2024/ge/` |
| P2 | Analysis dataset | **done — 39,877 households, 100% retention** | `data/derived/analysis_households.csv` |
| P3 | Direct estimates and spatial diagnostics at state level | **done** | `data/derived/fi_state_direct.csv` |
| P4 | Design-aware state-level model (baseline) | **superseded** — measured analytically instead (γ 0.9866) | `AGENTS.md` |
| P5 | Clusters → LGAs, population denominators, LGA model | **done** | `lga_estimates.csv`, `lga_fit_summary.json` |
| P6 | Identification bounds at LGA level | **done 2026-11-23** — count ∈ [87, 231] | `data/derived/identif_bounds.json` |
| P7 | Count functional | **done** — E[C] = 115, ratio 0.354 | `count_functional.json` |
| P7b | Calibration, four designs | **done 2026-11-23 — fails at 0.890** at the exposure that matters | `calibration_exact.json` |
| P7c | Area covariates | **done 2026-11-23 — inert**, 19 of 20 intervals cross zero | `calibration_cov_summary.json` |
| P7d | Theory: sharp bounds, proofs | **done 2026-11-23** | `docs/theory.tex`, `scripts/theory_counts.R` |
| P8 | Benchmarks: gradient boosting, spatial random forest | **optional, not done** | — |
| P9 | Manuscript | **part done** — Intro, Methods, theory, Results, Discussion written; Conclusions, Declaration, abstract, references outstanding | `docs/manuscript/` |
| P10 | Submission compliance: DHS amendment, email to the editor | **CLOSED 2026-12-05 — the NMC call for papers was cancelled.** The paper was sent 2026-11-24 (`nmcmathsprog@gmail.com`, one `m`, after a typo) and never answered; the cancellation explains the silence, not a lost mail. `submission-email.txt` and the two sender scripts are kept as the record only. DHS amendment still outstanding, now a condition of the Food Security submission | — |
| P11 | **The venue: *Food Security* (Springer)** — NMC call cancelled, route dead | **built 2026-12-05, submission-ready; not yet submitted** — `docs/submission-food-security/`, 19 pp + 7 pp SI, 6,770 body words; biography final (107 w) and reviewer list verified, both 2026-12-05. Blocked only on a photograph, one reviewer address, the ethics sentence, and the Zenodo switch | `docs/submission-food-security/` |

---

## Decisions locked

Do not reopen these without a recorded reason.

0. **Venue and register — settled 2026-11-23: theory first.** Target: *Journal of Mathematical Sciences*,
   National Mathematical Centre Abuja, Vol. 8 Issue 1, deadline **30 December 2026**, open access, no fee.
   Submission by email to the editor named on the call-for-papers poster; no portal, no account.
   **The poster's own scope sentences carry this paper**: "*Manuscripts devoted to the theoretical analysis
   of new techniques to practical problems are within the scope of the Journal*" and "*a technical note which
   is a short communication generally dedicated to the analysis or evaluation of an existing methodology*."
   Both describe what we now have — the propositions lead, Nigeria is the demonstration, and the calibration
   study is an evaluation of existing methodology. **Write theory first**: the propositions are the spine, the
   application is the evidence, and the paper is not framed as a case study with a methods appendix.
   **Format contract** (from the poster, authoritative; nothing greppable in an image, so it lives here):
   LaTeX or Word, 12 pt, A4, English; page 1 carries title, authors, affiliations, emails, abstract, subject
   classification, keywords; **the corresponding author is listed first**; abstract **≤ 250 words**,
   single-spaced; body order fixed as Introduction, Methods, Results, Discussion, Conclusions, Declaration,
   References (APA 7th); tables and figures numbered `Table 1`, `Figure 1` and cited in that form.
   Skeleton: `docs/manuscript/main.tex`, which compiles with sections appearing as they are written.
   **Decided 2026-11-23: a FULL PAPER, not a technical note.** Reasoning for citations, which is what the
   author asked for: the citation pool for this work is dominated by the *application* — LGA-level estimates
   for 774 Nigerian areas that development economists, nutrition researchers and Nigerian policy analysts can
   reuse. A technical note's length cap would force cutting exactly that, which is the part most likely to be
   cited. The note route also cannot carry the sharp bounds *and* the calibration protocol without becoming a
   sequence of results with no application. Full paper it is. Reopen only if an editor asks for a shorter
   submission, which is a decision to make on their letter, not now.
   **Title fixed** (for discoverability, since titles drive search hits): *Sharp bounds for the number of
   areas above a threshold, with a spatial cross-validation protocol: severe household food insecurity in
   Nigerian local government areas*. It carries four searchable terms — bounds, threshold, cross-validation,
   Nigeria — and names the outcome. Do not shorten it for elegance; the searches are what bring readers.
   **Author block fixed:** Jerry Bannister Zachary, Abubakar Tafawa Balewa University,
   `jzbannister@atbu.edu.ng`, listed first as the corresponding author.

1. **Outcome.** Severe food insecurity = `hfs_sev >= 0.5`, which in this file is exactly the households
   affirming all eight FIES items. National 29.1%; states 4.6% (Niger) to 85.0% (Yobe).
   *Reason:* the Rasch/probability route is the only citable construct. "Six or more of eight" has no
   source and gives 56.5%, a different quantity.
2. **No disability variable, anywhere.** Not outcome, not covariate, not discussion.
   *Reason:* user decision, 2026-11-22.
3. **Centre of the paper is LGA level, not state.** *Reason:* at ~1,000 households per state the direct
   estimates are already more precise than the between-state spread (γ median 0.9866), so state-level
   small-area estimation is nearly a no-op. See `AGENTS.md`.
4. **The method is not novel, and neither is the exceedance idea (corrected 2026-11-23).** Four published
   papers own the components (Brazilian Amazon AOAS 2025; heavy-tailed SMMR 2024; Beta–Beta Prime JSSAM
   2025; spatial random forest AOAS 2025). The Amazon paper was read in full and **already publishes
   threshold-exceedance probabilities, a 0.7 decision rule and a hotspot count**. What it does not do:
   administrative-area estimates (continuous surface, one municipality), a *prevalence* threshold (its
   threshold is `θ > 0` on a latent scale), any interval for the count, and **any out-of-sample
   validation**. The claim is therefore Nigeria at LGA level plus a validated interval for the count —
   novelty by absence, worded as "we found none". The paper's weight is the sharp bounds (P7d) and the
   calibration protocol (P7b). See `.agent/T20-closest-papers.md`.
5. **Survey design is modelled and disclosed.** Weights are not silently ignored.
6. **Novelty is carried by functionals of the joint posterior, not by the prior or the estimator** (decided
   2026-11-22). Three, in order:
   - **the count of areas above the crisis line**, `C = Σ_s 1{θ_s > c}`, whose variance is
     `Σ P_s(1−P_s) + Σ_{s≠t}(P_st − P_s P_t)` and therefore needs *pairwise* exceedance probabilities.
     No method that reports marginals only — direct estimates, or the published spatial random forest —
     can produce it. This is the paper's signature result.
   - **confidence sets for the partially identified tail** (Imbens–Manski): the Manski bounds are
     themselves estimated, so the honest object is an interval covering the identified set.
   - **the budget allocation index**: the Bayes-optimal choice of K areas is not the K highest posterior
     means, and the difference is a short results subsection.
   Claims about a "new estimator" are forbidden; all four propositions remain classical.
7. **Citation standard, revised 2026-11-24 at the author's instruction.** The original rule was that
   nothing enters the bibliography that has not been opened in full text. Applied honestly, it produced a
   **four-entry list**, because most of what this paper rests on is paywalled or, for the classical bounds,
   not digitised at all. The author judged four too thin and then asked for **at least twenty, with the new
   entries dated 2022 or later**. The list is now **twenty**.
   **The standard, and its limits:** a work may be cited when (a) its metadata is resolved through an
   API, never from memory, and (b) its abstract has been read verbatim, and (c) the sentence citing it
   asserts no more than that abstract states. A **title-only** citation is permitted for exactly two
   things: the bare existence of a named method, and a paper whose title states its own estimand
   (`Yilema et al. 2022` and `Villacis et al. 2022` are cited this way, and both are marked in the
   ledger). Anything unresolved or uncharacterisable does not enter. The bibliography does not grow to
   hit a number: if a candidate cannot support a sentence, it is dropped and the count falls.
   **Two method attributions predate 2022 on purpose** — Riebler et al. (2016) for BYM2 and Rue et al.
   (2009) for INLA, both of which the paper uses and previously cited not at all. A referee would ask
   for them before asking for three more current papers.

## Drafting gate

**No manuscript prose is drafted before the first LGA fit exists.** Every number in a draft must trace to
an artefact in this repo and the command that produced it. The count functional cannot be drafted ahead
of a joint posterior — that is exactly the error this project has made three times and caught three times.

---

## Phases

Each phase has an exit criterion and a rule for failure. A phase that fails is dropped and the paper
rescoped, never rescued by relaxing its own criterion.

### P1 — data access (done, 2026-11-22)

Both files downloaded through a visible Brave window driven by Playwright, then unpacked to
`data/restricted/dhs-2024/ge/`:

| File | Bytes | SHA-256 |
|---|---|---|
| `NGGE8AFL.ZIP` | 137509 | b02e1923b3360e7832de1d1f32ebca31044a4601b751995dc037a61276926741 |
| `NGGC8AFL.ZIP` | 1337762 | f813b71bb9d2ce8c181cc1e24ef777e906842aa66506425b813822a9555c7713 |

Contents: shapefile (`DHSCLUST`, `LATNUM`, `LONGNUM`, `URBAN_RURA`, `ADM1NAME`), the 135-column
covariates CSV, `GPS_Displacement_README.txt` and the covariates data description.

**Join verified:** 1,380 geocoded clusters against 1,380 microdata clusters, **1,380 matched, zero
either side**, and all 176,045 person records carry a cluster with coordinates. Coordinates span
4.33°–13.79° N, which is Nigeria. No missing coordinates.

**How the download actually works, for next time** — this cost an hour to learn:

1. Sign in, then **select a project** (`proj_id`; Curb Cut is 246118). Until a project is selected the
   dataset page serves *no* download links at all, only plain text, which reads like a permission
   refusal and is not one.
2. Open the dataset page **with `?flag=1`**. Without it the file list module can throw
   "Error in custom script module"; with it the list renders.
3. The geographic anchors are `/customcf/legacy/data/download_dataset.cfm?Filename=…&surv_id=609`.

Driver: `scripts/dhs_final.py`, reusing cookies saved at
`%LOCALAPPDATA%\Temp\opencode\dhs_cookies.json`. Both that file and the scratch Brave profile
`…\Temp\opencode\brave-dhs-profile` hold your DHS session and should be deleted once we are done.

### P2 — analysis dataset (done, rebuilt 2026-11-22)

`data/derived/analysis_households.csv` — 39,877 households, **100% retention**, zero missing covariates,
37 states, 1,380 clusters, 688–1,409 households per state.

- Outcome `severe_fi` = `hfs_sev >= 0.5`: weighted 0.2910. Secondary `modsev_ge4`: 0.6900.
- Aggregated to states, it reproduces `data/derived/fi_state_direct.csv` exactly
  (max |difference| 8.3e-17, correlation 1.000000).
- Built by `scripts/build_analysis_households.py`; decisions logged in `data/derived/covariate_mapping.json`.

**The defect it replaced, for the record.** The first build dropped 12,159 households (30%) because
`hv225` (shared toilet) was treated as missing. It is not missing: the question is only asked of
households *with* a facility, so its absence means "no toilet at all", which is unimproved sanitation by
definition. Complete-case deletion therefore removed the poorest quarter of the sample — the classic way
to manufacture a spatial pattern. Rule now: no facility → `improved_sanitation = 0`, never a dropped row.

**Wealth scaling confirmed:** the factor score runs −217,213 to 231,627, so it is stored ×1e5 and divided
back before standardising.

**If a future build reintroduces attrition:** stop. Any exclusion must be reported with the outcome
prevalence in the excluded group.

### P3 — direct estimates and spatial diagnostics (done)

- National 29.10%; state range 4.6%–85.0%, median 23.5%.
- Moran's I on the Rasch severe measure 0.204, permutation p = 0.018 (9,999 draws); on
  moderate-or-severe −0.012, p = 0.427. The structure is in the tail.
- Design effects 1.23–8.12, median 2.88; state standard errors 0.0104–0.0467.
- **Carry forward:** state standard errors feed `ψ_s` in every later model.

### P4 — design-aware state-level baseline

- **Question:** does modelling the design change the state estimates, and does the hierarchical model beat
  the direct estimate at state level?
- **Prediction, recorded in advance:** it will barely move them (γ ≈ 0.987). That is the point — this
  phase exists to *demonstrate* the no-op and justify going to LGA level, not to produce a headline.
- **Exit:** a fitted model with design variables or calibration, compared against direct estimates on the
  pre-declared rule (33 of 37 states inside the direct 95% interval; median credible width narrower). A
  fail verdict is written up as the motivating result.

### P5 — LGA mapping and covariate model (mapping done, model fitted 2026-11-22)

**Cluster→LGA assignment complete.** `scripts/lga_assign.R` → `data/derived/cluster_lga.csv`,
`lga_coverage.csv`, `lga_assignment_qc.json`.

- All 774 LGAs assigned to exactly one parent state by representative point; per-state counts sum to 774.
- All 1,380 clusters fall inside exactly one LGA; none outside all polygons.
- **123 LGAs (15.9%) hold no cluster** — the `1−p` in the identification proposition. 260 hold one,
  357 hold two to four, 34 hold five or more; median 2, max 22.
- 807 clusters (58.5%) lie within the displacement radius of an LGA edge. Nigerian LGAs are only ~27 km
  across, so this is geometry, not a measurement artefact.

**The displacement question is settled by DHS's own README, and it changes the wording.** The file states
displacement is *"restricted so that the points stay within … the admin2 area"*. So DHS guarantees a
cluster stays inside its own LGA. **The uncertainty is therefore not that DHS moved points across
borders — it is that our LGA polygons are not DHS's** (geoBoundaries simplified). Say it that way in the
paper; the naive "displaced coordinates may cross boundaries" sentence would be wrong.

**Two things still to fix before the LGA model is final:**
1. **15 clusters (1.1%) sit in a different state from the one the survey records.** Given the DHS
   guarantee, the survey state is authoritative and our polygon is at fault. Rule to adopt: keep the
   survey's state and reassign the cluster to the nearest LGA *within* that state. Quantify the effect.
2. **`p` must be a population share, not a count share.** 123/774 is an area share; the identified-set
   width `1−p` is about people. Needs LGA population denominators (WorldPop or GRID3 zonal totals), which
   are not yet on disk.

**Both refinements are now done** (`scripts/lga_dataset.R`, `.agent/T9-report.md`): 120 LGAs hold no
cluster (15.5%) but only **11.04% of the population** lives in them, so `p_population = 0.8896` against
`p_count = 0.8450`. **Unclustered LGAs are systematically smaller** — the paper must quote the population
version, because the width is a statement about people. Population source: COD-PS (NBS/UNFPA) 2020
projections; LGA populations sum to 204,909,220, exactly the workbook's state totals.

**LGA model fitted** (`scripts/lga_model.R`, 2026-11-22): household binomial, BYM2 on a queen-contiguity
graph over 774 LGAs (774 nodes, 2,230 edges, one component), IID cluster effect, the ten design columns of
the eight household covariates, no geospatial covariates yet.

- 39,877 households; **fit 40–55 s**, mode status 0, **WAIC 37942.17 identical across runs**.
- Hyperparameters: precision for LGA 0.904, **φ = 0.971** (0.903–0.997), precision for cluster 4.784.
  **At LGA level the between-area variation is almost entirely structured** — the opposite of the
  state-level result, and the first real evidence that going below state was right.
- Unweighted national rate 0.2774 against weighted 0.2910; the 1.4-point gap is a stated limitation.
- INLA labels coefficients `"<name>:1"` in `inla.posterior.sample()$latent`, unlike `summary.fixed`.
  That cost one debugging cycle; `inla.posterior.sample` also requires `control.compute=list(config=TRUE)`.
- **BYM2 stores two latent blocks per area** (`lga:1..774` and `lga:775..1548`), and their combination is
  not a plain sum. Do not reconstruct the field from the draws. The working approach: append 774
  prediction rows (one per LGA at its mean covariate profile, response `NA`, cluster index `NA`) and read
  the linear predictor from `Predictor:<row>` — INLA returns joint draws of it directly. The cluster effect
  is then marginalised by Gauss–Hermite (its sd is ≈ 0.46 on the logit scale, too large to ignore).
- `tcrossprod(Z)` is `Z Zᵀ` (draws × draws); the joint exceedance matrix needs `crossprod(Z)` = `Zᵀ Z`
  (areas × areas). This crashed loudly, but the same slip in a faster path would have produced a
  plausible wrong number.
- **Draw count:** at 6,000 draws the split-half comparison of the pairwise variance gave 14.90 vs 11.09 —
  29% relative difference, i.e. Monte Carlo noise. Raised to 20,000. The pairwise term must be reported
  with its Monte Carlo uncertainty, not as a bare number.

### P6 — identification and missingness (done 2026-11-23)

`.agent/T11-report.md`, `scripts/identif_bounds.R`, `data/derived/identif_bounds.json`,
`data/derived/identif_bounds_lga.csv`. Reads the saved 20,000 × 774 joint prevalence draws, so the spatial
dependence is preserved and the model was not refitted.

- Partition: 654 LGAs hold at least one cluster, **120 hold none**, and the unclustered ones hold 11.04% of
  the population (`p = 0.88963`, re-checked independently).
- **Count of LGAs above 50%.** With the 120 treated as completely unknown, each counts 0 or 1, so the
  identified set is `[C_O, C_O + 120]`. Endpoint-wise across draws: **87 to 231**. The model's 101–130 sits
  inside it; the model's upper end is 101 LGAs below what the design can rule out.
- **Share of people living in a crisis LGA.** Observed-only 13.72%; identified interval **10.63% to 24.90%**.
- **120 of the 144-wide interval is the assumption**, not the data. That sentence is the paper's honest
  statement and belongs in the Discussion.
- The monotonicity variant (`π_U ≥ π_O`) buys only 1.3 points of width and rests on an assumption these
  data cannot test. Recorded in its own key, deliberately not the headline.
- **The name matters.** It is a 95% posterior interval for the sample-analogue identified set, and the JSON
  records `is_imbens_manski_confidence_set: false`. It must never be called an Imbens–Manski confidence
  set: that object buys frequentist coverage under moment inequalities and this construction does not.
- **Conceded before a referee finds it:** `C_O` is computed from BYM2-smoothed prevalences, so the *lower*
  end of the bound is model-based at the end where it is supposed to discipline the model. A direct-estimate
  count is possible as a glance — 97 of 654 observed LGAs above 0.5 on the raw proportions, giving [97, 217],
  which brackets the model answer too — but thresholding a noisy direct estimate is not a valid bound. Say
  the limitation, do not paper over it.

### P7 — decision layer and calibration

- Exceedance probabilities per LGA; the Bayes threshold from P4 of the theory annex with explicit costs;
  expected counts expressed as **shares**, because the household weights in the extract are normalised
  and absolute population is not recoverable from the repo.
- Calibration: spatial cross-validation (leave-states-out), interval coverage, comparison against direct
  estimates.

**Count functional done (2026-11-22)** — `.agent/T10-report.md`, `data/derived/count_functional.json`:

At c = 0.50: **E[C] = 115.0 of 774 LGAs**, 95% interval 101–130, posterior sd **7.38**. Independent term
40.26 (sd 6.34), **pairwise term 14.25 (ratio 0.354)**. A marginal-only method would report sd 6.34 — **14%
too small**. The IID-LGA comparator gives ratio **0.187**, so about half the pairwise term is shared
coefficient uncertainty and half is geography: that attribution is what makes it a result.

Determination: 32 LGAs above 0.50 with probability > 0.95, 509 below, **40 undecided in the 0.40–0.60
band**.

**Caveat to state in the paper:** the pairwise term is 14.2 ± ~1.7. Split-half gave 13.37 vs 15.12, a 12%
relative difference at 20,000 draws. Report the interval, never the point estimate alone.

### P7b — calibration (first test FAILED, 2026-11-23)

`.agent/T12-report.md`, `scripts/calibration_spatial.R`, `data/derived/calibration_summary.json`,
`data/derived/calibration_folds.csv`. Pass rule fixed before any fold was fitted; not revised.

**Leave-one-geopolitical-zone-out, six folds, every LGA predicted once by a model that never saw its zone.**

| check | pass band | value |
|---|---|---|
| mean of z | −0.15 to +0.15 | **−0.654** FAIL |
| sd of z | 0.85 to 1.15 | **1.648** FAIL |
| coverage of \|z\| ≤ 1.96 | 0.90 to 0.98 | **0.775** FAIL |

8 of 37 states inside their interval (expected 35); 0 of 6 zones. Re-checked by the secretary from the
fold file (identical), and the script re-runs and reproduces itself. Not an artefact of the imputed
design variance: the 388 multi-cluster LGAs alone fail worse. The fold split is sound — pooling the direct
estimates reproduces the national unweighted 0.2774.

**The diagnosis matters more than the verdict.** Against the same model fitted on everything, over the 654
LGAs with data: **in sample the correlation with the direct estimates is 0.974** (spread 0.188 vs 0.212);
**out of sample it is 0.195** (spread compressed to 0.110). Every zone is predicted near 0.13–0.28 whatever
the truth: North East direct 0.548 → predicted 0.247; Yobe 0.844 → 0.266. The model smooths the data it
saw; it does not carry an area-level surface into a region it did not.

**What this scopes and what it does not.** The zone test also removes each held-out area's neighbours, which
is not the paper's problem — the 120 unclustered LGAs sit among observed LGAs. The test that matches the
claim (one LGA removed, neighbours retained) had not been run when this was written. Until it is: the paper
may not present 774 LGA estimates as a calibrated map, and the count interval (101–130) is unvalidated.

**Consequence for the manuscript, if the fair test also fails.** The contribution moves decisively to what
is identified (P6) and what the count is worth (P7), with the LGA surface presented as a smoothing whose
per-area precision is demonstrated only where data exist. That is a narrower paper than planned and a
defensible one.

**The fair test PASSED (T13, 2026-11-23).** One LGA removed, neighbours kept, 200 LGAs in five groups of
40, zero within-group adjacency verified by the secretary against a queen graph he rebuilt himself
(2,230 edges; 136 edges among the drawn set; 0 contaminated). Mean z **−0.052**, sd **1.111**, coverage
**0.940** — all three inside the pre-declared bands. Widening every interval by `k = 1.111` gives 0.95, and
the out-of-fold check (k fitted on four groups, coverage measured on the fifth) gives 1.000, 1.000, 0.950,
0.900, 0.925 — mean 0.955, so the correction is not fitted to the data it is judged on.

**The pair is the paper's position:**

| design | asks | mean z | sd z | coverage |
|---|---|---|---|---|
| T12, whole zone removed | map a region never sampled? | −0.654 | 1.648 | 0.775 |
| T13, one LGA removed | place one area among observed neighbours? | −0.052 | 1.111 | 0.940 |

In sample the model correlates 0.975 with the direct estimates; out of sample here 0.768; when a whole zone
was removed 0.195. **Interpolation is calibrated. Extrapolation is not.** Neither number may be quoted
without the other, and the count interval is still unvalidated by either test.

**A brief error of mine, for the record.** T13's brief asserted that `data/derived/neighbours.csv` was the
774-node LGA graph; it is the 37-node **state** graph. The agent noticed and built the LGA graph from the
polygons, which is why the design is clean. A file called `neighbours.csv` is not evidence of which graph
it holds.

### P7c — give the model information that exists where nobody was interviewed

**Diagnosis, stated plainly.** Every predictor in the present fit is measured only in households. An LGA
with no households therefore has *no predictors at all*, and the model falls back to the national average.
That is not a tuning defect; it is the reason the zone-out test collapsed. The DHS geographic file carries
~130 environmental covariates sampled at the 1,380 cluster coordinates — aridity, nightlights, travel time,
rainfall, vegetation, elevation, livestock, malaria. Those are surfaces, not survey responses, so they can
be interpolated to a place with no survey. **None has ever entered a fit.** It is the only information
available offline that exists everywhere.

**Three tickets, in this order, nothing fitted twice.**

1. **T14 (done 2026-11-23) — the covariate surface.** LGA centroids and areas from the ADM2 polygons
   (774, not 1,299 — my brief was wrong); inverse-distance interpolation (k = 3) of eight
   mechanism-chosen covariates plus population density; **5-fold cross-validation over the 1,380
   clusters**. Pre-declared rule applied mechanically. **Result: only the environmental covariates
   survive.** Aridity 0.999, precipitation 0.999 (dropped to aridity at |r| = 0.985), elevation 0.977,
   malaria 0.923, vegetation 0.920. **Nightlights 0.522, travel time 0.614, livestock 0.535 — all dropped
   as un-interpolatable.** Final five: density, aridity, vegetation, elevation, malaria.
   **That is a finding, not a footnote:** the covariates that most plausibly drive food insecurity —
   economic activity, market access, pastoral livelihoods — cannot be recovered at this scale from 1,380
   sample points. What survives is agro-ecology and terrain. The paper says which four dimensions it has
   and which it lacks. The surface is a function with `exclude_cluster_ids`, proved by excluding the North
   East (213 clusters, 118 of 774 LGAs changed, zero inconsistencies), so the next ticket can hold a zone
   out honestly. `n_clusters_in_lga` in that table is stale (123 zeros, pre-correction) and must not be
   used — **third** file with a bad cluster count.
2. **T15 (done 2026-11-23) — refit with the covariates. Improved; does not pass; not a fix.** Same six
   folds, same scoring, same pass rule. Coverage **0.775 → 0.797**, mean z **−0.654 → −0.485**, sd z
   **1.648 → 1.565**. All three still fail. The south is now calibrated (South West mean z +0.006,
   coverage 0.946); the north stays 1.3–1.7 sd low, with North Central over-predicted and North East
   0.27 below truth. The model lands every zone between 0.15 and 0.30 whatever the truth.
   **The deeper finding: 19 of 20 coefficient intervals contain zero.** Once household composition is
   accounted for, aridity, elevation, vegetation, malaria and density carry no measurable signal about
   severe food insecurity at LGA level. The covariates do not fail for being mis-signed — they fail for
   being inert. The north-east's 0.548 is not an agro-ecological phenomenon. That is a result for the
   paper, not a footnote.
   Verified by the secretary: mean z −0.4854, sd 1.5649, coverage 0.7966 recomputed; direct estimates
   identical to T12's, so the comparison is controlled (`Aridity_2020` confirmed from the DHS description,
   p10: index 0 = most arid, 300 = most wet, so higher is wetter and the −0.46 LGA correlation is the
   expected direction).
3. **T16 — calibrated intervals for what survives.** Apply the measured inflation factors and report
   coverage again: `k = 1.111` for interpolation (already validated out of fold, T13) and `k ≈ 1.57` for
   regional extrapolation (from T15's sd of z). The point estimates stay blurry; the intervals must stop
   lying. **Do not — under any framing — add a zone-level random effect and re-run the zone test.** A
   held-out zone's level is unidentified; fitting one would be fitting the answer, and it would produce a
   pass that means nothing.
4. **T16 and T17 — put the calibration on an exposure axis.** The three tests differ in one thing that can be
   measured: **the mean number of a held-out LGA's neighbours that no fit ever sees.** T13 = 0.00,
   the 120 unsampled LGAs = **0.950**, T12 ≈ 5.4. T16 matched only edges *inside* the held-out set and so
   ran at **1.670** — over-exposed by 1.76×, and it failed narrowly (sd z 1.181 against a 1.15 ceiling,
   coverage exactly 0.900), with one group of 40 carrying 8 of the 20 misses. Verified by the secretary,
   including the 0.730 of that exposure that comes from sitting next to the permanent 120. **T17 (running)**
   reuses T16's exact 200 LGAs and regroups them to the 0.950 exposure, so exposure is the only difference.
   Then the paper reports one curve, all four points, and no fifth experiment. If T17 also lands near 0.90,
   that is the answer and the k is ~1.18; the bracket [0.900, 0.940] is not needed and the monotonicity
   assumption disappears.

**Calibration is CLOSED (T17, 2026-11-23).** Measured at the exposure the 120 actually face (0.95 unobserved
neighbours, achieved exactly in all five groups): **coverage 0.890** (178/200), sd z 1.178, mean z −0.058 —
**fails the rule**, by two areas on coverage. T16 and T17 are indistinguishable on spread (1.181 vs 1.178)
at exposures 1.67 and 0.95, so **the failure is already present at 0.95** and T16's bracket [0.900, 0.940]
was too optimistic.

**What the four designs actually say — and it is not a curve.** Recomputed by the secretary on one
definition: T13 at 0.82 exposure gives 0.940, T17 at 0.95 gives 0.890, T16 at 1.67 gives 0.900, T12 at 5.4
gives 0.775. The middle three span 0.89–0.94, which is within binomial noise at n = 200 plus group effects.
**So: coverage for a single unsampled area among sampled neighbours is about 0.89–0.94; remove a whole region
and it collapses to 0.775.** Do not write "coverage declines with exposure" — the evidence does not support
it. Both T16 and T17 have one group of 40 carrying the verdict; that fragility must be in the paper.

**Practical consequences for the manuscript:** quote ≈0.89 (range 0.878–0.900) for the 120; widen unsampled
intervals by **k ≈ 1.18**, validated out of fold (0.875, 1.000, 0.925, 0.975, 0.950); never quote a nominal
95%. The count interval 101–130 remains untested and must be labelled so.

### P7d — the mathematics of the count (done 2026-11-23)

`.agent/T18-theory.md`, `docs/theory.tex` (compiles), `scripts/theory_counts.R` (exit 0, 24 checks).

**Three errors in the secretary's brief were caught by the analyst, all of which would have reached a
referee.**

1. **The pairwise Fréchet route to the lower bound is invalid** for `n ≥ 3` and returns a variance of
   **−4436.63** on our marginals. The sharp lower bound is `f(1−f) = 0.024375` with `f = frac(Σp) = 0.975`,
   attained by the cyclic coupling (verified by 400,000-draw simulation).
2. **P1's if-and-only-if is false.** Signed covariances cancel: a dependent joint with covariances
   `(+0.1, 0, −0.1)` has `Var(C)` exactly equal to the independence value. The statement is one-directional.
3. **P3 needs no monotonicity** — it is the union bound. Monotonicity buys the interpretable sentence that the
   identified set is inside whenever the statistic is central; both estimands satisfy it (slopes exactly 1
   and exactly `p`).

**The result that changes the headline.** Given the 774 marginals and nothing else,
`Var(C) ∈ [0.0244, 5492.63]`, i.e. `sd(C) ∈ [0.156, 74.11]`. The model's 54.509 sits **0.99% of the way up
its own feasible range**. So the marginals do not identify the count's variance, and the reported interval
101–130 is a statement about the model's dependence structure. State that in Results, not Limitations.

**Blocking before submission:** the attribution table cites Fréchet, Hoeffding, Meilijson–Nádas, Dhaene,
Popoviciu, Bhatia–Davis, Manski and Imbens–Manski, and **none was opened**. The project rule applies; each must
be confirmed or the attribution rebuilt.

**The paper this becomes, if the covariates help.** Not "a map of 774 LGAs" but: an area-level surface
whose precision is demonstrated by spatial cross-validation, an identification bound on what the design
cannot settle, and a count with intervals a decision can rest on. If the covariates do **not** help, that
is publishable too — as the negative result plus the calibration protocol the field does not currently
run — and the map is demoted, not defended.

**Do not let this become scope creep.** The deadline is 30 December 2026. If T15 shows no improvement, the
paper proceeds on the P6/P7 spine and drops the covariate chapter to a sentence in Limitations.

### P8 — benchmarks

- Gradient boosting with spatial cross-validation and conformal intervals (scikit-learn 1.9 is installed;
  LightGBM, XGBoost and PyTorch are not).
- The published spatial random forest (AOAS 2025) as the external anchor.
- Any published modelled surface for Nigeria, if one exists for this outcome.
- **Rule:** score at area level, not household level, or the comparison is meaningless.

### P9 — manuscript

- Journal constraints from the poster are in `AGENTS.md`: 12 pt, A4, abstract ≤ 250 words, fixed section
  order, APA 7th.
- No citation enters a draft until its DOI is verified and its abstract opened.

### P10 — submission compliance

- Amend the DHS project description to cover a food-insecurity outcome (edit, not new registration).
- Send a PDF of the publication to references@dhsprogram.com.

---

## Defect register

| Defect | Where it is recorded |
|---|---|
| CPI panel: April 2025 corrupt, Dec 2024 duplicated, base break | `AGENTS.md`, `data/panel/qc_flags.csv` |
| DHS: `hfs_sev` scaled by 1e8; state codes zone-ordered; two estimands | `AGENTS.md` |
| Dataset: wrong outcome, 30% silent attrition | this file, P2 |
| Theory: wrong MSE formula (mine), Kish does not match this design | `AGENTS.md`, `.agent/T5-theory.md` |
| Literature: abstracts only, no full texts read | `.agent/T4-litreview.md` |
| **LGA files: `lga_estimates.csv` `n_clusters` is a duplicate of `n_households`; `lga_coverage.csv` `n_clusters` is the pre-correction assignment (123 zeros, not 120)** | this file, "A debt to settle" above |

## Evidence index

| Finding | Lives in |
|---|---|
| Literature and novelty position | `.agent/T4-litreview.md`, `.agent/T4-report.md` |
| Four propositions, proofs, numeric checks | `.agent/T5-theory.md`, `.agent/T5-verification/` |
| Direct state estimates | `data/derived/fi_state_direct.csv` |
| Covariate definitions | `data/derived/covariate_spec.md` |
| CPI panel build and defects | `.agent/T1-report.md`, `data/panel/qc_flags.csv` |
| Dispatch history | `~/.config/opencode/runtime/ledger.jsonl` |
| Identification bounds, p, count and share | `data/derived/identif_bounds.json`, `.agent/T11-report.md` |

## Unproven

- The "nothing exists for Nigeria" claim rests on abstract-level screening only. The two nearest papers
  must be read in full before the introduction is written.
- **Calibration has still never been checked.** No spatial cross-validation exists, so the 95% intervals
  are a claim about the model, not a demonstrated property. This is now the first thing a referee asks.
- The lower end of the identification bound is model-based (smoothed prevalences), and `π_O` is not
  design-weighted because the fit is unweighted. Both are disclosed, neither is fixed.
- Whether the 120 unclustered LGAs are better or worse off is untestable here — and the whole
  identification exercise rests on assuming nothing about them.
- LGA assignment of displaced coordinates is untested against DHS's own boundaries.
- The covariate reduction in between-area variance has not been measured on our data.
