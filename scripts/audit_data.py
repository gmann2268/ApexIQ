from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

for path in sorted(DATA_DIR.glob("*.csv")):

    df = pd.read_csv(path, low_memory=False)

    print("\n" + "=" * 60)
    print(path.name.upper())
    print("=" * 60)

    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"Duplicate rows: {df.duplicated().sum()}")

    print("\nColumn information:")

    audit = pd.DataFrame({
        "Data Type": df.dtypes.astype(str),
        "Missing": df.isna().sum(),
        "Missing %": (
            df.isna().mean() * 100
        ).round(2)
    })

    print(audit.to_string())