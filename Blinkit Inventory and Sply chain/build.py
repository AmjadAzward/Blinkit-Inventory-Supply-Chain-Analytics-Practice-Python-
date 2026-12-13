"""Build a standalone dashboard containing only store and category totals."""
import csv
import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path

base = Path(__file__).resolve().parent


def rows(name):
    with (base / (name + ".csv")).open(encoding="utf-8-sig", newline="") as file:
        yield from csv.DictReader(file)


categories = {r["ProductID"]: r["Category"] for r in rows("Products")}
totals = defaultdict(lambda: [0] * 5)
for order in rows("Orders"):
    metrics = totals[order["StoreID"], categories[order["ProductID"]]]
    metrics[0] += 1
    metrics[1] += int(order["TotalAmount"])
    metrics[2] += datetime.fromisoformat(order["ActualDeliveryTime"]) <= datetime.fromisoformat(order["ExpectedDeliveryTime"])
for item in rows("Inventory"):
    metrics = totals[item["StoreID"], categories[item["ProductID"]]]
    metrics[3] += int(item["StockQuantity"]) <= int(item["ReorderLevel"])
for item in rows("Returns"):
    totals[item["StoreID"], categories[item["ProductID"]]][4] += 1

data = [[store, category, *values] for (store, category), values in sorted(totals.items())]
template = (base / "dashboard.html").read_text()
(base.parent / "index.html").write_text(template.replace("/*DATA*/", json.dumps(data).replace("<", r"\u003c")))
print([sum(column) for column in list(zip(*data))[2:]])
