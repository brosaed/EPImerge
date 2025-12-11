import pandas as pd
from pathlib import Path

INPUT_DIR = Path("./input_files")
OUTPUT_FILE = Path("./merged_vaccination_data.xlsx")

INPUT_DIR.mkdir(exist_ok=True)

REQUIRED_COLUMNS = [
    "Vaccination Detail",
    "Schedules",
    "Schedules(Administered)",
    "Partner"
]

all_files = [f for f in INPUT_DIR.glob("*.xlsx")]

if not all_files:
    print("No Excel templates found in input_files/")
    exit()

merged = []

for file in all_files:
    print(f"Reading: {file.name}")
    df = pd.read_excel(file)
    
    # Validate structure
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        print(f"Template error in {file.name}: missing {missing}")
        continue
    
    # Clean names
    df = df[REQUIRED_COLUMNS].copy()
    
    # Clean whitespace & types
    df["Vaccination Detail"] = df["Vaccination Detail"].astype(str).str.strip()
    df["Partner"] = df["Partner"].astype(str).str.strip()
    df["Schedules"] = pd.to_numeric(df["Schedules"], errors="coerce").fillna(0).astype(int)
    df["Schedules(Administered)"] = pd.to_numeric(df["Schedules(Administered)"], errors="coerce").fillna(0).astype(int)
    
    merged.append(df)

# Combine all
final_df = pd.concat(merged, ignore_index=True)

# Calculated % coverage fields
final_df["Coverage %"] = (final_df["Schedules(Administered)"] / final_df["Schedules"]) * 100

# Save
final_df.to_excel(OUTPUT_FILE, index=False)

print("\nMerged file created:")
print(OUTPUT_FILE.resolve())
