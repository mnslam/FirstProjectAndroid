from PIL import Image
import os

# ===== CONFIG =====
INPUT_ROOT = "data"
OUTPUT_ROOT = "resized_data"
TARGET_SIZE = (408, 420)
# ==================

for subfolder in ["Male", "Female"]:
    input_dir = os.path.join(INPUT_ROOT, subfolder)
    output_dir = os.path.join(OUTPUT_ROOT, subfolder)

    os.makedirs(output_dir, exist_ok=True)

    for filename in os.listdir(input_dir):
        if filename.lower().endswith((".png", ".jpg", ".jpeg")):
            input_path = os.path.join(input_dir, filename)
            output_path = os.path.join(output_dir, filename)

            with Image.open(input_path) as img:
                resized = img.resize(TARGET_SIZE, Image.LANCZOS)
                resized.save(output_path)

            print(f"Resized {subfolder}: {filename}")

print("All images resized successfully!")