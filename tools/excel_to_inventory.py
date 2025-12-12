import pandas as pd
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

EXCEL_FILE = BASE_DIR / "excel" / "inventory.xlsx"
OUTPUT_FILE = BASE_DIR / "web" / "inventory.js"

df = pd.read_excel(EXCEL_FILE)
print("INGELEZEN EXCEL:")
print(df)
df = df.fillna("")

records = df.to_dict(orient="records")

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write("const inventory = ")
    json.dump(records, f, ensure_ascii=False, indent=2)
    f.write(";")

print(f"inventory.js aangemaakt met {len(records)} items")
