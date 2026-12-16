import os

ENTRY = "3am. Third visit tonight. The leftovers have formed a support group, and somehow you are still the main topic. \u2014 your fridge"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
