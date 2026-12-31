# Titanic Passenger & Survival Analysis

**Excel · Supporting**

An Excel workbook containing passenger data, PivotTables, and a dashboard exploring survival, fare, embarkation, cabin type, and age category.

[Back to portfolio](../../README.md) · [Open source artifact](artifacts/Titanic%20Dashboard%20BY%20Mohamed%20Swilam.xlsx)

## Analytical question

How does survival in the supplied passenger sample vary by class, gender, age group, and embarkation?

## What the supplied files show

- The workbook includes Titanic, Pivot Table, and Dashboard sheets.
- The exported survival chart rounds the sample proportions to 38% survived and 62% did not survive.
- A reproducible validation script is included to calculate exact counts and missing-value totals from the supplied workbook.
- Validation of the source workbook confirms 891 passenger records, 342 survivors (38.3838%), 177 missing ages, and 687 missing cabins.
- All 177 rows with missing age currently have the cached Age Category label `Child`. That segment requires correction before interpretation.

## How to inspect

1. Download the `.xlsx` and open it in desktop Excel for the full PivotTable, chart, and slicer experience.
2. Review the `Titanic ` source sheet, `Pivot Table`, and `Dashboard`.
3. See [validation instructions](validation/README.md) for reproducible row counts and missing-value checks.

Static exports: [Titanic Dashboard BY Mohamed Swilam.pdf](artifacts/Titanic%20Dashboard%20BY%20Mohamed%20Swilam.pdf).

<details>
<summary>All exported pages</summary>

![Titanic Dashboard BY Mohamed Swilam, page 1](images/page-01.png)

![Titanic Dashboard BY Mohamed Swilam, page 2](images/page-02.png)

![Titanic Dashboard BY Mohamed Swilam, page 3](images/page-03.png)

![Titanic Dashboard BY Mohamed Swilam, page 4](images/page-04.png)

![Titanic Dashboard BY Mohamed Swilam, page 5](images/page-05.png)

![Titanic Dashboard BY Mohamed Swilam, page 6](images/page-06.png)

</details>

## Interpretation & limitations

- The supplied PDF is split across six pages and clips dashboard elements. Use the workbook as the primary presentation.
- The dataset is a passenger sample, not the complete population on the ship.
- Missing cabin and age values require explicit treatment before comparing segments. Observational differences do not establish causal effects.
- The source age formula checks `Age < 18` first without checking for a blank age. Cached results put all missing ages into `Child`, inflating that group. The validation script exposes this issue while preserving the original workbook.

## Next improvements

- [ ] Fix the dashboard print area and fit it to one landscape page.
- [ ] Handle missing ages as `Unknown` before assigning age groups, then refresh PivotTables and document the transformation rules.
- [ ] Add denominators beside survival percentages for each segment.

## Provenance

The artifact was supplied by Mohamed Swilam. Documentation and report inventories were prepared from that artifact; original source attribution is incomplete unless explicitly identified above. Source files are preserved without modification. Static exports capture one filter state and are not independent recomputations.
