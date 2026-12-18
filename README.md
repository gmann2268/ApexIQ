# ApexIQ — Formula 1 Performance & Adaptability Analytics

*Beyond speed. Beyond standings.*

## Project Overview

ApexIQ is an end-to-end Formula 1 analytics project designed to investigate driver and constructor performance throughout the 2026 Formula 1 season.

Rather than focusing solely on championship standings, ApexIQ explores how competitive performance varies across qualifying, races, sprints, tyre compounds, weather conditions and circuit characteristics.

My interest in Formula 1 extends beyond the racing itself to the technology, strategy and analytical decisions behind it. Having attended the Japanese Grand Prix at Suzuka, I wanted to explore why some drivers start a season strongly but lose momentum, while others recover as the season progresses. ApexIQ is my attempt to investigate these questions from the perspective of a performance analyst.

### Research Question

How do drivers and constructors perform under different racing conditions, and what factors are associated with their performance strengths and weaknesses throughout the 2026 Formula 1 season?

## Key Analytical Findings

- **Championship momentum:** Verstappen recovered from a 71-point deficit to Russell after round 12, ultimately finishing 47 points ahead of him.
- **Race performance:** Verstappen gained an average of 3.05 positions per comparable race finish, despite recording the sixth-best average qualifying position.
- **Sprint adaptability:** Ferrari's sprint points efficiency advantage decreased from 21.45 to 11.21 percentage points when comparing identical race weekends, highlighting how event selection can influence performance comparisons.
- **Weather adaptability:** Ferrari demonstrated stronger relative race pace in hot conditions than cool conditions, but its relative pace advantage narrowed in high humidity and rain-observed races.
- **Pit stop performance:** Ferrari achieved the fastest constructor median recorded stationary pit stop duration of 2.60 seconds across 69 stops.
- **Tyre stint performance:** Hamilton and Leclerc exhibited contrasting soft-tyre stint pace trends despite driving for the same constructor, demonstrating the complexity of isolating tyre degradation.

These findings are descriptive and do not establish causal relationships.

For the detailed findings, numerical evidence, personal reflections, methodology and limitations, read [What the Standings Don't Tell Us](ANALYSIS.md).

## Technology Stack

- Python — API integration, data extraction and validation
- Pandas and NumPy — data processing and quality assessment
- Power Query (M) — ETL and feature engineering
- DAX — analytical measures and dynamic calculations
- Power BI — semantic modelling and interactive visualisation
- ArcGIS — geospatial analysis

## Dataset Overview

| Metric | Coverage |
|---|---:|
| Grand Prix events | 23 |
| Sprint events | 6 |
| Drivers | 25 |
| Constructors | 11 |
| Analytical sessions | 52 |
| Raw lap records | 29,376 |
| Clean analytical laps | 23,439 |
| Tyre stint records | 1,654 |
| Pit stop records | 1,017 |
| Weather observations | 6,291 |

### Data Sources

- [Jolpica F1 API](https://github.com/jolpica/jolpica-f1)
- [OpenF1 API](https://openf1.org/)

## Dashboard Overview

### 1. Season Overview

Provides a comprehensive overview of the championship, including driver and constructor standings, race victories, podium finishes and cumulative championship points.

![Season Overview](images/season_overview.png)

### 2. Competitive Performance

Investigates competitive strengths and weaknesses through:

- Qualifying performance versus race finishing positions
- Average race positions gained
- Race versus sprint points efficiency
- Relative race pace versus points efficiency

Dynamic controls allow users to switch between driver and constructor analysis and filter by competitors and Grand Prix events.

![Competitive Performance](images/competitive_performance.png)

### 3. Race Strategy & Conditions

Explores the relationship between racing conditions, strategic execution and competitive performance through:

- Stint pace evolution across tyre compounds
- Performance across temperature, humidity and rainfall categories
- Interactive geographical circuit analysis
- Performance across permanent, street and road circuits
- Median recorded pit stop duration

![Race Strategy and Conditions](images/race_strategy_conditions.png)

## Interactive Analytics & Custom Tooltips

ApexIQ incorporates custom report-page tooltips that dynamically generate competitor performance rankings based on the selected analytical context.

Users can explore relative race pace by hovering over individual circuits, circuit categories or weather conditions.

The rankings dynamically adapt to driver and constructor analysis modes.

| Driver Analysis | Constructor Analysis |
|---|---|
| ![Driver Tooltip](images/circuit_tooltip_drivers.png) | ![Constructor Tooltip](images/circuit_tooltip_constructors.png) |

Example: Dynamic race pace rankings for the Japanese Grand Prix at Suzuka.

## Data Engineering Pipeline

1. Extract structured motorsport data from Jolpica and OpenF1 APIs.
2. Cache API responses and handle extraction failures.
3. Audit missing values, duplicate records and key integrity.
4. Establish cross-source event, session and driver mappings.
5. Transform and enrich datasets using Power Query.
6. Identify clean racing laps and associate laps with tyre stints.
7. Engineer analytical features and construct the semantic model.
8. Develop DAX measures and interactive report visualisations.

## Semantic Model

ApexIQ uses a dimensional data model consisting of four core dimension tables and six analytical fact tables, connected through 19 active one-to-many relationships.

### Dimension Tables

- DimDriver
- DimConstructor
- DimEvent
- DimSession

### Fact Tables

- FactResults
- FactQualifying
- FactLapPace
- FactTyreDegradation
- FactStints
- FactPitStops

Supporting tables provide official championship standings, dynamic competitor selection and visualisation parameters.

## Analytical Methodology

### Relative Race Pace

Individual clean lap times are benchmarked against the median lap time of the field for the corresponding session and lap number.

Pace Gap (%) = ((Driver Lap Time - Field Median) / Field Median) × 100

- Negative values indicate faster relative lap times.
- Positive values indicate slower relative lap times.
- Benchmarks require at least five drivers.

### Clean Lap Identification

The analytical pipeline excludes invalid lap durations, opening laps, pit-in laps, pit-out laps and estimated race interruption periods.

### Tyre Stint Pace Evolution

Ordinary Least Squares (OLS) regression estimates the relationship between tyre age and lap duration within individual stints containing at least five clean laps.

The regression slope represents the observed change in lap time per additional lap of tyre age.

### Points Efficiency

Race and sprint points are normalised against the maximum individual points available per start, enabling comparisons across different session formats.

### Weather Analysis

Session-level weather observations are aggregated and categorised according to temperature, humidity and rainfall.

Relative race pace is then compared across these environmental categories.

### Pit Stop Performance

Median recorded stationary pit stop duration is used to compare operational performance while reducing sensitivity to extreme observations.

## Data Quality & Validation

- Duplicate record and primary key validation
- Cross-source event and driver identity reconciliation
- Referential integrity checks across core model relationships
- Championship points reconciliation against official standings
- Exclusion of cancelled events from analytical coverage
- Identification of missing and incomplete observations

## Analytical Limitations

- Observed relationships do not establish causation.
- Stint pace evolution is not a direct measurement of physical tyre degradation.
- Fuel load, traffic, tyre management and race strategy may influence lap times.
- Weather categories are based on session-level aggregates.
- Sprint and circuit-category comparisons may involve unequal sample sizes.
- Missing pit stop durations limit operational performance comparisons.
- Estimated race interruption periods may not capture every disruption.
- Retirement records do not reliably distinguish mechanical failures from other causes.

## Project Structure

```text
ApexIQ/
├── assets/
├── data/
├── images/
├── reports/
├── scripts/
├── .gitignore
├── requirements.txt
├── ANALYSIS.md
└── README.md
```

## Viewing the Report

The Power BI report can be opened using Microsoft Power BI Desktop on Windows.

Dashboard screenshots are provided above for viewers without Power BI Desktop.

The [detailed analysis](ANALYSIS.md) explores the findings across all three report pages.

## Disclaimer

ApexIQ is an independent educational and portfolio project and is not affiliated with Formula 1, the FIA or any Formula 1 constructor.

Third-party data, driver imagery and team branding remain subject to their respective ownership and usage terms.

## Author

Gireshjeet Singh Mann
