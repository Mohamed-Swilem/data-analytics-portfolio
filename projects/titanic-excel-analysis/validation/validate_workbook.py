"""Recompute Titanic sample statistics without modifying the source workbook."""
from pathlib import Path
from collections import Counter, defaultdict
import argparse
import json

import openpyxl


def analyze(path):
    workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        sheet = workbook['Titanic ']
        iterator = sheet.iter_rows(values_only=True)
        headers = next(iterator)
        # Worksheet dimensions include formatted empty rows; require a passenger ID.
        rows = [dict(zip(headers, values)) for values in iterator if values[0] is not None]
        if not rows:
            raise ValueError('No passenger records found')
        identifiers = [r['PassengerId'] for r in rows]
        if len(set(identifiers)) != len(rows):
            raise ValueError('Duplicate PassengerId values found')
        if any(r['Survived'] not in (0, 1) for r in rows):
            raise ValueError('Survived must be 0 or 1 for every included record')
        if any(r['Pclass'] not in (1, 2, 3) for r in rows):
            raise ValueError('Unexpected passenger class')
        outcomes = Counter(r['Survived'] for r in rows)
        groups = {}
        for key in ('Pclass', 'Sex', 'Age Category', 'Embarked'):
            buckets = defaultdict(list)
            for row in rows:
                label = '(missing)' if row[key] is None else str(row[key])
                buckets[label].append(row['Survived'])
            groups[key] = {
                label: {'passengers': len(values), 'survived': sum(values),
                        'survival_rate_percent': round(100 * sum(values) / len(values), 4)}
                for label, values in sorted(buckets.items())
            }
        return {
            'source_workbook': path.name,
            'source_sheet': sheet.title,
            'included_rows_rule': 'PassengerId is not empty; formatted blank rows excluded',
            'passengers': len(rows),
            'unique_passenger_ids': len(set(identifiers)),
            'survived': outcomes[1],
            'did_not_survive': outcomes[0],
            'survival_rate_percent': round(100 * outcomes[1] / len(rows), 4),
            'missing_values': {key: sum(r[key] is None for r in rows)
                               for key in ('Age', 'Cabin', 'Embarked', 'Fare')},
            'age_category_for_missing_age': dict(Counter(
                str(r['Age Category']) for r in rows if r['Age'] is None)),
            'survival_by_segment': groups,
            'scope': 'Supplied passenger sample only; descriptive associations, not causal effects.'
        }
    finally:
        workbook.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workbook', type=Path, default=Path(__file__).resolve().parents[1] / 'artifacts' / 'Titanic Dashboard BY Mohamed Swilam.xlsx')
    parser.add_argument('--output', type=Path, help='Optional JSON output path; source workbook is never changed')
    args = parser.parse_args()
    output = json.dumps(analyze(args.workbook), indent=2)
    if args.output:
        args.output.write_text(output + '\n', encoding='utf-8')
    print(output)
