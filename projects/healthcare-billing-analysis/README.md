# Healthcare Billing Analysis

**Power BI · In progress**

A healthcare billing report in development, referencing treatment, medication, room charges, insurance coverage, and out-of-pocket costs.

[Back to portfolio](../../README.md) · [Open source artifact](artifacts/Healthcare%20Dashboard.pbix)

## Analytical question

How do billed costs and insurance coverage vary by department, procedure, diagnosis, and patient location?

## What the supplied files show

- The report references billing, insurance, treatment, medication, room-charge, and out-of-pocket measures.
- Four report sections exist; one is empty and another contains a single year table.

## Report navigation

| Page | Referenced fields / measures | Visual containers |
|---|---:|---:|
| Page 1 | 1 | 1 |
| Page 2 | 13 | 6 |
| Page 3 | 17 | 24 |
| Page 4 | 0 | 0 |

See [report inventory](metadata/report-inventory.json) for exact field references. Counts include decorative objects and do not indicate analytical depth.

## How to inspect

1. Download the `.pbix` file from `artifacts/` and open it in Power BI Desktop on Windows.
2. Inspect the saved report pages and existing filter state.
3. Before refreshing, review **Transform data → Data source settings**. Original source files, databases, and credentials are not bundled separately.
4. Inspect DAX measures and model relationships in Desktop; refresh may need the original environment.

## Interpretation & limitations

- This is a work in progress and is not presented as a completed dashboard.
- No export or source data dictionary was provided. Data provenance and whether patient records are synthetic are unverified.
- The report is an analytics artifact and makes no clinical recommendation.

## Next improvements

- [ ] Remove empty development pages and give finished pages descriptive names.
- [ ] Document data provenance, cost units, and synthetic/de-identified status.
- [ ] Export completed pages and validate the billing reconciliation.

## Provenance

The artifact was supplied by Mohamed Swilam. Documentation and report inventories were prepared from that artifact; original source attribution is incomplete unless explicitly identified above. Source files are preserved without modification. Static exports capture one filter state and are not independent recomputations.
