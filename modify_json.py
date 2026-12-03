import json
import os

# ===== CONFIG =====
FILE_RANGE_START = 1    # file numbers (filenames)
FILE_RANGE_END   = 80

TOTAL_EDITIONS = 80
EDITION_FORMAT = "{current}"
# ==================

TARGET_FOLDER = os.getcwd()
current_edition = 1

for i in range(FILE_RANGE_START, FILE_RANGE_END + 1):
    filename = str(i)              # filename is number (no .json)
    filepath = os.path.join(TARGET_FOLDER, filename)

    if not os.path.isfile(filepath):
        continue

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        continue

    edition_value = EDITION_FORMAT.format(
        current=current_edition,
        total=TOTAL_EDITIONS
    )

    # update name
    if "name" in data:
        base_name = data["name"].split("#")[0].strip()
        data["name"] = f"{base_name} #{edition_value}"

    # update tokenId (optional – file based)
    data["tokenId"] = i

    # update Edition attribute
    if "attributes" in data:
        for attr in data["attributes"]:
            if attr.get("trait_type") == "Edition":
                attr["value"] = edition_value
                break

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    current_edition += 1
