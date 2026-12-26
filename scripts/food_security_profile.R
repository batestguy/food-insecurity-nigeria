# ---------------------------------------------------------------------------
# food_security_profile.R -- who is severely food insecure, and where.
#
#   Rscript scripts/food_security_profile.R
#
# Written for the Food Security resubmission (2026-12-26). It adds no model: it
# summarises (a) the household file with survey weights and (b) the saved joint
# posterior draws, by zone and by state.
#
# Inputs : data/derived/analysis_households.csv, lga_covariates.csv (zone),
#          lga_estimates.csv, lga_posterior_draws.rds, fi_state_direct.csv
# Outputs: data/derived/fs_profile_households.csv   weighted prevalence by group
#          data/derived/fs_profile_zone.csv         LGA counts/people by zone
#          data/derived/fs_profile_state.csv        LGA counts by state
#          data/derived/fs_profile.json             headline values
# ---------------------------------------------------------------------------
suppressPackageStartupMessages({library(survey); library(jsonlite)})
options(survey.lonely.psu = "adjust")
D <- "data/derived/"
hh <- read.csv(paste0(D, "analysis_households.csv"))
cv <- read.csv(paste0(D, "lga_covariates.csv"))[, c("lga_id", "zone", "state_iso")]
es <- read.csv(paste0(D, "lga_estimates.csv"))
stopifnot(nrow(hh) == 39877, nrow(es) == 774, nrow(cv) == 774)
zone_of <- tapply(cv$zone, cv$state_iso, function(z) unique(z))
stopifnot(all(lengths(zone_of) == 1), length(zone_of) == 37)
hh$zone <- unlist(zone_of)[hh$geography]

## ---- (a) households -------------------------------------------------------
hh$w <- hh$hv005 / 1e6
o <- order(hh$wealth_z); cw <- cumsum(hh$w[o]) / sum(hh$w)
hh$wealth5 <- NA_integer_; hh$wealth5[o] <- pmin(5L, floor(cw * 5 - 1e-12) + 1L)
hh$g_wealth <- c("1 poorest fifth","2 second","3 middle","4 fourth","5 richest fifth")[hh$wealth5]
hh$g_res  <- ifelse(hh$urban == 1, "urban", "rural")
hh$g_edu  <- ifelse(hh$head_edu_higher == 1, "3 higher",
             ifelse(hh$head_edu_secondary == 1, "2 secondary", "1 primary or none"))
hh$g_sex  <- ifelse(hh$head_male == 1, "male head", "female head")
hh$g_wat  <- ifelse(hh$improved_water == 1, "improved water", "unimproved water")
hh$g_san  <- ifelse(hh$improved_sanitation == 1, "improved sanitation", "unimproved or shared")
hh$g_size <- cut(hh$hh_size, c(0, 3, 6, Inf), labels = c("1-3", "4-6", "7 or more"))
hh$g_all  <- "all"
hh$stratum <- paste(hh$geography, hh$urban)        # state x residence, the 74 design strata
des <- svydesign(ids = ~hv001, strata = ~stratum, weights = ~w, data = hh, nest = TRUE)
one <- function(v) {
  b <- svyby(~severe_fi, as.formula(paste0("~", v)), des, svyciprop, vartype = "ci", method = "logit")
  n <- table(hh[[v]]); sh <- tapply(hh$w, hh[[v]], sum) / sum(hh$w)
  k <- as.character(b[[1]])
  data.frame(variable = v, group = k, n = as.integer(n[k]), weighted_share = as.numeric(sh[k]),
             prev = b[[2]], lo = b[[3]], hi = b[[4]],
             share_of_severe = as.numeric(sh[k]) * b[[2]] / weighted.mean(hh$severe_fi, hh$w))
}
prof <- do.call(rbind, lapply(c("g_all","zone","g_res","g_wealth","g_edu","g_sex","g_size","g_wat","g_san"), one))
write.csv(prof, paste0(D, "fs_profile_households.csv"), row.names = FALSE)

## ---- (b) areas ------------------------------------------------------------
dr <- readRDS(paste0(D, "lga_posterior_draws.rds"))
stopifnot(identical(dr$lga_id, es$lga_id))
X <- dr$exceed_050 * 1L; TH <- dr$theta
stopifnot(abs(mean(rowSums(X)) - 114.975) < 1e-3)
z <- cv$zone[match(es$lga_id, cv$lga_id)]
pop <- es$lga_population; has <- es$n_clusters > 0
pop0 <- ifelse(is.na(pop), 0, pop)
grp <- function(g) do.call(rbind, lapply(sort(unique(g)), function(k) {
  i <- which(g == k); C <- rowSums(X[, i, drop = FALSE])
  P <- as.vector(X[, i, drop = FALSE] %*% pop0[i]) / sum(pop0[i])
  data.frame(group = k, n_lga = length(i), n_unsampled = sum(!has[i]), E_count = mean(C),
    lo = unname(quantile(C, .025)), hi = unname(quantile(C, .975)), pr_any = mean(C > 0),
    n_P95 = sum(es$P_exceed_050[i] > .95), pop_share_above = mean(P),
    pop_lo = unname(quantile(P, .025)), pop_hi = unname(quantile(P, .975)),
    lga_mean_min = min(es$posterior_mean[i]), lga_mean_max = max(es$posterior_mean[i])) }))
zn <- grp(z); st <- grp(es$state_iso)
sd0 <- read.csv(paste0(D, "fi_state_direct.csv"))
st$state_direct <- sd0$sev_prev_all8[match(st$group, sd0$geography)]
st$zone <- unlist(zone_of)[st$group]
write.csv(zn, paste0(D, "fs_profile_zone.csv"), row.names = FALSE)
write.csv(st, paste0(D, "fs_profile_state.csv"), row.names = FALSE)

below <- st$group[st$state_direct < .5]; inb <- es$state_iso %in% below
Cb <- rowSums(X[, inb]); north <- z %in% c("North East","North West")
Cn <- rowSums(X[, north]); C <- rowSums(X)
q <- function(v) unname(quantile(v, c(.025, .975)))
js <- list(
  generated_by = "scripts/food_security_profile.R", threshold = .5,
  states_at_or_above_half = st$group[st$state_direct >= .5],
  states_below_half = length(below),
  count_in_states_below_half = list(mean = mean(Cb), ci = q(Cb), share_of_total = mean(Cb / C)),
  states_below_half_with_an_lga_P95 = st$group[st$state_direct < .5 & st$n_P95 > 0],
  n_lga_P95_in_states_below_half = sum(es$P_exceed_050[inb] > .95),
  count_north_east_west = list(mean = mean(Cn), ci = q(Cn), share_of_total = mean(Cn / C), share_ci = q(Cn / C)),
  lgas_P95 = es[es$P_exceed_050 > .95, c("lga_name","state_iso","posterior_mean","ci_low","ci_high","P_exceed_050")])
writeLines(toJSON(js, auto_unbox = TRUE, digits = 6, pretty = TRUE), paste0(D, "fs_profile.json"))
print(prof, digits = 3); print(zn, digits = 3); print(st[order(-st$E_count), c(1:8,14,15)], digits = 3)
str(js[1:9])
