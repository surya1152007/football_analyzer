# ⚽ Football Player Performance Analyzer

A Python-based analytics tool for exploring top-flight football player statistics across Europe's top 5 leagues. Combines object-oriented design, data cleaning, statistical analysis, and visualization to surface insights that go beyond simple leaderboards — z-scores by position, age-performance correlation, a custom weighted efficiency index, and side-by-side radar comparisons.

## Features

- **Leaderboards** — top scorers, top assist providers, and top overall goal contributors (per 90 minutes)
- **Position-relative z-scores** — identify players who over- or under-perform relative to others in their position, not just the raw numbers
- **Age vs. performance correlation** — statistical check on whether output actually declines with age
- **Custom efficiency index** — a weighted composite score combining goal contributions, creative actions, progressive passing, and defensive work
- **Interactive dashboard** — a 4-panel matplotlib visualization: top scorers, goals vs. assists, age trend line, and position-wise distribution
- **Player comparison tool** — normalized radar chart comparing any 2–3 players across six key per-90 metrics
- **CLI menu** — run any analysis on demand without touching code

## Tech Stack

- **Python 3** — core language, object-oriented design
- **pandas** — data loading, cleaning, and filtering
- **NumPy** — z-scores, correlation coefficients, weighted dot-product scoring, linear trend fitting
- **matplotlib** — dashboard and radar chart visualizations

## Dataset

Player statistics sourced from [Kaggle](https://www.kaggle.com/) — advanced per-90 and season-total stats (goals, assists, shots, passing, defensive actions) for players across the top 5 European leagues. Players with fewer than 300 minutes played are filtered out to avoid skewed per-90 metrics from small sample sizes.

## Project Structure

```
football_analyzer/
├── data/
│   ├── Football Player Stats.csv     # raw dataset
│   └── players_clean.csv             # cleaned, filtered dataset
├── player.py                          # Player class — wraps one row of stats per player
├── analyzer.py                        # PerformanceAnalyzer — rankings, z-scores, correlation, efficiency index
├── dashboard.py                       # 4-panel matplotlib dashboard
├── compare.py                         # Radar chart player comparison tool
├── main.py                            # CLI entry point
└── README.md
```

## How It Works

- **`Player`** wraps a single row of cleaned data into an object with computed properties like `goals_per_90` and `goal_contributions_per_90`.
- **`PerformanceAnalyzer`** loads the full dataset, builds a `Player` object for every row, and exposes ranking and statistical methods (`top_scorers`, `goal_contribution_zscores`, `age_performance_correlation`, `efficiency_index`).
- **`dashboard.py`** and **`compare.py`** consume the analyzer's data to render visualizations.
- **`main.py`** ties everything together behind a simple text menu.

## Getting Started

**1. Clone the repo**
```bash
git clone https://github.com/<your-username>/football_analyzer.git
cd football_analyzer
```

**2. Install dependencies**
```bash
pip install pandas numpy matplotlib
```

**3. Run the analyzer**
```bash
python main.py
```

Then choose from the menu:
```
1. Top Scorers
2. Top Assist Providers
3. Top Goal Contributors
4. Top by Efficiency Index
5. Full Dashboard (charts)
6. Compare Players (radar chart)
7. Exit
```

## Sample Insights

- Erling Haaland's goal contribution rate sits **~3.9 standard deviations** above the average forward — a statistically extreme outlier season.
- Age and goal contribution per 90 show **almost no linear correlation** (r ≈ -0.07) across the dataset, suggesting output is driven more by role and form than by age alone.
- Forwards show the widest spread in goal contributions per 90, while midfielders show a long tail of high-performing creative outliers.

## Possible Extensions

- Export a per-player PDF "report card"
- Add a "Player of the Season" weighted ranking system
- Basic NumPy-only linear regression to predict goals from shots and minutes

## Author

Built by Surya as part of a self-directed AI/ML learning roadmap, applying OOP, pandas, NumPy, and matplotlib to real-world sports data.