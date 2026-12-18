
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

drivers = pd.read_csv(DATA_DIR / "drivers.csv")
standings = pd.read_csv(DATA_DIR / "driver_standings.csv")

# Retain available driver portraits
portraits = (
    drivers[["name_acronym", "headshot_url", "session_key"]]
    .dropna(subset=["headshot_url"])
    .sort_values("session_key", ascending=False)
    .drop_duplicates(subset=["name_acronym"])
)

# Match portraits to official driver identifiers
driver_images = standings[
    ["Driver_driverId", "Driver_code"]
].merge(
    portraits,
    left_on="Driver_code",
    right_on="name_acronym",
    how="left"
)

driver_images = driver_images[
    ["Driver_driverId", "headshot_url"]
]

# Supplement missing portraits using external sources
fallback_portraits = {
    "hirakawa": "PASTE_HIRAKAWA_IMAGE_URL",
    "camara": "PASTE_CAMARA_IMAGE_URL"
}

driver_images["headshot_url"] = (
    driver_images["headshot_url"].fillna(
        driver_images["Driver_driverId"].map(
            fallback_portraits
        )
    )
)

# Validate the lookup table
assert driver_images["Driver_driverId"].is_unique

print(f"Total drivers: {len(driver_images)}")
print(f"Available portraits: {driver_images['headshot_url'].notna().sum()}")
print(f"Missing portraits: {driver_images['headshot_url'].isna().sum()}")

print("\nDrivers with missing portraits:")
print(driver_images[driver_images["headshot_url"].isna()])

# Keep separate from the original data pipeline
output_dir = BASE_DIR / "assets"
output_dir.mkdir(exist_ok=True)

driver_images.to_csv(
    output_dir / "driver_images.csv",
    index=False
)

print("\nDriver image lookup successfully created.")
