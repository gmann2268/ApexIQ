# ApexIQ — What the Standings Don’t Tell Us

*Beyond speed. Beyond standings.*

## Why I built ApexIQ

There is much more to Formula 1 than the name at the top of the standings. Having attended the Japanese Grand Prix at Suzuka this year, I can appreciate the excitement of being at a race — the sound, the smell and the spectacle. But what fascinates me most is the technology and strategy behind it.

As a Mercedes fan, one of the people I particularly follow is Toto Wolff. I admire his ability to manage a team and pursue strategies that others may not anticipate. It makes me curious about the people behind the drivers: the engineers, analysts and strategists who have to turn enormous amounts of information into decisions, often under considerable pressure.

What initially inspired ApexIQ was George Russell's season. How can a driver start so strongly and then lose ground as the season progresses? Conversely, how can someone who struggles early on, like Max Verstappen, recover to become one of the strongest competitors by the end? Championship points tell us what happened, but I wanted to look beyond them and understand what might be associated with those changes.

The unpredictability of the 2026 season made that question even more interesting. The calendar represented in my dataset includes cancellations and the Bahrain Grand Prix being held in Malaysia. As a Malaysian fan, the latter especially caught my attention. I wondered how drivers and teams might adapt to unfamiliar circumstances, different circuits and weather conditions, and how strategists would adjust when plans were disrupted by factors outside their control.

**My central question:** How do drivers and constructors perform under different racing conditions, and what can the data tell us about their ability to adapt as the season unfolds?

To investigate this, I built ApexIQ as an interactive Power BI report covering 23 Grands Prix, six sprint events, 25 drivers and 11 constructors. The following analysis combines the results from my Python analysis and the Power BI semantic model. Rather than trying to explain every outcome, I use the data to explore patterns, challenge my own assumptions and recognise where the evidence stops.

## 1. Season Overview — How did the championship evolve?

### Championship standings

| Position | Constructor | Points | Driver | Points |
|---:|---|---:|---|---:|
| 1 | Mercedes | 736 | Antonelli | 442 |
| 2 | Ferrari | 545 | Verstappen | 341 |
| 3 | Red Bull | 485 | Russell | 294 |
| 4 | McLaren | 484 | Norris | 284 |
| 5 | Racing Bulls | 116 | Hamilton | 283 |

Naturally, as a Mercedes supporter, I was pleased to see the team finish 191 points ahead of Ferrari and lead the constructors' championship after every round. Antonelli finished 101 points ahead of Verstappen, having taken the drivers' championship lead from Russell at round three and retained it through the final round.

Yet the final standings tell only part of the story. They do not reveal whether a team maintained its competitiveness throughout the season or recovered from a difficult start.

### Championship progression

The comeback that surprised me most was Verstappen's. Early in the season, I had the impression that he was struggling with the new regulations, and the discussion around his future made his eventual recovery all the more striking. At round 12, he was 71 points behind Russell. By round 19, he had overtaken him in the cumulative standings and ultimately finished second, 47 points ahead of Russell.

The same momentum was visible at constructor level. Red Bull trailed McLaren by 76 points after round 12 (189 versus 265). Both teams were level at 355 points after round 18 and again at 456 after round 22, before Red Bull finished one point ahead.

As a Mercedes fan, that comeback is both impressive and a little unsettling. If Red Bull can build on that momentum, the next season could be a much tougher challenge. That is a personal expectation, not a forecast produced by the data.

The progression chart answers one of the questions that prompted the project: competitive momentum can shift considerably, even when the championship leader remains unchanged. Event points include sprint points where applicable.

## 2. Competitive Performance — Is speed enough to win?

### Qualifying versus race finish

| Constructor | Mean qualifying position | Mean race finish |
|---|---:|---:|
| Mercedes | 3.20 | 3.52 |
| Ferrari | 4.89 | 4.62 |
| McLaren | 5.46 | 5.13 |
| Red Bull | 6.49 | 5.12 |

I wanted to test a familiar observation from watching F1: a car or driver can look brilliant over one lap, yet the race may tell a very different story.

Mercedes led both qualifying and finishing performance. I initially suspected Ferrari might be stronger over a single lap than in a full race, but its second-place ranking in both measures does not support that assumption on its own.

Verstappen's results were especially revealing. He recorded the sixth-best average qualifying position (5.18) but the second-best average race finish (2.84). Meanwhile, Antonelli led both metrics (3.09 and 2.73 respectively), whereas his Mercedes teammate Russell averaged a qualifying position of 3.30 and a race finish of 4.40. Even within the same team, the data show distinct performance profiles.

Qualifying positions and race finishing positions are separate averages over their eligible observations. Finishing averages exclude non-completions; they are not a direct measure of positions gained.

### Average race positions gained

| Competitor | Mean positions gained | Comparable finishes | Race completion rate |
|---|---:|---:|---:|
| Red Bull | +2.02 | 40 | 86.96% |
| Mercedes | +0.38 | 42 | 91.30% |
| Ferrari | +0.57 | 42 | 91.30% |
| McLaren | +0.74 | 39 | 90.70% |
| Verstappen | +3.05 | 19 | 82.61% |
| Russell | −0.45 | 20 | 86.96% |
| Aston Martin | +3.35 | 23 | 50.00% |
| Stroll | +4.22 | 9 | 39.13% |

Looking beyond qualifying made Verstappen's comeback even more compelling to me. Red Bull achieved the greatest average positional improvement among the four leading constructors, and Verstappen gained 3.05 positions per comparable finish. Russell, despite his strong qualifying results, lost 0.45 positions on average.

At first glance, Aston Martin and Stroll look even more impressive in this metric. But Stroll's average gain of 4.22 positions is based on only nine completed races, and Aston Martin completed 50% of its starts. As an analyst, I would not use the positional-gains chart alone to judge their overall competitiveness.

Since the metric includes completed races with valid grid positions, frequent retirements can make the surviving results appear more favourable, while starting further back provides more opportunity to gain positions.

Positions gained do not measure overtaking directly: penalties, pit strategy and other competitors' retirements can also change finishing position.

### Race versus sprint points efficiency

Points efficiency is calculated relative to the maximum available individual points per start: 25 for a Grand Prix and eight for a sprint. Constructor efficiency uses the combined driver starts as its denominator.

| Constructor | GP efficiency | Sprint efficiency | Full-season sprint advantage | Matched-weekend advantage |
|---|---:|---:|---:|---:|
| Mercedes | 58.35% | 67.71% | +9.36 pp | +10.04 pp |
| Ferrari | 42.09% | 63.54% | +21.45 pp | +11.21 pp |
| McLaren | 40.00% | 56.25% | +16.25 pp | +16.25 pp |
| Red Bull | 40.43% | 20.83% | −19.60 pp | −6.17 pp |

Ferrari's results initially seemed to confirm my suspicion that it was relatively better suited to shorter races. It exhibited the largest full-season sprint efficiency advantage among constructors. Both Leclerc and Hamilton achieved higher sprint efficiency than Grand Prix efficiency (+31.18 and +11.73 percentage points respectively).

Before accepting that explanation, I asked myself whether I was comparing the same circumstances. Restricting the comparison to the six sprint weekends reduced Ferrari's advantage by approximately 48%, from 21.45 to 11.21 percentage points. McLaren retained its 16.25-point advantage and became the constructor with the largest relative sprint advantage in the matched-weekend comparison.

At driver level, Verstappen's sprint disadvantage of 14.16 percentage points reversed to an advantage of 8.33 percentage points on matched weekends. Russell retained a substantial advantage (+27.50 pp); Leclerc's matched-weekend advantage was +16.83 pp.

This was an important analytical lesson. A conclusion that appears convincing across the season can change simply by making the comparison more like-for-like. The matched comparison reduces differences in circuit selection, but it does not control for differing scoring distributions, starts, weather, strategy or session conditions. Sprint efficiency measures points acquisition, not short-distance lap pace directly.

### Relative race pace versus points efficiency

Relative race pace compares eligible clean lap times against the corresponding field-median lap benchmark. Negative percentage gaps represent faster relative pace.

| Constructor | Relative race pace gap | GP points efficiency |
|---|---:|---:|
| Mercedes | −1.30% | 58.35% |
| Ferrari | −1.09% | 42.09% |
| McLaren | −0.93% | 40.00% |
| Red Bull | −0.93% | 40.43% |
| Racing Bulls | +0.29% | 9.60% |

Across the 11 constructors, the Spearman rank correlation between the signed pace gap and Grand Prix points efficiency was −0.99. Among the 22 drivers with at least 15 race starts, it was −0.97. These strong negative associations indicate that faster relative pace generally coincides with greater points efficiency. They do not imply a causal relationship.

If I were analysing performance for a team, I would want to know not just how fast its drivers were, but how effectively that speed translated into points.

Leclerc is an interesting example: he recorded the third-fastest overall driver pace (−1.15%) but only the sixth-highest Grand Prix points efficiency (39.65%). Hamilton was slower on the pace measure (−1.03%) yet achieved 44.52% efficiency and completed 22 of 23 starts, compared with Leclerc's 20 of 23. I would investigate this difference before attributing it to driving, reliability or strategy, because the available data do not establish its cause.

Antonelli led both metrics (−1.48% pace gap and 71.48% Grand Prix efficiency), consistent with his championship victory.

## 3. Race Strategy & Conditions — How do teams adapt?

This is the part of ApexIQ that connects most closely with what I enjoy about Formula 1. I wanted to put myself in the position of a strategist who has to look beyond speed alone. How is the pace evolving on a tyre compound? How might a change in weather or circuit influence a team's relative performance? How efficiently is the pit crew executing stops? None of these questions has an easy answer in isolation.

### Stint pace by tyre compound

The chart measures the observed fitted change in lap duration for each additional lap of tyre age, averaged across eligible stints. Positive slopes indicate increasing lap times; negative slopes indicate improving lap times. Neither directly measures physical tyre wear.

| Constructor | Hard (s/lap) | Medium (s/lap) | Soft (s/lap) |
|---|---:|---:|---:|
| Ferrari | +0.011 | −0.019 | +0.078 |
| Mercedes | +0.012 | −0.244 | +0.058 |
| McLaren | −0.507 | −0.027 | −0.127 |
| Red Bull | +0.002 | +0.029 | −0.436 |

The soft-tyre results made me reconsider my initial theory about Ferrari. It recorded the largest positive average soft-compound slope among constructors (+0.078 s/lap over 36 stints). Yet Hamilton averaged +0.328 s/lap while Leclerc averaged −0.173 s/lap, each across 18 soft-tyre stints.

If I were reviewing the data as a strategist, I would want to look into those diverging stint profiles rather than conclude that the car simply wears out its tyres too quickly. Two drivers within the same team exhibited different patterns; the numbers point to a question worth investigating, not a confirmed mechanical explanation.

Some unusually large negative slopes, including Ocon's −1.461 s/lap across nine soft stints, warrant caution. Fuel burn, tyre warm-up, traffic, track evolution, interrupted laps, stint length and race conditions may affect the fitted trends. The aggregate export cannot independently validate every underlying stint or separate these effects.

The comparison focuses on hard, medium and soft compounds displayed in the dashboard. Together, they cover 1,052 analysed stints (341 hard, 376 medium, 335 soft). The export also contains 42 intermediate stints, which are not used for dry-compound conclusions.

### Weather performance

| Constructor | Cool | Moderate temperature | Hot | Low humidity | High humidity | Dry | Rain observed |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mercedes | −1.10% | −1.38% | −1.39% | −1.34% | −1.14% | −1.39% | −0.93% |
| Ferrari | −0.79% | −1.16% | −1.40% | −1.26% | −0.66% | −1.27% | −0.36% |
| McLaren | −0.81% | −0.77% | −1.32% | −1.22% | −0.85% | −0.96% | −0.82% |
| Red Bull | −0.69% | −0.99% | −1.13% | −1.07% | −1.09% | −0.92% | −0.99% |

Being from Malaysia, I was particularly interested in the distinction between heat and humidity. It is tempting to group hot, tropical and humid conditions together, but the data suggest that this would miss important differences.

Ferrari was more competitive relative to the field in hot conditions (−1.40%, six events) than cool conditions (−0.79%, seven events). Its advantage narrowed in high humidity (−0.66%, five events) compared with low humidity (−1.26%, six events).

In races where rainfall was observed, Ferrari's pace advantage reduced by approximately 0.91 percentage points compared with dry races. Hamilton's advantage fell from −1.22% to −0.25%, and Leclerc's from −1.31% to −0.47%. Red Bull instead recorded the fastest constructor pace in the rain-observed category (−0.99%, four events). Verstappen narrowly led that driver category (−1.15%, three events).

Antonelli remained faster than the field in every exported weather category, leading all three temperature categories.

These are comparisons between groups of races rather than controlled experiments. A session labelled "rain observed" need not have been wet for every lap. Circuit characteristics, tyre choice and other factors covary with weather, and the rainfall sample contains only four events. The data therefore cannot establish that humidity or rainfall caused the changes in relative pace, or that weather caused driver fatigue or mechanical failures.

### Circuit Explorer — Circuit characteristics

| Constructor | Permanent | Street | Road |
|---|---:|---:|---:|
| Mercedes | −1.30% | −1.28% | −1.51% |
| Ferrari | −1.10% | −1.07% | −1.26% |
| McLaren | −0.94% | −0.90% | −1.06% |
| Red Bull | −0.95% | −0.85% | −1.20% |
| Alpine | +0.42% | +0.16% | +0.13% |
| Haas | +0.95% | +0.54% | +0.57% |

Having been at Suzuka myself, the circuit explorer is especially meaningful to me. I wanted to be able to choose a Grand Prix on the map, understand the relative pace at that venue and explore whether wider patterns emerged across circuit types.

Mercedes led constructor pace across all three circuit categories. Ferrari's permanent and street averages were close, providing little evidence of a marked difference between those two environments at team level.

Gasly went from 0.27% slower than the field benchmark on permanent circuits (15 events) to 0.06% faster on street circuits (seven events). Leclerc also demonstrated a stronger relative pace on street circuits (−1.28%, seven events) than permanent circuits (−1.09%, 14 events). Hamilton showed the opposite pattern (−0.83% street versus −1.11% permanent, seven and 15 events).

The dataset comprises 15 permanent, seven street and one temporary road event. The road category represents a single event and cannot establish a general road-circuit capability. The exported circuit table contains category aggregates, not individual-event rankings; the interactive circuit map supports event-specific exploration within the report.

### Pit stop performance

| Constructor | Median recorded stationary stop | Recorded stops |
|---|---:|---:|
| Ferrari | 2.60 s | 69 |
| Mercedes | 2.70 s | 56 |
| Racing Bulls | 2.70 s | 60 |
| Red Bull | 2.80 s | 58 |
| McLaren | 3.10 s | 55 |
| Cadillac | 4.00 s | 64 |

One of the things I appreciate about F1 is how much a driver depends on the people around them. A pit stop is an example of coordinated execution where fractions of a second matter.

Ferrari achieved the fastest constructor median recorded stop, 1.40 seconds quicker than Cadillac. At driver level, Tsunoda's 2.40-second median was based on only three recorded stops; Verstappen's 2.50-second median across 30 stops is a more representative comparison. Hamilton recorded 2.55 seconds over 34 stops.

Ferrari may not have won the championship in this dataset, yet it led this operational metric. That is precisely why I did not want to judge a team solely by the championship table.

The median is less sensitive to unusually long stops, but it does not measure total pit-lane time or overall strategy effectiveness. The metric covers 689 recorded eligible stops; missing durations and differing stop circumstances limit comparisons.

## 4. What I took away from ApexIQ

I began this project wondering why George Russell's early strength did not translate into a championship victory, and how competitors such as Verstappen could recover so dramatically. By looking at the same season through a range of metrics, I learned that the answer is more complicated than identifying the fastest driver or car.

Here are the findings that stood out most to me:

- **Mercedes and Antonelli:** sustained championship leadership and strong performance across qualifying, points efficiency and clean-lap pace.
- **Red Bull and Verstappen:** strong race conversion and late-season championship gains, despite less favourable qualifying averages than some competitors.
- **Ferrari:** strong overall race pace and pit stop execution alongside a measurable sprint points-efficiency advantage. The advantage becomes smaller when controlling for event selection. Weather and stint patterns vary, and the evidence does not establish that the car is fundamentally designed for short-distance performance at the expense of longevity.
- **McLaren:** the strongest relative sprint advantage among constructors in the matched-weekend comparison.
- **Environmental and strategic factors:** relative performance varies across weather, circuit and stint categories, but observed differences are not proof of causation.

The exercise has given me a greater appreciation for the analysts and strategists working behind the scenes. Building ApexIQ allowed me, in a small way, to put myself in their shoes: working with lap data, results, tyre stints, weather observations and pit stop records, trying to bring them together into something that could inform a better decision.

I also learned how easily an appealing narrative can lead to a misleading conclusion. The Ferrari sprint advantage became smaller when I controlled for event selection; large positional gains sometimes hid poor completion rates; and the fastest lap pace did not always translate into the greatest points efficiency.

Ultimately, I built ApexIQ because the side of Formula 1 that interests me most is not just who wins, but how people and technology come together to make that victory possible. The report is a way to explore that curiosity through data. It is a retrospective analysis, not a race-strategy decision engine, and its observations should be treated as starting points for deeper investigation rather than definitive explanations.

## 5. Technical notes — Validation and reproducibility

The findings use the local qualifying/race/sprint analysis outputs and the following six Power BI DAX Query View exports:

| Export | Valid rows | Purpose |
|---|---:|---|
| `championship_progression.xlsx` | 780 | Event and cumulative points |
| `pace_efficiency.xlsx` | 36 | Race pace and GP points efficiency |
| `tyre_performance.xlsx` | 138 | Compound-level stint slopes and sample sizes |
| `weather_performance.xlsx` | 280 | Weather-category pace and event counts |
| `circuit_performance.xlsx` | 103 | Circuit-category pace and event counts |
| `pit_stop_performance.xlsx` | 36 | Median pit stop times and counts |

The pace export contained unrelated leftover progression rows and a stale column; only its first 36 valid rows and five relevant columns were used. The tyre export contained blank rows above its header, which were excluded. Neither issue required modification of the Power BI report.

Validation confirmed that cumulative totals reconcile with event points for every available competitor-round, driver and constructor event points sum to the same total in each round, and both levels reconcile to 2,539 championship points and 497 Grand Prix starts. The derived race and sprint totals also match the earlier session-efficiency results. The 1,094 analysed stints (including intermediates) and 689 recorded stops reconcile across driver and constructor summaries.

Qualifying, race finish and positional-gain results were obtained from the Python results analysis, not a fresh DAX export of those three measures. The remaining analyses use the Power BI exports directly. No claim about exact equivalence of unexported DAX measures or validation of individual stint slopes is made. Sample-size thresholds and matched-weekend comparisons are additional analytical checks, not new dashboard features.

