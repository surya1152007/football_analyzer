import numpy as np
import matplotlib.pyplot as plt
from analyzer import PerformanceAnalyzer


STATS = {
    'Goals/90': 'goals_per_90',
    'Assists/90': 'assists_per_90',
    'Shots/90': 'shots_per_90',
    'SCA/90': 'shot_creating_actions_per_90',
    'Prog Passes/90': 'progressive_passes_per_90',
    'Tackles/90': 'tackles_per_90',
}


def find_player(analyzer, name):
    name_lower = name.lower()
    matches = [p for p in analyzer.players if name_lower in p.name.lower()]
    if not matches:
        return None
    return matches[0]


def get_max_values(analyzer):
    """
    Finds the max value for each stat across ALL players, so we can
    normalize every player's stats to a 0-1 scale for fair radar plotting.
    """
    max_values = {}
    for label, attr in STATS.items():
        values = [getattr(p, attr) for p in analyzer.players]
        max_values[label] = max(values) if values else 1
    return max_values


def compare_players(analyzer, names):
    players = []
    for name in names:
        player = find_player(analyzer, name)
        if player is None:
            print(f"Could not find a player matching '{name}'")
        else:
            players.append(player)

    if len(players) < 2:
        print("Need at least 2 valid players to compare.")
        return

    max_values = get_max_values(analyzer)
    labels = list(STATS.keys())
    num_stats = len(labels)

    angles = np.linspace(0, 2 * np.pi, num_stats, endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
    colors = ['#e03131', '#1c7ed6', '#2b8a3e']

    for player, color in zip(players, colors):
        raw_values = [getattr(player, attr) for attr in STATS.values()]
        normalized = [
            (val / max_values[label]) if max_values[label] > 0 else 0
            for val, label in zip(raw_values, labels)
        ]
        normalized += normalized[:1]

        ax.plot(angles, normalized, color=color, linewidth=2, label=player.name)
        ax.fill(angles, normalized, color=color, alpha=0.15)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)
    ax.set_yticklabels([])
    ax.set_title('Player Comparison', fontsize=14, fontweight='bold', pad=20)
    ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))

    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    analyzer = PerformanceAnalyzer('data/players_clean.csv')
    compare_players(analyzer, ['Haaland', 'Mbappé', 'Kane'])