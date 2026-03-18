import json
from collections import defaultdict

input_file = "data.json"

with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)

category_count = defaultdict(int)

for item in data:
    if not isinstance(item, dict):
        continue

    categories = item.get("categories", [])
    if isinstance(categories, list):
        for c in categories:
            category_count[c] += 1

# Print result
for category, count in category_count.items():
    print(f"{category}: {count}")

print("\nTotal categories:", len(category_count))