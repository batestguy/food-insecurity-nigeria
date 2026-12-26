# ---------------------------------------------------------------------------
# household_coefficients.R -- adjusted odds ratios from the primary model.
#
#   Rscript scripts/household_coefficients.R
#
# Refits the primary BYM2 model of scripts/lga_model.R unchanged (same data, graph,
# priors and formula, without the 774 prediction rows, which carry no likelihood)
# only because that script did not save the fixed effects. The refit is checked
# against the published hyperparameters before anything is written.
# Output: data/derived/household_coefficients.csv
# ---------------------------------------------------------------------------
suppressPackageStartupMessages({library(sf); library(spdep); library(INLA)})
D <- "data/derived/"
hh <- read.csv(paste0(D, "analysis_households_lga.csv"))
g  <- st_make_valid(st_read("data/public/boundaries/geoBoundaries-NGA-ADM2_simplified.geojson", quiet = TRUE))
nb <- poly2nb(g, queen = TRUE); stopifnot(length(nb) == 774, sum(card(nb)) == 4460)
f <- tempfile(); nb2INLA(f, nb); gr <- inla.read.graph(f)
COV <- c("wealth_z","hh_size","urban","head_male","head_age_c","head_age_c2",
         "head_edu_secondary","head_edu_higher","improved_water","improved_sanitation")
d <- data.frame(y = hh$severe_fi, hh[COV], lga = match(hh$lga_id, g$shapeID),
                clu = as.integer(factor(hh$hv001)))
stopifnot(!anyNA(d), nrow(d) == 39877)
form <- as.formula(paste("y ~ 1 +", paste(COV, collapse = " + "),
  "+ f(lga, model='bym2', graph=gr) + f(clu, model='iid')"))
fit <- inla(form, family = "binomial", data = d, control.compute = list(waic = TRUE))
print(fit$summary.hyperpar); cat("WAIC", fit$waic$waic, "\n")
stopifnot(abs(fit$summary.hyperpar[1, 1] - .904) < .03, abs(fit$summary.hyperpar[3, 1] - 4.784) < .15,
          abs(fit$waic$waic - 37942.17) < 5)
b <- fit$summary.fixed
out <- data.frame(term = rownames(b), mean = b$mean, sd = b$sd, OR = exp(b$`0.5quant`),
                  OR_lo = exp(b$`0.025quant`), OR_hi = exp(b$`0.975quant`))
write.csv(out, paste0(D, "household_coefficients.csv"), row.names = FALSE); print(out, digits = 3)
