from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

sessions = pd.read_csv(DATA_DIR / "sessions.csv")
meetings = pd.read_csv(DATA_DIR / "meetings.csv")
issues = pd.read_csv(DATA_DIR / "extraction_issues.csv")
drivers = pd.read_csv(DATA_DIR / "drivers.csv")
laps = pd.read_csv(DATA_DIR / "laps.csv")
stints = pd.read_csv(DATA_DIR / "stints.csv")
race = pd.read_csv(DATA_DIR / "race_results.csv")
qualifying = pd.read_csv(DATA_DIR / "qualifying_results.csv")
sprint = pd.read_csv(DATA_DIR / "sprint_results.csv")


# 1. Identify affected sessions
print("\nAFFECTED SESSIONS")

affected = sessions[
    sessions["session_key"].isin(issues["session_key"])
]

print(affected[[
    "session_key",
    "session_name",
    "circuit_short_name",
    "date_start",
    "is_cancelled"
]].to_string(index=False))


# 2. Session distribution
print("\nSESSION DISTRIBUTION")

print(
    sessions.groupby([
        "session_name",
        "is_cancelled"
    ]).size()
)


# 3. Circuit categories
print("\nCIRCUIT TYPES")

print(meetings["circuit_type"].value_counts())


# 4. Validate primary and composite keys
print("\nDUPLICATE KEY CHECK")

checks = [
    ("Meetings", meetings, ["meeting_key"]),
    ("Sessions", sessions, ["session_key"]),
    ("Drivers", drivers, [
        "session_key", "driver_number"
    ]),
    ("Laps", laps, [
        "session_key", "driver_number", "lap_number"
    ]),
    ("Stints", stints, [
        "session_key", "driver_number", "stint_number"
    ]),
    ("Race Results", race, [
        "season", "round", "Driver_driverId"
    ]),
    ("Qualifying Results", qualifying, [
        "season", "round", "Driver_driverId"
    ]),
    ("Sprint Results", sprint, [
        "season", "round", "Driver_driverId"
    ])
]

for name, df, keys in checks:
    duplicates = df.duplicated(subset=keys).sum()
    print(f"{name}: {duplicates} duplicate keys")


# 5. Retirement status categories
print("\nRACE RESULT STATUS")

print(race["status"].value_counts().to_string())


# 6. Compare event coverage between APIs
print("\nJOLPICA EVENTS")

print(
    race[["round", "raceName", "date"]]
    .drop_duplicates()
    .sort_values("round")
    .to_string(index=False)
)

print("\nOPENF1 EVENTS")

print(
    meetings[[
        "meeting_key",
        "meeting_name",
        "date_start",
        "is_cancelled"
    ]]
    .sort_values("date_start")
    .to_string(index=False)
)