# Sales Model Exploration

**Power BI · Supporting**

A second sales-report implementation with Home and Dashboard pages and fields spanning products, territories, statuses, salespeople, and order dates.

[Back to portfolio](../../README.md) · [Open source artifact](artifacts/Sales%20Dashboard.pbix)

## Analytical question

How can a dimensional sales model support category, territory, and salesperson reporting?

## What the supplied files show

- The report references FactSales, DimProducts, DimTerritories, DimStatuses, and DimOrderDates.
- The Dashboard page references order count, order detail count, subtotal, total due, freight, and tax measures.

## Report navigation

| Page | Referenced fields / measures | Visual containers |
|---|---:|---:|
| Home | 0 | 2 |
| Dashboard | 13 | 26 |

See [report inventory](metadata/report-inventory.json) for exact field references. Counts include decorative objects and do not indicate analytical depth.

## How to inspect

1. Download the `.pbix` file from `artifacts/` and open it in Power BI Desktop on Windows.
2. Inspect the saved report pages and existing filter state.
3. Before refreshing, review **Transform data → Data source settings**. Original source files, databases, and credentials are not bundled separately.
4. Inspect DAX measures and model relationships in Desktop; refresh may need the original environment.

## Interpretation & limitations

- No PDF or screenshot was supplied for this implementation. Numeric results and visual rendering have not been verified.
- Model relationships and measure expressions cannot be established from report visual references alone.

## Next improvements

- [ ] Export a readable report preview.
- [ ] Document the distinction between order grain and order-line grain.

## Provenance

The artifact was supplied by Mohamed Swilam. Documentation and report inventories were prepared from that artifact; original source attribution is incomplete unless explicitly identified above. Source files are preserved without modification. Static exports capture one filter state and are not independent recomputations.
