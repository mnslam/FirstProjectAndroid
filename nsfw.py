import json

input_file = "data.json"
output_file = "nsfw_only.json"

# Load full JSON array
with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)

# Filter only dict objects with is_nsfw = true or "true"
nsfw_items = []
for item in data:
    if isinstance(item, dict):
        val = item.get("is_nsfw")
        if val is True or val == "true":
            nsfw_items.append(item)

# Save filtered results
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(nsfw_items, f, ensure_ascii=False, indent=2)

print("Done! Found", len(nsfw_items), "NSFW items.")