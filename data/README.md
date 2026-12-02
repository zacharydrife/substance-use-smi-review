# Data

Raw data is **not committed**: the file is about 250 MB, and SAMHSA distributes it directly.

## TEDS-D 2022 (Treatment Episode Data Set: Discharges)

- **Publisher:** Substance Abuse and Mental Health Services Administration (SAMHSA)
- **File:** `tedsd_puf_2022.csv` (public-use file, 1,394,138 discharge records, 76 variables)
- **Codebook:** `TEDS-D-2022-DS0001-info-codebook_v1.pdf`
- **Download:** SAMHSA Data Archive, TEDS-D 2022 public-use file

To reproduce the analysis, place `tedsd_puf_2022.csv` in this folder.

## Unit of analysis

Each record is a **treatment episode**, not a person. One person can have several episodes in a year. TEDS covers admissions to facilities that report to state agencies; it is not a probability sample of the U.S. population.
