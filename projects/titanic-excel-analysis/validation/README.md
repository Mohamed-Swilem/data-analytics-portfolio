# Titanic workbook validation

This script reads the supplied workbook without saving it. It recomputes the sample size, survival counts, missing values, and segment-level survival rates. It rejects duplicate passenger IDs and unexpected class/survival codes. It excludes formatted blank rows by requiring a nonempty PassengerId.

Use Python 3.10 or later. From this directory:

```sh
python -m pip install -r requirements.txt
python validate_workbook.py
```

To save the computed results:

```sh
python validate_workbook.py --output validation-results.json
```

[Included results](validation-results.json) were computed from the original workbook. The report does not reproduce passenger names or ticket numbers. Missing age/cabin values are reported, not silently imputed. These are descriptive sample statistics, not causal conclusions.
