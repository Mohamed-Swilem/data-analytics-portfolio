# Patient Operations KPI Prototype

**Power BI · In progress**

A one-page prototype consisting of eight KPI cards for patient and encounter reporting.

[Back to portfolio](../../README.md) · [Open source artifact](artifacts/Patient%20Dashboard.pbix)

## Analytical question

Which patient and encounter KPIs should anchor a future operational dashboard?

## What the supplied files show

- The page references total patients, total encounters, revenue, encounter duration, average age, cost per patient, payer coverage, and mortality rate.
- The supplied layout contains eight card visuals and no segmentation charts.

## Report navigation

| Page | Referenced fields / measures | Visual containers |
|---|---:|---:|
| Page 1 | 8 | 8 |

See [report inventory](metadata/report-inventory.json) for exact field references. Counts include decorative objects and do not indicate analytical depth.

## How to inspect

1. Download the `.pbix` file from `artifacts/` and open it in Power BI Desktop on Windows.
2. Inspect the saved report pages and existing filter state.
3. Before refreshing, review **Transform data → Data source settings**. Original source files, databases, and credentials are not bundled separately.
4. Inspect DAX measures and model relationships in Desktop; refresh may need the original environment.

## Interpretation & limitations

- This is a KPI prototype, not a completed operational or clinical dashboard.
- The metric definitions, source provenance, time period, and numeric results were not supplied.
- Mortality rate needs a defined population and observation window and must not be treated as risk-adjusted quality of care.

## Next improvements

- [ ] Define the grain, period, numerator, and denominator of every KPI.
- [ ] Add trends and relevant operational segmentation.
- [ ] Verify that records are suitable for public distribution and export a preview.

## Provenance

The artifact was supplied by Mohamed Swilam. Documentation and report inventories were prepared from that artifact; original source attribution is incomplete unless explicitly identified above. Source files are preserved without modification. Static exports capture one filter state and are not independent recomputations.
