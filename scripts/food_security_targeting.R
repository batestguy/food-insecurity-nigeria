# ---------------------------------------------------------------------------
# food_security_targeting.R -- what a state-level rule would miss, plus the
# new figures of the Food Security resubmission.
#
#   Rscript scripts/food_security_targeting.R
#
# Inputs : lga_estimates.csv, lga_posterior_draws.rds, fs_profile_state.csv,
#          geoBoundaries ADM1/ADM2 (CC BY 4.0)
# Outputs: data/derived/fs_targeting.json
#          docs/resubmission-food-security/fig_map.pdf, fig_states.pdf, fig_count.pdf
# No model is fitted and nothing is random.
# ---------------------------------------------------------------------------
suppressPackageStartupMessages({library(sf); library(jsonlite)})
D <- "data/derived/"; OUT <- "docs/resubmission-food-security/"; dir.create(OUT, FALSE, TRUE)
es <- read.csv(paste0(D, "lga_estimates.csv")); st <- read.csv(paste0(D, "fs_profile_state.csv"))
dr <- readRDS(paste0(D, "lga_posterior_draws.rds")); stopifnot(identical(dr$lga_id, es$lga_id))
X <- dr$exceed_050 * 1L; pop <- ifelse(is.na(es$lga_population), 0, es$lga_population)
hi <- es$state_iso %in% st$group[st$state_direct >= .5]; has <- es$n_clusters > 0
s <- function(v) c(mean = mean(v), lo = unname(quantile(v, .025)), hi = unname(quantile(v, .975)))
C <- rowSums(X); Ch <- rowSums(X[, hi]); Cl <- rowSums(X[, !hi])
P <- as.vector(X %*% pop); Pl <- as.vector(X[, !hi] %*% pop[!hi])
js <- list(generated_by = "scripts/food_security_targeting.R", rule = "states with weighted direct prevalence >= 0.5",
  states_selected = sort(unique(es$state_iso[hi])), lgas_selected = sum(hi),
  count_all = s(C), crisis_in_selected = s(Ch), crisis_missed = s(Cl),
  undercoverage = s(Cl / C), leakage = s((sum(hi) - Ch) / sum(hi)),
  crisis_missed_sampled_only = s(rowSums(X[, !hi & has])),
  states_below_half_expecting_at_least_one = sum(st$E_count[st$state_direct < .5] >= 1),
  states_below_half_pr_any_over_90 = st$group[st$state_direct < .5 & st$pr_any > .9],
  named_missed_P95 = sum(es$P_exceed_050[!hi] > .95), named_missed_P80 = sum(es$P_exceed_050[!hi] > .80),
  named_missed_P50 = sum(es$P_exceed_050[!hi] > .50),
  people_millions = s(P / 1e6), people_missed_millions = s(Pl / 1e6), pop_total_millions = sum(pop) / 1e6,
  unsurveyed_expected = mean(rowSums(X[, !has])), n_unsurveyed_north = sum(!has & es$state_iso %in% st$group[st$zone %in% c("North East", "North West")]),
  people_share = s(P / sum(pop)), people_missed_share = s(Pl / P))
cf <- read.csv(paste0(D, "calibration_folds.csv")); cf <- cf[!is.na(cf$z), ]; stopifnot(nrow(cf) == 654)
js$whole_zone_holdout <- lapply(split(cf, cf$zone), function(v) list(n = nrow(v), mean_z = mean(v$z),
  coverage = mean(abs(v$z) <= 1.96), mean_predicted = mean(v$model_mean), mean_observed = mean(v$direct_unweighted)))
writeLines(toJSON(js, auto_unbox = TRUE, digits = 6, pretty = TRUE), paste0(D, "fs_targeting.json")); str(js)

## ---- Figure 1: maps -------------------------------------------------------
rd <- function(k) st_make_valid(st_read(sprintf("data/public/boundaries/geoBoundaries-NGA-ADM%d_simplified.geojson", k), quiet = TRUE))
g <- rd(2); a1 <- rd(1); i <- match(g$shapeID, es$lga_id); stopifnot(!anyNA(i)); m <- es[i, ]
pal1 <- c("#FFF7D6","#FED98E","#FE9929","#D95F0E","#7F2704")
pal2 <- c("#F1F4F7","#C6DBEF","#6BAED6","#2171B5","#08306B")
cut1 <- cut(m$posterior_mean, c(0,.1,.2,.35,.5,1), include.lowest = TRUE)
cut2 <- cut(m$P_exceed_050, c(0,.05,.2,.5,.95,1), include.lowest = TRUE)
ctr <- suppressWarnings(st_coordinates(st_point_on_surface(st_geometry(g))))
panel <- function(k, pal, lab, ttl, lt) {
  plot(st_geometry(g), col = pal[as.integer(k)], border = "#9A9A9A", lwd = .15, reset = FALSE)
  plot(st_geometry(a1), border = "#222222", lwd = .7, add = TRUE)
  u <- m$n_clusters == 0; points(ctr[u, 1], ctr[u, 2], pch = 21, cex = .42, bg = "white", col = "black", lwd = .5)
  z <- a1[a1$shapeISO %in% c("NG-YO","NG-BO","NG-TA","NG-KN","NG-ZA","NG-BA","NG-SO","NG-EN","NG-LA"), ]
  q <- suppressWarnings(st_coordinates(st_point_on_surface(st_geometry(z)))); q[z$shapeISO == "NG-LA", ] <- c(3.3, 5.95)
  for (a in seq(0, 2 * pi, length.out = 17)) text(q[, 1] + .05 * cos(a), q[, 2] + .05 * sin(a), z$shapeName, cex = .72, col = "white")
  text(q[, 1], q[, 2], z$shapeName, cex = .72)
  mtext(ttl, 3, line = .1, adj = 0, cex = 1, font = 2)
  legend("bottomright", legend = c(lab, "No household surveyed"), title = lt, title.adj = 0, bty = "n", cex = .8,
         pch = c(rep(22, 5), 21), pt.bg = c(pal, "white"), pt.cex = c(rep(1.7, 5), .8), inset = c(-.02, -.01))
}
pdf(paste0(OUT, "fig_map.pdf"), width = 6.7, height = 3.5, pointsize = 9, useDingbats = FALSE)
par(mfrow = c(1, 2), mar = c(.2, .2, 1.4, .2), xpd = NA)
panel(cut1, pal1, c("under 10%","10-20%","20-35%","35-50%","50% or more"), "(a) Estimated severe food insecurity", "Share of households")
panel(cut2, pal2, c("under 5%","5-20%","20-50%","50-95%","over 95%"), "(b) Probability that over half are affected", "Probability")
dev.off()

## ---- Figure 2: state averages against their own LGAs ----------------------
nm <- setNames(a1$shapeName, a1$shapeISO)
s2 <- st[order(st$state_direct), ]; n <- nrow(s2)
lab <- unname(nm[s2$group]); lab[grepl("Capital|Abuja", lab)] <- "FCT Abuja"; stopifnot(!anyNA(lab))
pdf(paste0(OUT, "fig_states.pdf"), width = 6.3, height = 6.4, pointsize = 9, useDingbats = FALSE)
par(mar = c(3.4, 6.6, .4, .6), mgp = c(2.1, .6, 0), las = 1, xpd = FALSE)
plot(NA, xlim = c(0, 1), ylim = c(.5, n + .5), yaxt = "n", xaxt = "n", ylab = "", yaxs = "i",
     xlab = "Households with severe food insecurity (%)")
axis(1, seq(0, 1, .1), seq(0, 100, 10)); axis(2, seq_len(n), lab, cex.axis = .85, tick = FALSE, line = -.5)
abline(h = seq_len(n), col = "#EEEEEE"); abline(v = .5, lty = 2, col = "#444444")
for (k in seq_len(n)) { v <- es$posterior_mean[es$state_iso == s2$group[k]]
  points(v, rep(k, length(v)), pch = 16, cex = .75, col = ifelse(v > .5, "#D95F0E", "#8FB8D8")) }
points(s2$state_direct, seq_len(n), pch = 23, bg = "black", cex = 1.05)
legend("bottomright", c("State average (survey)", "LGA estimate, half or less", "LGA estimate, over half"),
       pch = c(23, 16, 16), pt.bg = "black", col = c("black", "#8FB8D8", "#D95F0E"), bg = "white", cex = .85, inset = .015)
dev.off()

## ---- Figure 3: the count under three positions about unsurveyed LGAs ------
ib <- s(rowSums(X[, has])); lohi <- rbind(round(ib[2:3]), round(s(C)[2:3]), c(round(ib[2]), round(ib[3]) + sum(!has)))
stopifnot(all(lohi == rbind(c(87, 111), c(101, 130), c(87, 231))))
pdf(paste0(OUT, "fig_count.pdf"), width = 6.3, height = 2.1, pointsize = 9, useDingbats = FALSE)
par(mar = c(3.3, 13.5, .4, .8), mgp = c(2.1, .6, 0), las = 1)
plot(NA, xlim = c(80, 262), ylim = c(.5, 3.5), yaxt = "n", ylab = "", xlab = "LGAs with more than half of households affected")
axis(2, 3:1, c("654 surveyed LGAs only", "All 774: model fills the gaps", "All 774: nothing assumed about\nthe 120 unsurveyed LGAs"), tick = FALSE, line = -.6)
rect(lohi[, 1], 3:1 - .2, lohi[, 2], 3:1 + .2, col = c("#333333", "#2171B5", "#BDBDBD"), border = NA)
text(lohi[, 2] + 2, 3:1, sprintf("%d to %d", lohi[, 1], lohi[, 2]), adj = 0, cex = .95, xpd = NA)
dev.off()
