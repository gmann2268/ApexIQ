from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

qualifying = pd.read_csv(DATA / "qualifying_results.csv")
races = pd.read_csv(DATA / "race_results.csv")


def analyse_performance(group_by):

    # Qualifying performance
    qualifying_summary = (
        qualifying.groupby(group_by)
        .agg(
            avg_qualifying=("position", "mean"),
            qualifying_entries=("position", "count")
        )
    )

    # Race starts and completion
    starts = races[races["status"] != "Did not start"].copy()

    starts["completed"] = starts["status"].isin(
        ["Finished", "Lapped"]
    )

    completion_summary = (
        starts.groupby(group_by)
        .agg(
            race_starts=("position", "count"),
            completion_rate=("completed", "mean")
        )
    )

    # Comparable grid and finishing positions
    completed = starts[
        starts["completed"] & (starts["grid"] > 0)
    ].copy()

    completed["positions_gained"] = (
        completed["grid"] - completed["position"]
    )

    race_summary = (
        completed.groupby(group_by)
        .agg(
            avg_grid=("grid", "mean"),
            avg_finish=("position", "mean"),
            avg_positions_gained=("positions_gained", "mean"),
            comparable_finishes=("position", "count")
        )
    )

    race_summary["avg_finish"] = (
    starts[starts["completed"]]
    .groupby(group_by)["position"]
    .mean()
)

    # Combine results
    summary = (
        qualifying_summary
        .join(race_summary)
        .join(completion_summary)
    )

    summary["completion_rate"] *= 100

    return summary.sort_values("avg_qualifying")


# Constructor-level analysis
constructor_summary = analyse_performance("Constructor_name")

# Driver-level analysis
driver_summary = analyse_performance("Driver_driverId")

print("\nCONSTRUCTOR PERFORMANCE")
print("=" * 100)
print(constructor_summary.round(2).to_string())

print("\nDRIVER PERFORMANCE")
print("=" * 100)
print(driver_summary.round(2).to_string())

# Race vs sprint points efficiency

sprints = pd.read_csv(DATA / "sprint_results.csv")


def analyse_session_efficiency(group_by):

    def summarise_session(data, max_points, prefix):

        points = data.groupby(group_by)["points"].sum()

        starts = (
            data[data["status"] != "Did not start"]
            .groupby(group_by)
            .size()
        )

        summary = pd.DataFrame({
            f"{prefix}_points": points,
            f"{prefix}_starts": starts
        })

        summary[f"{prefix}_efficiency_pct"] = (
            summary[f"{prefix}_points"]
            / (summary[f"{prefix}_starts"] * max_points)
        ) * 100

        return summary

    race_efficiency = summarise_session(races, 25, "race")
    sprint_efficiency = summarise_session(sprints, 8, "sprint")

    summary = race_efficiency.join(
        sprint_efficiency, how="outer"
    )

    summary["sprint_advantage_pp"] = (
        summary["sprint_efficiency_pct"]
        - summary["race_efficiency_pct"]
    )

    return summary.sort_values(
        "race_efficiency_pct", ascending=False
    )


print("\nCONSTRUCTOR SESSION EFFICIENCY")
print("=" * 100)
print(
    analyse_session_efficiency("Constructor_name")
    .round(2).to_string()
)

print("\nDRIVER SESSION EFFICIENCY")
print("=" * 100)
print(
    analyse_session_efficiency("Driver_driverId")
    .round(2).to_string()
)

# Compare races and sprints at identical events

sprint_rounds = sprints["round"].unique()

all_races = races.copy()

races = all_races[
    all_races["round"].isin(sprint_rounds)
].copy()

print("\nMATCHED WEEKENDS - CONSTRUCTORS")
print("=" * 100)
print(
    analyse_session_efficiency("Constructor_name")
    .round(2).to_string()
)

print("\nMATCHED WEEKENDS - DRIVERS")
print("=" * 100)
print(
    analyse_session_efficiency("Driver_driverId")
    .round(2).to_string()
)

# Restore full-season race dataset
races = all_races