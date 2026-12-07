# Data

## TEDS-D 2022 (Treatment Episode Data Set: Discharges)

- **Publisher:** Substance Abuse and Mental Health Services Administration (SAMHSA)
- **File:** `tedsd_puf_2022.csv.gz` (public-use file, 1,394,138 discharge records, 76 variables)
- **Codebook:** `TEDS-D-2022-DS0001-info-codebook_v1.pdf`
- **Original source:** SAMHSA Data Archive, TEDS-D 2022 public-use file (<https://www.samhsa.gov/data/>)

The CSV is gzipped because GitHub rejects files over 100 MB (253 MB uncompressed, 26 MB compressed). It is byte-for-byte the file SAMHSA distributes. `analysis/teds_analysis.R` reads the `.gz` directly, or a plain `tedsd_puf_2022.csv` if one is present. To get the CSV:

```sh
gunzip -k data/tedsd_puf_2022.csv.gz
```

### Checksums (SHA-256)

| File | SHA-256 |
| :--- | :------ |
| `tedsd_puf_2022.csv` (uncompressed) | `c254c53fb9ae6fbdce9b2ad3d1f31c246d2386d6093f71160149fd04216518b9` |
| `tedsd_puf_2022.csv.gz` | `700070f78e6c8511db09b24213c532846b9ea108d74d2afdd5fdd30306fb344d` |
| `TEDS-D-2022-DS0001-info-codebook_v1.pdf` | `5fe95c141cbf672a21f63257a87667b3720b6d8e4bd7206aa3d21e9ee9518ce0` |

### Terms

The codebook carries SAMHSA's Public Domain Notice: the material "may be reproduced or copied without permission from SAMHSA. Citation of the source is appreciated. However, this publication may not be reproduced or distributed for a fee." These files are redistributed here unmodified, free of charge, and are not covered by this repository's MIT or CC BY 4.0 licenses.

SAMHSA de-identifies the public-use file (top- and bottom-coding, data swapping). Do not attempt to identify any individual or treatment facility.

### Citation

Substance Abuse and Mental Health Services Administration. (2024). *Treatment Episode Data Set Discharges (TEDS-D) 2022: Public Use File (PUF) Codebook.* Rockville, MD: Center for Behavioral Health Statistics and Quality, Substance Abuse and Mental Health Services Administration.

## Unit of analysis

Each record is a **treatment episode**, not a person. One person can have several episodes in a year. TEDS covers admissions to facilities that report to state agencies; it is not a probability sample of the U.S. population.
