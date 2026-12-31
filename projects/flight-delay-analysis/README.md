# Flight Delay & Cancellation Analysis

**Power BI · Featured**

A four-page report exploring flight volume, cancellations, delay components, airport performance, and carrier performance.

[Back to portfolio](../../README.md) · [Open source artifact](artifacts/Delayed%20Flights.pbix)

![Flight Delay & Cancellation Analysis - original report export](images/page-01.png)

## Analytical question

Where are delays concentrated, and how do airports and carriers compare within the supplied flight dataset?

## What the supplied files show

- The exported overview displays approximately 2 million flights, 20 carriers, 303 origin airports, and 304 destination airports.
- Of 633 displayed cancellations, airline operations account for 307, air traffic control for 246, and weather for 80.
- The delay view displays average late-aircraft delay of 25.30 minutes versus average weather delay of 3.70 minutes.

## Report navigation

| Page | Referenced fields / measures | Visual containers |
|---|---:|---:|
| Overview | 10 | 35 |
| Delays | 18 | 30 |
| Airport | 7 | 27 |
| Carrier | 8 | 24 |

See [report inventory](metadata/report-inventory.json) for exact field references. Counts include decorative objects and do not indicate analytical depth.

## How to inspect

1. Download the `.pbix` file from `artifacts/` and open it in Power BI Desktop on Windows.
2. Inspect the saved report pages and existing filter state.
3. Before refreshing, review **Transform data → Data source settings**. Original source files, databases, and credentials are not bundled separately.
4. Inspect DAX measures and model relationships in Desktop; refresh may need the original environment.

Static exports: [Delayed Flights.pdf](artifacts/Delayed%20Flights.pdf).

<details>
<summary>All exported pages</summary>

![Delayed Flights, page 1](images/page-01.png)

![Delayed Flights, page 2](images/page-02.png)

![Delayed Flights, page 3](images/page-03.png)

![Delayed Flights, page 4](images/page-04.png)

</details>

## Interpretation & limitations

- The population and original dataset provenance are not documented in the supplied files. The displayed 0.03% cancellation rate applies to this report context; it is not a national industry benchmark.
- Delay-component averages may exclude blanks or use different eligible records. They should not be added together without reviewing their DAX definitions.
- The monthly and weekday charts are sorted by flight volume in the export. Use calendar order for chronological trend analysis.

## Next improvements

- [ ] Validate the dataset date range and whether delayed flights were preselected.
- [ ] Add sample-size thresholds before ranking low-volume airports or carriers by reliability.
- [ ] Document the original data source and export the model measures for review.

## Provenance

The artifact was supplied by Mohamed Swilam. Documentation and report inventories were prepared from that artifact; original source attribution is incomplete unless explicitly identified above. Source files are preserved without modification. Static exports capture one filter state and are not independent recomputations.
