# Nashville Housing Data Cleaning

**SQL Server · T-SQL · Learning project**

T-SQL transformations for dates, property addresses, owner addresses, and SoldAsVacant labels, plus a duplicate-detection query using ROW_NUMBER.

[Back to portfolio](../../README.md) · [Original repository](https://github.com/Mohamed-Swilem/NasHVilleHousing) · [Read SQL](housing.sql)

## Review notes

- The script uses UPDATE and ALTER TABLE statements, so it changes the working table. Run only on a disposable database copy.
- It identifies duplicate rows but does not delete them.
- The script selects SaleDateConverted before adding it; on a fresh table, run the relevant setup first.
- Address splitting assumes a specific delimiter format, and PARSENAME has limits when addresses contain periods.
- The final DROP COLUMN removes SaleDate. Preserve the source data and review each statement before executing.

## Reproduction

The original data is not supplied. Create the expected tables in a local SQL Server sandbox before attempting any query. Review and run statements individually. No results or affected-row counts are asserted. The original script is preserved as an inspectable learning artifact.
