<a id="top"></a>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" alt="Substance Use and Serious Mental Illness: a narrative review with descriptive analysis of treatment discharge data" width="100%">
</picture>

<br/><br/>

[![Status](https://img.shields.io/badge/status-draft-a855f7?style=flat-square)](#)
[![Quarto](https://img.shields.io/badge/Quarto-paper.qmd-0891b2?style=flat-square&logo=quarto&logoColor=white)](paper.qmd)
[![R](https://img.shields.io/badge/R-analysis-0891b2?style=flat-square&logo=r&logoColor=white)](analysis/teds_analysis.R)
[![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-475569?style=flat-square)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0002--1156--7064-A6CE39?style=flat-square&logo=orcid&logoColor=white)](https://orcid.org/0009-0002-1156-7064)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/kpis-dark.svg">
  <img src="assets/kpis-light.svg" alt="1,394,138 discharge episodes analyzed. Marijuana reported in 48.6% of psychotic-disorder episodes vs 26.7% of others. Adjusted odds ratio 2.78 (95% CI 2.48–3.11). About 1 in 4 induced psychoses later diagnosed schizophrenia spectrum (Bramness et al., 2024; Myran et al., 2023; Rognli et al., 2023)." width="100%">
</picture>

<sub>TEDS-D figures: Substance Abuse and Mental Health Services Administration (SAMHSA, 2024b). Registry figure: Bramness et al. (2024); Myran et al. (2023); Rognli et al. (2023).</sub>

<br/><br/>

<a href="#narrative"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/narrative-dark.svg"><img src="assets/nav/narrative-light.svg" alt="Narrative" height="40"></picture></a>
<a href="#assumptions"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/assumptions-dark.svg"><img src="assets/nav/assumptions-light.svg" alt="Assumptions" height="40"></picture></a>
<a href="#collection"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/collection-dark.svg"><img src="assets/nav/collection-light.svg" alt="Collection" height="40"></picture></a>
<a href="#analysis"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/analysis-dark.svg"><img src="assets/nav/analysis-light.svg" alt="Analysis" height="40"></picture></a>
<a href="#findings"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/findings-dark.svg"><img src="assets/nav/findings-light.svg" alt="Findings" height="40"></picture></a>
<a href="#critique"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/critique-dark.svg"><img src="assets/nav/critique-light.svg" alt="Critique" height="40"></picture></a>
<a href="#conclusion"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/conclusion-dark.svg"><img src="assets/nav/conclusion-light.svg" alt="Conclusion" height="40"></picture></a>
<a href="#references"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/references-dark.svg"><img src="assets/nav/references-light.svg" alt="References" height="40"></picture></a>

</div>

<br/>

> [!NOTE]
> This page is a summary of [`paper.qmd`](paper.qmd), the full working paper. Every TEDS-D number in the charts is read from [`results/`](results/) by [`assets/build.py`](assets/build.py). The literature figures are copied from the paper, where each was checked against its source.

## Narrative

**The question.** Substance-induced psychosis is one of the few psychiatric diagnoses defined by what is presumed to cause it. A clinician who makes that diagnosis is betting that the psychosis belongs to the drug and will go when the drug goes. This project asks how often that bet is wrong, and what cannabis has to do with it.

**What the literature says.** Large registry studies from Canada and Norway followed thousands of people after a first induced psychosis (Myran et al., 2023; Rognli et al., 2023). Roughly one in four were later diagnosed with a schizophrenia spectrum disorder, and cannabis carried the highest risk of any substance (Bramness et al., 2024; Myran et al., 2023; Rognli et al., 2023). Case-control and registry work adds a dose gradient: daily and high-potency use is associated with more psychosis, most strongly in young men (Di Forti et al., 2019; Hjorthøj et al., 2023).

**What the data adds.** U.S. treatment discharge data (TEDS-D 2022, 1.39 million episodes; SAMHSA, 2024b) give a second view. Starting from the **substance**, cannabis is unremarkable: about half of episodes carry a co-occurring mental disorder whatever the primary drug. Starting from the **diagnosis**, the picture flips. Marijuana was reported in 48.6% of episodes with a psychotic disorder and 41.1% with bipolar disorder, against 26.7% of everyone else. The gap held after adjusting for age and sex, and widened when cannabis use disorder diagnoses were taken out of the comparison group.

**The takeaway.** The evidence is consistent and observational. It shows that cannabis and psychotic disorders travel together, and that an induced psychosis is often the first sign of something lasting. It does not show that cannabis causes either. Clinically, an induced psychosis should open a period of follow-up, not close the case.

<details>
<summary><b>Research questions</b> &nbsp;<code>3 aims</code></summary>
<br/>

| # | Question | Answered by |
| :- | :------- | :---------- |
| 1 | How often is substance-induced psychosis followed by schizophrenia spectrum or bipolar disorder, and does cannabis carry extra risk? | Literature review |
| 2 | How do cannabis use and co-occurring mental disorders appear in national treatment discharge data? | TEDS-D 2022 analysis |
| 3 | How strong is the evidence, and what can association studies say about cause? | Critique |

This is a descriptive study. No hypotheses were registered in advance, and no causal test is attempted.

</details>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Assumptions

Each assumption below is something the analysis needs to be true. The last column says what happens to the results if it is not.

| | Assumption | If it fails |
| :- | :--------- | :---------- |
| **Data** | `DSMCRIT` records the diagnosis accurately, and one diagnosis per episode is enough to identify the SMI groups | Most people with SMI are probably recorded under their substance use diagnosis instead, so the SMI groups are small (1,264 and 1,476 episodes) and may not be typical |
| | `MARFLG` captures marijuana use reported at admission | It records whether use was reported, not how much, how potent, or when it started |
| | Records coded missing (`-9`) are missing at random | 20.2% of episodes have no usable diagnosis. If missingness varies by state or program, the remaining records are skewed |
| **Analytic** | Episodes are independent observations | One person can have several episodes in a year. Confidence intervals are too narrow, and frequent users of treatment count more |
| | Age group and sex are the main confounders worth adjusting for | Other substances, housing, and criminal justice referral were not modeled and could explain part of the gap |
| | The reference group ("all other diagnoses") is a fair comparison | It contains cannabis use disorder diagnoses, which pull its marijuana rate up. A sensitivity model removes them |
| **Interpretive** | TEDS-D describes publicly funded treatment, not the U.S. population | Results apply to people in that system. The confidence intervals describe uncertainty within the dataset, not about the nation |
| | Attributable fractions quoted from the literature assume causality | They are upper bounds under that assumption, not counts of cases caused by cannabis |

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Collection

Two kinds of evidence were gathered: published studies, and one national administrative dataset.

**Literature.** Narrative review, single author. Sources were chosen to answer the three research questions.

- Diagnostic framework from the DSM-5-TR (American Psychiatric Association, 2022) and its companion texts (First, 2024; Lewis-Fernández et al., 2016; Nau & Warm, 2014)
- Primary studies: peer-reviewed, published 2019 or later, with large population, registry, or multisite samples
- Two reviews for context
- Every DOI was resolved, and figures were checked against the original abstract or full text where available

**Data.** [TEDS-D 2022](data/README.md), SAMHSA's public-use file of discharges from state-licensed or certified substance use treatment centers that receive public funding: 1,394,138 records and 76 variables (Substance Abuse and Mental Health Services Administration [SAMHSA], 2024b; codebook: SAMHSA, 2024a). The file and its codebook are included in [`data/`](data/), gzipped to fit GitHub's size limit, with SHA-256 checksums.

| Variable | What it records | Role |
| :------- | :-------------- | :--- |
| `SUB1` | Primary substance at admission | Grouping (analysis A) |
| `PSYPROB` | Co-occurring mental and substance use disorder (yes/no) | Outcome (analysis A) |
| `DSMCRIT` | One DSM/ICD diagnosis in 19 categories | Grouping (analyses B, C) |
| `MARFLG` | Marijuana reported as primary, secondary, or tertiary substance | Outcome (analyses B, C) |
| `AGE`, `GENDER` | Age group, sex | Adjustment (analysis C) |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sample-flow-dark.svg">
  <img src="assets/sample-flow-light.svg" alt="Records used per analysis: all records 1,394,138; analysis A 967,718; analysis B 1,112,486; analysis C 1,111,905; sensitivity 1,033,809." width="100%">
</picture>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Analysis

Three analyses, each building on the last.

| Step | Question | Method | n |
| :--- | :------- | :----- | --: |
| **A** | Does co-occurring mental disorder differ by primary substance? | Proportion per substance, Wilson 95% CI | 967,718 |
| **B** | Is marijuana reported more often with a psychotic or bipolar diagnosis? | Proportion per diagnosis group, Wilson 95% CI, ratio to reference | 1,112,486 |
| **C** | Does the gap in B survive age and sex? | Logistic regression: crude, then adjusted for age group + sex. Odds ratios with Wald 95% CI | 1,111,905 |
| **C′** | Is the reference group hiding a bigger gap? | Model C refit without cannabis use disorder diagnoses (`DSMCRIT` 7, 10) | 1,033,809 |

```mermaid
flowchart LR
    raw[("TEDS-D 2022<br/>public-use file")] --> r["analysis/<br/>teds_analysis.R"]
    r --> csv["results/*.csv"]
    csv --> paper["paper.qmd<br/>HTML + PDF"]
    csv --> build["assets/build.py"]
    build --> readme["README charts"]
```

The paper reads its tables straight from `results/` and stops rendering if the numbers typed into the abstract no longer match them.

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Findings

### Evidence from the literature

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/literature-dark.svg">
  <img src="assets/literature-light.svg" alt="Ontario, 3 years: general population 0.1%, substance-induced psychosis 18.5%, cannabis-induced 26.0% later diagnosed schizophrenia spectrum. Norway, 6 years: 27.6% to schizophrenia spectrum, 4.5% to bipolar disorder." width="100%">
</picture>

<sub>Sources: Myran et al. (2023), Ontario; Rognli et al. (2023), Norway.</sub>

<details>
<summary><b>Summary of primary studies</b> &nbsp;<code>5 studies</code></summary>
<br/>

| Study | Design | Sample | Key finding |
| :---- | :----- | :----- | :---------- |
| Myran et al., 2023 · [JAMA Psychiatry](https://doi.org/10.1001/jamapsychiatry.2023.3582) | Ontario population cohort, 2008–2022 | 9.8M; 13,784 with induced psychosis | 18.5% to schizophrenia spectrum within 3 years (cannabis 26.0%) vs 0.1% of the general population |
| Rognli et al., 2023 · [Am J Psychiatry](https://doi.org/10.1176/appi.ajp.22010076) | Norway national registry, 2010–2015 | 3,187 with induced psychosis | 6-year transition 27.6% to schizophrenia spectrum, 4.5% to bipolar |
| Di Forti et al., 2019 · [Lancet Psychiatry](https://doi.org/10.1016/S2215-0366(19)30048-3) | Case-control, 11 sites | 901 cases, 1,237 controls | Daily high-potency use: adjusted OR 4.8 (95% CI 2.5–6.3) |
| Hjorthøj et al., 2023 · [Psychol Med](https://doi.org/10.1017/S0033291723000880) | Denmark registry cohort, 1972–2021 | 6.9M | Share of schizophrenia attributable to CUD: 15% males, ~4% females (2021), assuming causality |
| Trotta et al., 2025 · [Psychol Med](https://doi.org/10.1017/S0033291725101190) | Cross-sectional survey | 4,736 adults | Trauma drives paranoia; cannabis adds a small indirect effect and amplifies some trauma types |

</details>

### Finding 1: starting from the substance, cannabis does not stand out

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig-substance-dark.svg">
  <img src="assets/fig-substance-light.svg" alt="Co-occurring mental disorder by primary substance: cocaine 60.6%, heroin 52.2%, alcohol 50.9%, methamphetamine 49.4%, marijuana 49.2%, other opiates 48.9%." width="100%">
</picture>

About half of all episodes carry a co-occurring mental disorder, whatever the primary drug. Marijuana sits near the bottom of the range.

### Finding 2: starting from the diagnosis, cannabis is far more common

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig-cannabis-dark.svg">
  <img src="assets/fig-cannabis-light.svg" alt="Marijuana reported at admission: psychotic disorders 48.6% (95% CI 45.8–51.3), bipolar disorders 41.1% (95% CI 38.6–43.6), all other diagnoses 26.7%." width="100%">
</picture>

Marijuana was reported in nearly half of psychotic-disorder episodes, 1.82 times the rate among everyone else.

### Finding 3: the gap survives adjustment and widens in the sensitivity model

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig-odds-dark.svg">
  <img src="assets/fig-odds-light.svg" alt="Odds ratios for marijuana reported. Crude: psychotic 2.60, bipolar 1.92. Adjusted for age and sex: psychotic 2.78, bipolar 2.05. Cannabis diagnoses removed from reference: psychotic 3.27, bipolar 2.44." width="100%">
</picture>

Adjusting for age group and sex made both associations slightly stronger, not weaker. Removing cannabis use disorder diagnoses from the comparison group raised the odds ratios to 3.27 and 2.44.

<details>
<summary><b>Data tables</b> &nbsp;<code>results/</code></summary>
<br/>

**A · Co-occurring disorder by primary substance**

| Primary substance | Episodes | Co-occurring, % | 95% CI |
| :---------------- | -------: | --------------: | -----: |
| Cocaine/crack | 64,463 | 60.6 | 60.2–61.0 |
| Heroin | 193,127 | 52.2 | 51.9–52.4 |
| Alcohol | 339,984 | 50.9 | 50.7–51.1 |
| Methamphetamine/speed | 150,171 | 49.4 | 49.2–49.7 |
| Marijuana/hashish | 99,816 | 49.2 | 48.9–49.6 |
| Other opiates and synthetics | 120,157 | 48.9 | 48.7–49.2 |

**B · Marijuana reported, by diagnosis group**

| Diagnosis group | Episodes | Marijuana, % | 95% CI | Ratio to reference |
| :-------------- | -------: | -----------: | -----: | -----------------: |
| Schizophrenia/other psychotic | 1,264 | 48.6 | 45.8–51.3 | 1.82 |
| Bipolar | 1,476 | 41.1 | 38.6–43.6 | 1.54 |
| All other diagnoses | 1,109,746 | 26.7 | 26.6–26.7 | 1.00 |

**C · Odds ratios, vs all other diagnoses**

| Model | Psychotic disorders | Bipolar disorders |
| :---- | :------------------ | :---------------- |
| Crude | 2.60 (2.33–2.90) | 1.92 (1.73–2.13) |
| Adjusted (age group + sex) | 2.78 (2.48–3.11) | 2.05 (1.84–2.28) |
| Adjusted, cannabis dx removed | 3.27 (2.92–3.65) | 2.44 (2.19–2.71) |

**D · What the reference group is made of**

| Subgroup | Share of reference | Marijuana, % |
| :------- | -----------------: | -----------: |
| Other substance use diagnoses | 79.7% | 21.0 |
| Other mental health diagnoses | 13.2% | 32.4 |
| Cannabis use disorder diagnoses | 7.0% | 80.1 |

</details>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Critique

Every study here is observational. Each shows an association, and three other explanations could produce the same pattern without cannabis causing anything.

| Explanation | What it means | Can this evidence rule it out? |
| :---------- | :------------ | :----------------------------- |
| **Reverse causation** | Early, unrecognized psychotic symptoms lead people to use cannabis | No. Registries date the diagnosis, not the first symptom |
| **Shared vulnerability** | The same underlying risk raises both heavy cannabis use and psychosis | No. The vulnerability is largely unmeasured, so adjustment cannot remove it |
| **Exposure measurement** | Studies measure different things: estimated potency, recorded CUD, self-reported THC units | Partly. Effect sizes are comparable only loosely across studies |

<details>
<summary><b>Further caveats</b> &nbsp;<code>3 items</code></summary>
<br/>

- **Attributable fractions** (12.2% of first-episode psychosis across EU-GEI sites, Di Forti et al., 2019; one fifth of schizophrenia among young Danish men, Hjorthøj et al., 2023) assume causality, as both study teams state. Treat them as upper bounds, most useful for comparing places and time periods.
- **Bipolar disorder** has thinner evidence. Only one primary study reports bipolar outcomes (Rognli et al., 2023), and its transition rate (4.5%) is one sixth of the schizophrenia spectrum rate. Claims about cannabis and bipolar disorder should be weaker than claims about psychosis.
- **The `PSYPROB` flag is blunt.** It lumps anxiety and depression with schizophrenia in a single yes/no item. That likely explains why cannabis does not stand out in Finding 1.

</details>

<details>
<summary><b>Limitations of this review</b></summary>
<br/>

Narrative, not systematic: one author, no registered protocol, no reproducible search string, no formal risk-of-bias assessment. Selection may favor prominent, large, and recent studies. The substance-specific transition rates attributed to Rognli et al. come from the full text and were not re-checked for this version. The TEDS-D analysis is descriptive. It is not designed to test whether cannabis causes serious mental illness.

</details>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Conclusion

1. **An induced psychosis is often the start of something lasting.** About one in four people later receive a schizophrenia spectrum diagnosis, and cannabis carries the highest risk of any substance studied (Bramness et al., 2024; Myran et al., 2023; Rognli et al., 2023).
2. **Cannabis and psychotic disorders travel together** in U.S. treatment data. The gap holds after adjusting for age and sex, and both SMI groups report marijuana more often than episodes with other mental health diagnoses (32.4%).
3. **None of this establishes cause**, and the evidence for bipolar disorder is weaker than for psychosis.

> [!IMPORTANT]
> **For practice:** a diagnosis of substance-induced psychosis should start sustained follow-up, not end the episode. Emergency and treatment contacts are a chance for early intervention. Screening for childhood trauma in people who present with paranoia may identify those for whom cannabis carries the most risk.

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## References

APA 7. Generated from [`references.bib`](references.bib) by [`assets/build.py`](assets/build.py) with `pandoc --citeproc`; the same list as the paper. Do not edit by hand.

<!-- references:start -->

American Psychiatric Association. (2022). *Diagnostic and statistical manual of mental disorders* (5th ed., text rev.). <https://doi.org/10.1176/appi.books.9780890425787>

Bramness, J. G., Hjorthøj, C., Niemelä, S., Taipale, H., & Rognli, E. B. (2024). Discussing the concept of substance-induced psychosis (SIP). *Psychological Medicine*, *54*(11), 2852–2856. <https://doi.org/10.1017/S0033291724001442>

Di Forti, M., Quattrone, D., Freeman, T. P., Tripoli, G., Gayer-Anderson, C., Quigley, H., Rodriguez, V., Jongsma, H. E., Ferraro, L., La Cascia, C., La Barbera, D., Tarricone, I., Berardi, D., Szöke, A., Arango, C., Tortelli, A., Velthorst, E., Bernardo, M., Del-Ben, C. M., … EU-GEI WP2 Group. (2019). The contribution of cannabis use to variation in the incidence of psychotic disorder across Europe (EU-GEI): A multicentre case-control study. *The Lancet Psychiatry*, *6*(5), 427–436. <https://doi.org/10.1016/S2215-0366(19)30048-3>

Fiorentini, A., Cantù, F., Crisanti, C., Cereda, G., Oldani, L., & Brambilla, P. (2021). Substance-induced psychoses: An updated literature review. *Frontiers in Psychiatry*, *12*, 694863. <https://doi.org/10.3389/fpsyt.2021.694863>

First, M. B. (2024). *DSM-5-TR handbook of differential diagnosis*. American Psychiatric Association Publishing. <https://doi.org/10.1176/appi.books.9781615375363>

Hjorthøj, C., Compton, W., Starzer, M., Nordholm, D., Einstein, E., Erlangsen, A., Nordentoft, M., Volkow, N. D., & Han, B. (2023). Association between cannabis use disorder and schizophrenia stronger in young males than in females. *Psychological Medicine*, *53*(15), 7322–7328. <https://doi.org/10.1017/S0033291723000880>

Lewis-Fernández, R., Aggarwal, N. K., Hinton, L., Hinton, D. E., & Kirmayer, L. J. (Eds.). (2016). *DSM-5 handbook on the Cultural Formulation Interview*. American Psychiatric Publishing. <https://doi.org/10.1176/appi.books.9781615373567>

Myran, D. T., Harrison, L. D., Pugliese, M., Solmi, M., Anderson, K. K., Fiedorowicz, J. G., Perlman, C. M., Webber, C., Finkelstein, Y., & Tanuseputro, P. (2023). Transition to schizophrenia spectrum disorder following emergency department visits due to substance use with and without psychosis. *JAMA Psychiatry*, *80*(11), 1169–1174. <https://doi.org/10.1001/jamapsychiatry.2023.3582>

Nau, M., & Warm, H. (2014). Psychosis and cannabis. In J. W. Barnhill (Ed.), *DSM-5 clinical cases* (pp. 40–42). American Psychiatric Publishing. <https://doi.org/10.1176/appi.books.9781585624836>

Rognli, E. B., Heiberg, I. H., Jacobsen, B. K., Høye, A., & Bramness, J. G. (2023). Transition from substance-induced psychosis to schizophrenia spectrum disorder or bipolar disorder. *American Journal of Psychiatry*, *180*(6), 437–444. <https://doi.org/10.1176/appi.ajp.22010076>

Substance Abuse and Mental Health Services Administration. (2024a). *Treatment Episode Data Set Discharges (TEDS-D) 2022: Public use file (PUF) codebook*. <https://www.samhsa.gov/data/>

Substance Abuse and Mental Health Services Administration. (2024b). *Treatment Episode Data Set—Discharges (TEDS-D), 2022* \[Data set\]. <https://www.samhsa.gov/data/dataset/teds-d-2022-ds0001-teds-d-2022-ds0001>

Substance Abuse and Mental Health Services Administration. (2026). *Key substance use and mental health indicators in the United States: Results from the 2025 National Survey on Drug Use and Health* (HHS Publication No. PEP26-07-010, NSDUH Series H-61). Center for Behavioral Health Statistics and Quality, Substance Abuse and Mental Health Services Administration. <https://www.samhsa.gov/data/report/2025-nsduh-annual-national-report>

Trotta, G., Spinazzola, E., Degen, H., Li, Z., Austin-Zimmerman, I., Leung, B. M., Lang, Y., Rodriguez, V., Aas, M., Sideli, L., Wolff, K., Freeman, T. P., Murray, R. M., Wong, C. C. Y., Alameda, L., & Di Forti, M. (2025). The impact of childhood trauma and cannabis use on paranoia: A structural equation model approach. *Psychological Medicine*, *55*, e220. <https://doi.org/10.1017/S0033291725101190>

<!-- references:end -->

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

---

## Reproduce

Requires R and [Quarto](https://quarto.org). The data is already in `data/` (see [`data/README.md`](data/README.md)), so after cloning:

```sh
Rscript analysis/teds_analysis.R   # writes results/*.csv
quarto render                      # renders the paper to HTML and PDF
python3 assets/build.py            # regenerates the README charts and References list
```

<details>
<summary><b>Repository layout</b></summary>
<br/>

```text
├── paper.qmd       the review (Quarto; renders to HTML and PDF)
├── references.bib  bibliography (every DOI resolved and checked)
├── analysis/       R code for the TEDS-D analysis
├── data/           TEDS-D 2022 file (gzipped), codebook, provenance
├── results/        tables written by the analysis
├── assets/         README charts, generated by build.py (do not hand-edit)
├── CITATION.cff    citation metadata
├── LICENSE         MIT (code) + CC BY 4.0 (text)
└── .zenodo.json    archive metadata
```

</details>

## License

Code: MIT. Text, figures, and tables: CC BY 4.0. See [`LICENSE`](LICENSE). The TEDS-D data and codebook in `data/` are SAMHSA public-domain material, redistributed unmodified; see [`data/README.md`](data/README.md).

## Author

Zachary D. Rife · [ORCID 0009-0002-1156-7064](https://orcid.org/0009-0002-1156-7064)
