# Descriptive analysis of TEDS-D 2022 (SAMHSA treatment discharge public-use file).
#
#   Rscript analysis/teds_analysis.R
#
# Reads data/tedsd_puf_2022.csv (or the committed .csv.gz) and writes these tables to results/:
#   table_a_cooccurrence_by_substance.csv  co-occurring mental disorder by primary substance
#   table_b_cannabis_by_diagnosis.csv      marijuana reported at admission by diagnosis group
#   table_c_adjusted_model.csv             logistic model of (b), adjusted for age group and sex,
#                                          plus a sensitivity model without cannabis diagnoses
#   table_d_reference_group.csv            composition of the reference group in (b)
#   sample_sizes.csv                       records used at each step
#
# Variable codes follow the TEDS-D 2022 codebook. Unit of analysis is the
# treatment episode, not the person. Records coded -9 (missing) are excluded
# per analysis, and the exclusion counts are written alongside each table.

suppressPackageStartupMessages(library(data.table))

data_path <- "data/tedsd_puf_2022.csv"
out_dir   <- "results"
cols      <- c("SUB1", "PSYPROB", "DSMCRIT", "MARFLG", "AGE", "GENDER")
dir.create(out_dir, showWarnings = FALSE)

# The repo ships the file gzipped (GitHub caps files at 100 MB). Decompress
# through gzip so fread does not need the R.utils package.
teds <- if (file.exists(data_path)) {
  fread(data_path, select = cols)
} else if (file.exists(paste0(data_path, ".gz"))) {
  fread(cmd = paste("gzip -dc", shQuote(paste0(data_path, ".gz"))), select = cols)
} else {
  stop("Missing ", data_path, "(.gz) (see data/README.md)")
}
n_total <- nrow(teds)

# Wilson score interval for a binomial proportion, returned in percent.
wilson <- function(k, n, z = qnorm(0.975)) {
  p <- k / n
  centre <- (p + z^2 / (2 * n)) / (1 + z^2 / n)
  half   <- z * sqrt(p * (1 - p) / n + z^2 / (4 * n^2)) / (1 + z^2 / n)
  list(pct = 100 * p, lo = 100 * (centre - half), hi = 100 * (centre + half))
}

# ── A: co-occurring mental and substance use disorder, by primary substance ──
substances <- c(`2` = "Alcohol", `3` = "Cocaine/crack", `4` = "Marijuana/hashish",
                `5` = "Heroin", `7` = "Other opiates and synthetics", `10` = "Methamphetamine/speed")

a <- teds[PSYPROB %in% 1:2 & SUB1 %in% as.integer(names(substances)),
          .(k = sum(PSYPROB == 1), n = .N), by = SUB1]
a[, substance := substances[as.character(SUB1)]]
a[, c("pct", "ci_lo", "ci_hi") := wilson(k, n)]
setorder(a, -pct)
fwrite(a[, .(substance, cooccurring = k, n, pct, ci_lo, ci_hi)],
       file.path(out_dir, "table_a_cooccurrence_by_substance.csv"))

# ── B: marijuana reported at admission, by DSM diagnosis group ──────────────
dx <- teds[DSMCRIT != -9]
dx[, group := fcase(DSMCRIT == 16, "Schizophrenia/other psychotic disorders",
                    DSMCRIT == 17, "Bipolar disorders",
                    default = "All other diagnoses")]
b <- dx[, .(k = sum(MARFLG == 1), n = .N), by = group]
b[, c("pct", "ci_lo", "ci_hi") := wilson(k, n)]
b[, ratio_vs_other := pct / b[group == "All other diagnoses", pct]]
b[, group := factor(group, c("Schizophrenia/other psychotic disorders", "Bipolar disorders", "All other diagnoses"))]
setorder(b, group)
fwrite(b[, .(group, marijuana_reported = k, n, pct, ci_lo, ci_hi, ratio_vs_other)],
       file.path(out_dir, "table_b_cannabis_by_diagnosis.csv"))

# ── C: logistic model of (B), adjusted for age group and sex ─────────────────
# Young men both use more cannabis and have higher rates of first-episode
# psychosis, so the crude gap in (B) may partly reflect age and sex.
m <- dx[GENDER %in% 1:2]
m[, `:=`(group = relevel(factor(group), ref = "All other diagnoses"),
         age   = factor(AGE),
         sex   = factor(GENDER, levels = 1:2, labels = c("Male", "Female")),
         y     = as.integer(MARFLG == 1))]

fit_crude <- glm(y ~ group, family = binomial, data = m)
fit_adj   <- glm(y ~ group + age + sex, family = binomial, data = m)

or_table <- function(fit, label) {
  est <- coef(summary(fit))
  rows <- grep("^group", rownames(est))
  b  <- est[rows, "Estimate"]; se <- est[rows, "Std. Error"]
  data.table(model = label, term = sub("^group", "", rownames(est)[rows]),
             odds_ratio = exp(b), ci_lo = exp(b - 1.96 * se), ci_hi = exp(b + 1.96 * se))
}
# Sensitivity: the reference group includes cannabis dependence (7) and
# cannabis abuse (10) diagnoses, which inflate its marijuana rate. Refit
# without them to see how much they pull the odds ratios down.
fit_sens <- glm(y ~ group + age + sex, family = binomial, data = m[!DSMCRIT %in% c(7, 10)])

c_tab <- rbind(or_table(fit_crude, "crude"),
               or_table(fit_adj, "adjusted (age group + sex)"),
               or_table(fit_sens, "adjusted, cannabis diagnoses excluded from reference"))
fwrite(c_tab, file.path(out_dir, "table_c_adjusted_model.csv"))

# ── D: what the reference group in (B) is made of ────────────────────────────
ref <- dx[group == "All other diagnoses"]
ref[, kind := fcase(DSMCRIT %in% c(7, 10), "Cannabis use disorder diagnoses",
                    DSMCRIT <= 13,         "Other substance use diagnoses",
                    default =              "Other mental health diagnoses")]
d_tab <- ref[, .(k = sum(MARFLG == 1), n = .N), by = kind]
d_tab[, c("pct", "ci_lo", "ci_hi") := wilson(k, n)]
d_tab[, share_of_reference := 100 * n / sum(n)]
setorder(d_tab, -n)
fwrite(d_tab[, .(kind, marijuana_reported = k, n, share_of_reference, pct, ci_lo, ci_hi)],
       file.path(out_dir, "table_d_reference_group.csv"))

# ── Exclusions log ───────────────────────────────────────────────────────────
fwrite(data.table(
  step = c("all discharge records",
           "A: valid PSYPROB and one of six primary substances",
           "B: valid DSM diagnosis (DSMCRIT != -9)",
           "C: B with valid sex",
           "C sensitivity: C without cannabis diagnoses (DSMCRIT 7, 10)"),
  n = c(n_total, sum(a$n), nrow(dx), nrow(m), nrow(m[!DSMCRIT %in% c(7, 10)]))
), file.path(out_dir, "sample_sizes.csv"))

cat("Wrote tables to", out_dir, "\n")
print(a[, .(substance, n, pct = round(pct, 1), ci_lo = round(ci_lo, 1), ci_hi = round(ci_hi, 1))])
print(b[, .(group, n, pct = round(pct, 1), ci_lo = round(ci_lo, 1), ci_hi = round(ci_hi, 1), ratio = round(ratio_vs_other, 2))])
print(c_tab[, lapply(.SD, function(x) if (is.numeric(x)) round(x, 2) else x)])
