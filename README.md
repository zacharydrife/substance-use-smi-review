# Substance Use and Serious Mental Illness

A narrative review of substance use, especially cannabis, in schizophrenia spectrum and bipolar disorders, with a descriptive analysis of national treatment discharge data (TEDS-D 2022).

**Status:** draft in progress

## Structure

```text
├── paper.qmd       the review (Quarto; renders to HTML and PDF)
├── references.bib  bibliography
├── analysis/       R code for the TEDS-D analysis
├── data/           data provenance (raw data not committed)
├── results/        figures and tables
├── CITATION.cff    citation metadata
├── LICENSE         MIT (code) + CC BY 4.0 (text)
└── .zenodo.json    archive metadata
```

## Reproduce

Requires R and [Quarto](https://quarto.org). Place the TEDS-D 2022 file in `data/` (see `data/README.md`), then:

```sh
quarto render
```

## License

Code: MIT. Text, figures, and tables: CC BY 4.0. See `LICENSE`.

## Author

Zachary D. Rife · [ORCID 0009-0002-1156-7064](https://orcid.org/0009-0002-1156-7064)
