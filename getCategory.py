import json

categories = set()

with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

for item in data:
    for c in item.get("categories", []):
        categories.add(c)

print("Total unique categories:", len(categories))
print(categories)