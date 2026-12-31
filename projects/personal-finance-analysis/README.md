# Personal Finance: Income & Expenses

**Power BI · Supporting**

Income and Expense pages referencing income sources, savings, balance, spending categories, and income targets.

[Back to portfolio](../../README.md) · [Open source artifact](artifacts/Personal%20Finance%20Dashboard.pbix)

## Analytical question

How do income, spending, and available balance evolve across months and categories?

## What the supplied files show

- The Income page references main income, side income, total expenses, savings, available balance, and income target measures.
- The Expense page references housing, transport, personal spending, and unpaid-debt measures.

## Report navigation

| Page | Referenced fields / measures | Visual containers |
|---|---:|---:|
| Income | 13 | 32 |
| Expense | 10 | 7 |

See [report inventory](metadata/report-inventory.json) for exact field references. Counts include decorative objects and do not indicate analytical depth.

## How to inspect

1. Download the `.pbix` file from `artifacts/` and open it in Power BI Desktop on Windows.
2. Inspect the saved report pages and existing filter state.
3. Before refreshing, review **Transform data → Data source settings**. Original source files, databases, and credentials are not bundled separately.
4. Inspect DAX measures and model relationships in Desktop; refresh may need the original environment.

## Interpretation & limitations

- No static export or numeric totals were supplied, so this documentation makes no financial-performance claim.
- Custom visuals may need their original components available in Power BI Desktop.
- Original data provenance, currency, and reporting period are not supplied.

## Next improvements

- [ ] Export both report pages.
- [ ] Define balance, savings, and unpaid debt consistently and reconcile them to the source.

## Provenance

The artifact was supplied by Mohamed Swilam. Documentation and report inventories were prepared from that artifact; original source attribution is incomplete unless explicitly identified above. Source files are preserved without modification. Static exports capture one filter state and are not independent recomputations.
