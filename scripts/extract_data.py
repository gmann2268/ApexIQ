import time
from pathlib import Path

import pandas as pd
import requests

# Project configuration
YEAR = 2026

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CACHE_DIR = DATA_DIR / "cache"

DATA_DIR.mkdir(exist_ok=True)
CACHE_DIR.mkdir(exist_ok=True)

OPENF1_URL = "https://api.openf1.org/v1"
JOLPICA_URL = "https://api.jolpi.ca/ergast/f1"

http = requests.Session()
http.headers.update({"User-Agent": "ApexIQ/1.0"})

failures = []


# API request handler
def fetch_json(url, params=None, delay=2.2):
    for attempt in range(4):
        try:
            time.sleep(delay)

            response = http.get(
                url,
                params=params,
                timeout=90
            )

            if response.status_code == 429:
                retry_after = response.headers.get(
                    "Retry-After", "60"
                )

                try:
                    wait = max(60, float(retry_after))
                except ValueError:
                    wait = 60

                print(f"Rate limit reached. Waiting {wait}s...")
                time.sleep(wait)
                continue

            if response.status_code == 404:
                raise RuntimeError(
                    f"Resource not found: {response.url}"
                )

            response.raise_for_status()
            return response.json()

        except requests.RequestException as error:
            print(f"Attempt {attempt + 1}: {error}")
            time.sleep(5 * (attempt + 1))

    raise RuntimeError(f"Unable to retrieve {url}")


# CSV export
def save_data(df, filename):
    path = DATA_DIR / f"{filename}.csv"
    df.to_csv(path, index=False)

    print(f"Saved {filename}: {len(df):,} rows")

    return df


# OpenF1 season information
def extract_season_data(endpoint):
    data = fetch_json(
        f"{OPENF1_URL}/{endpoint}",
        params={"year": YEAR}
    )

    return pd.DataFrame(data)


# OpenF1 session-level information
def extract_session_data(endpoint, session_keys):
    frames = []

    for index, session_key in enumerate(session_keys, 1):

        cache_file = (
            CACHE_DIR / f"{endpoint}_{session_key}.json"
        )

        print(
            f"{endpoint}: {index}/{len(session_keys)} "
            f"| Session {session_key}"
        )

        try:
            if cache_file.exists():
                df = pd.read_json(cache_file)
            else:
                data = fetch_json(
                    f"{OPENF1_URL}/{endpoint}",
                    params={"session_key": session_key}
                )

                df = pd.DataFrame(data)

                if not df.empty:
                    df.to_json(
                        cache_file,
                        orient="records"
                    )

            if not df.empty:
                frames.append(df)
            else:
                failures.append({
                    "endpoint": endpoint,
                    "session_key": session_key,
                    "issue": "Empty response"
                })

        except Exception as error:
            failures.append({
                "endpoint": endpoint,
                "session_key": session_key,
                "issue": str(error)
            })

    if frames:
        return pd.concat(frames, ignore_index=True)

    return pd.DataFrame()


# Jolpica pagination
def extract_jolpica(endpoint, table, result_key):
    records = []
    offset = 0
    limit = 100

    while True:
        data = fetch_json(
            f"{JOLPICA_URL}/{YEAR}/{endpoint}/",
            params={
                "limit": limit,
                "offset": offset
            },
            delay=1
        )

        metadata = data["MRData"]
        total = int(metadata["total"])

        entries = metadata[table]

        if table == "RaceTable":
            entries = entries["Races"]
        elif table == "StandingsTable":
            entries = entries["StandingsLists"]

        page_count = 0

        for entry in entries:
            context = {
                key: value
                for key, value in entry.items()
                if key != result_key
            }

            for result in entry.get(result_key, []):
                records.append({**context, **result})
                page_count += 1

        offset += page_count

        print(f"{endpoint}: {offset}/{total}")

        if offset >= total:
            break

        if page_count == 0:
            raise RuntimeError(
                f"Pagination stopped early: {endpoint}"
            )

    return pd.json_normalize(records, sep="_")


# Main extraction pipeline
def main():
    print("\nAPEXIQ — DATA EXTRACTION")
    print("=" * 50)

    # OpenF1 meetings and sessions
    meetings = extract_season_data("meetings")
    sessions = extract_season_data("sessions")

    # Retain competitive sessions only
    sessions = sessions[
        sessions["session_name"].isin([
            "Qualifying",
            "Sprint Qualifying",
            "Sprint Shootout",
            "Sprint",
            "Race"
        ])
    ].copy()

    # Exclude testing events
    if "meeting_name" in meetings.columns:
        testing_keys = meetings.loc[
            meetings["meeting_name"].str.contains(
                "testing|test session",
                case=False,
                na=False
            ),
            "meeting_key"
        ]

        sessions = sessions[
            ~sessions["meeting_key"].isin(testing_keys)
        ]

    # Retain completed historical sessions
    session_end = pd.to_datetime(
        sessions["date_end"],
        utc=True,
        errors="coerce"
    )

    cutoff = (
        pd.Timestamp.now(tz="UTC")
        - pd.Timedelta(minutes=30)
    )

    sessions = sessions[session_end < cutoff].copy()

    meetings = meetings[
        meetings["meeting_key"].isin(
            sessions["meeting_key"]
        )
    ]

    save_data(meetings, "meetings")
    save_data(sessions, "sessions")

    print("\nAvailable competitive sessions:")
    print(sessions["session_name"].value_counts())

    all_keys = sessions["session_key"].unique().tolist()

    race_keys = sessions.loc[
        sessions["session_name"].isin(["Race", "Sprint"]),
        "session_key"
    ].unique().tolist()

    # Jolpica results and standings
    jolpica_datasets = [
        ("results", "RaceTable",
         "Results", "race_results"),

        ("qualifying", "RaceTable",
         "QualifyingResults", "qualifying_results"),

        ("sprint", "RaceTable",
         "SprintResults", "sprint_results"),

        ("driverstandings", "StandingsTable",
         "DriverStandings", "driver_standings"),

        ("constructorstandings", "StandingsTable",
         "ConstructorStandings", "constructor_standings")
    ]

    for endpoint, table, result_key, filename in jolpica_datasets:
        try:
            df = extract_jolpica(
                endpoint,
                table,
                result_key
            )
            save_data(df, filename)

        except Exception as error:
            failures.append({
                "endpoint": endpoint,
                "session_key": None,
                "issue": str(error)
            })

    # OpenF1 detailed session data
    weather_keys = sessions.loc[
        sessions["session_name"].isin([
            "Qualifying",
            "Sprint",
            "Race"
        ]),
        "session_key"
    ].unique().tolist()

    openf1_datasets = [
        ("drivers", race_keys, "drivers"),
        ("laps", race_keys, "laps"),
        ("stints", race_keys, "stints"),
        ("weather", weather_keys, "weather"),
        ("pit", race_keys, "pit_stops"),
        ("race_control", race_keys, "race_control")
    ]

    for endpoint, keys, filename in openf1_datasets:
        df = extract_session_data(endpoint, keys)
        save_data(df, filename)

    # Extraction audit
    audit = pd.DataFrame(
        failures,
        columns=["endpoint", "session_key", "issue"]
    )

    save_data(audit, "extraction_issues")

    print("\nEXTRACTION FINISHED")
    print("=" * 50)

    print("\nDataset summary:")

    for path in sorted(DATA_DIR.glob("*.csv")):
        try:
            df = pd.read_csv(path, low_memory=False)

            print(
                f"{path.name:30} "
                f"{len(df):>8,} rows | "
                f"{len(df.columns):>3} columns"
            )

        except pd.errors.EmptyDataError:
            print(f"{path.name:30} EMPTY")

    print(f"\nExtraction issues: {len(failures)}")


if __name__ == "__main__":
    main()