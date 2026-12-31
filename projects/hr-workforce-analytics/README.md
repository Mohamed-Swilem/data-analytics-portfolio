# HR Attrition & Workforce Analytics

**Power BI · Featured**

Employee Overview, Department, and Rating pages covering workforce composition, attrition, compensation, and employee experience.

[Back to portfolio](../../README.md) · [Open source artifact](artifacts/HR%20DashBoard.pbix)

![HR Attrition & Workforce Analytics - original report export](images/page-01.png)

## Analytical question

Which departments and employee segments warrant a closer look at retention and engagement?

## What the supplied files show

- The supplied report displays 1,470 employees, 237 attritions, and a rounded attrition rate of 16%.
- Displayed department attrition rates are Sales 21%, Human Resources 19%, and Technology 14%.
- The Rating page compares self-rating, manager rating, job satisfaction, and environmental satisfaction across employee segments.

## Report navigation

| Page | Referenced fields / measures | Visual containers |
|---|---:|---:|
| Employee  Overview | 27 | 34 |
| Department | 19 | 32 |
| Rating | 24 | 37 |

See [report inventory](metadata/report-inventory.json) for exact field references. Counts include decorative objects and do not indicate analytical depth.

## How to inspect

1. Download the `.pbix` file from `artifacts/` and open it in Power BI Desktop on Windows.
2. Inspect the saved report pages and existing filter state.
3. Before refreshing, review **Transform data → Data source settings**. Original source files, databases, and credentials are not bundled separately.
4. Inspect DAX measures and model relationships in Desktop; refresh may need the original environment.

Static exports: [HR DashBoard Dark.pdf](artifacts/HR%20DashBoard%20Dark.pdf), [HR DashBoard night.pdf](artifacts/HR%20DashBoard%20night.pdf).

<details>
<summary>All exported pages</summary>

![HR DashBoard Dark, page 1](images/page-01.png)

![HR DashBoard Dark, page 2](images/page-02.png)

![HR DashBoard Dark, page 3](images/page-03.png)

![HR DashBoard night, page 1](images/alternate-page-01.png)

![HR DashBoard night, page 2](images/alternate-page-02.png)

![HR DashBoard night, page 3](images/alternate-page-03.png)

</details>

## Interpretation & limitations

- These are descriptive comparisons. The report does not establish that salary, travel, or satisfaction causes attrition.
- Department rates should be compared with department headcount; Human Resources is much smaller than Technology.
- The yearly attrition chart shows fluctuations; describing it as a steady year-over-year increase would be misleading.
- The salary KPI is a sum of the salary field. Currency, pay period, and treatment of inactive employees need a formal definition.

## Next improvements

- [ ] Document the headcount denominator and reporting period for attrition.
- [ ] Clarify active versus historical employee measures.
- [ ] Rename inconsistent measure labels and add a metric glossary.

## Provenance

The artifact was supplied by Mohamed Swilam. Documentation and report inventories were prepared from that artifact; original source attribution is incomplete unless explicitly identified above. Source files are preserved without modification. Static exports capture one filter state and are not independent recomputations.
