import matplotlib.pyplot as plt
import numpy as np
from analyzer import PerformanceAnalyzer


def show_dashboard(analyzer):
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Football Player Performance Dashboard', fontsize=16, fontweight='bold')

    # ---- Panel 1: Top 10 scorers (bar chart) ----
    ax1 = axes[0, 0]
    top_scorers = analyzer.top_scorers(10)
    names = [p.name for p in top_scorers]
    goals = [p.goals for p in top_scorers]

    ax1.barh(names[::-1], goals[::-1], color='#2b8a3e')
    ax1.set_title('Top 10 Scorers')
    ax1.set_xlabel('Goals')

    # ---- Panel 2: Goals vs Assists scatter ----
    ax2 = axes[0, 1]
    all_goals = [p.goals for p in analyzer.players]
    all_assists_p90 = [p.assists_per_90 for p in analyzer.players]

    ax2.scatter(all_goals, all_assists_p90, alpha=0.4, s=20, color='#1c7ed6')
    ax2.set_title('Goals (season) vs Assists per 90')
    ax2.set_xlabel('Goals')
    ax2.set_ylabel('Assists per 90')

    # ---- Panel 3: Age vs Goal Contributions per 90 (trend) ----
    ax3 = axes[1, 0]
    ages = np.array([p.age for p in analyzer.players])
    contributions = np.array([p.goal_contributions_per_90 for p in analyzer.players])

    ax3.scatter(ages, contributions, alpha=0.3, s=15, color='#f08c00')

    coeffs = np.polyfit(ages, contributions, 1)
    trend_line = np.poly1d(coeffs)
    age_range = np.linspace(ages.min(), ages.max(), 100)
    ax3.plot(age_range, trend_line(age_range), color='#c92a2a', linewidth=2, label='Trend')

    ax3.set_title('Age vs Goal Contributions per 90')
    ax3.set_xlabel('Age')
    ax3.set_ylabel('Goal Contributions per 90')
    ax3.legend()

    # ---- Panel 4: Position-wise distribution (boxplot) ----
    ax4 = axes[1, 1]
    positions = ['GK', 'DF', 'MF', 'FW']
    data_by_position = []
    for pos in positions:
        group = [p.goal_contributions_per_90 for p in analyzer.players
                 if analyzer._broad_position(p.position) == pos]
        data_by_position.append(group)

    ax4.boxplot(data_by_position, tick_labels=positions)
    ax4.set_title('Goal Contributions per 90 by Position')
    ax4.set_ylabel('Goal Contributions per 90')

    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    analyzer = PerformanceAnalyzer('data/players_clean.csv')
    show_dashboard(analyzer)