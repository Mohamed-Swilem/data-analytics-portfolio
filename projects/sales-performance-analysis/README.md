# Sales Orders & Revenue Analysis

**Power BI · Featured**

An executive overview and monthly detail matrix examining order value, tax, freight, categories, territories, and alternate order dates.

[Back to portfolio](../../README.md) · [Open source artifact](artifacts/Sales2Dashboard.pbix)

![Sales Orders & Revenue Analysis - original report export](images/page-01.png)

## Analytical question

Which product categories and territories dominate order activity, and how does order timing change under order, ship, and due dates?

## What the supplied files show

- The supplied overview displays approximately 31K orders, $110M subtotal, $10M tax, $3M freight, and $123M total due.
- Bikes dominate the displayed category sales chart.
- North America leads the displayed order-count comparison ahead of Europe and Pacific.

## Report navigation

| Page | Referenced fields / measures | Visual containers |
|---|---:|---:|
| Home | 17 | 31 |
| Details | 5 | 2 |

See [report inventory](metadata/report-inventory.json) for exact field references. Counts include decorative objects and do not indicate analytical depth.

## How to inspect

1. Download the `.pbix` file from `artifacts/` and open it in Power BI Desktop on Windows.
2. Inspect the saved report pages and existing filter state.
3. Before refreshing, review **Transform data → Data source settings**. Original source files, databases, and credentials are not bundled separately.
4. Inspect DAX measures and model relationships in Desktop; refresh may need the original environment.

Static exports: [Sales2Dashboard.pdf](artifacts/Sales2Dashboard.pdf).

<details>
<summary>All exported pages</summary>

![Sales2Dashboard, page 1](images/page-01.png)

![Sales2Dashboard, page 2](images/page-02.png)

</details>

## Interpretation & limitations

- Total due includes tax and freight; it should not be labeled net revenue or profit. Figures are rounded in the PDF.
- The detail export displays a First Territory aggregation. That label can conceal multiple territories in a month and needs review before using the table for territory comparisons.
- Order, ship, and due-date series show different date contexts. They do not alone establish on-time delivery performance.
- Source SQL views are referenced by the report, but their definitions and the database are not included.

## Next improvements

- [ ] Replace First Territory with a proper grouped territory dimension in the matrix.
- [ ] Document relationships for each date role and export the relevant DAX.
- [ ] Add a defined delivery KPI only when shipment-level facts support it.

## Provenance

The artifact was supplied by Mohamed Swilam. Documentation and report inventories were prepared from that artifact; original source attribution is incomplete unless explicitly identified above. Source files are preserved without modification. Static exports capture one filter state and are not independent recomputations.
