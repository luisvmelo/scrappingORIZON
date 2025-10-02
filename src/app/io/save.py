import json
import csv
import os
from typing import List, Dict


def save_json(obj, path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


def save_csv(rows: List[Dict], path: str) -> None:
    if not rows:
        return

    os.makedirs(os.path.dirname(path), exist_ok=True)

    all_columns = set()
    for row in rows:
        if isinstance(row, dict):
            all_columns.update(row.keys())

    all_columns = sorted(list(all_columns))

    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=all_columns)
        writer.writeheader()

        for row in rows:
            if isinstance(row, dict):
                writer.writerow(row)
