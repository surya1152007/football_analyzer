import numpy as np
import pandas as pd
from player import Player


class PerformanceAnalyzer:
    def __init__(self, csv_path):
        self.df = pd.read_csv(csv_path)
        self.players = [Player(row) for _, row in self.df.iterrows()]

    def top_scorers(self, n=10):
        return sorted(self.players, key=lambda p: p.goals, reverse=True)[:n]

    def top_assist_providers(self, n=10):
        return sorted(self.players, key=lambda p: p.assists_per_90, reverse=True)[:n]

    def top_goal_contributors(self, n=10):
        return sorted(self.players, key=lambda p: p.goal_contributions_per_90, reverse=True)[:n]

    def players_by_position(self, position):
        return [p for p in self.players if position in p.position]

    # ---------- NumPy-driven metrics ----------

    def _broad_position(self, pos):
        # Collapse combined tags like 'MFFW' into one bucket so groups are meaningful
        if 'GK' in pos:
            return 'GK'
        if 'DF' in pos:
            return 'DF'
        if 'MF' in pos:
            return 'MF'
        if 'FW' in pos:
            return 'FW'
        return 'Other'

    def goal_contribution_zscores(self, position):
        """
        Returns (player, zscore) pairs for all players in a broad position group,
        sorted descending. Positive zscore = outperforms position average.
        """
        group = [p for p in self.players if self._broad_position(p.position) == position]
        if len(group) < 2:
            return []

        values = np.array([p.goal_contributions_per_90 for p in group])
        mean = values.mean()
        std = values.std()

        if std == 0:
            return [(p, 0.0) for p in group]

        zscores = (values - mean) / std
        paired = list(zip(group, zscores))
        return sorted(paired, key=lambda pair: pair[1], reverse=True)

    def age_performance_correlation(self):
        """
        Pearson correlation coefficient between age and goal_contributions_per_90.
        """
        ages = np.array([p.age for p in self.players])
        output = np.array([p.goal_contributions_per_90 for p in self.players])
        corr_matrix = np.corrcoef(ages, output)
        return round(corr_matrix[0, 1], 3)

    def efficiency_index(self, n=10, weights=None):
        """
        Weighted combination of several per-90 stats using a NumPy dot product.
        """
        if weights is None:
            weights = {
                'goal_contributions_per_90': 0.5,
                'shot_creating_actions_per_90': 0.2,
                'progressive_passes_per_90': 0.15,
                'tackles_per_90': 0.1,
                'interceptions_per_90': 0.05,
            }

        weight_vector = np.array(list(weights.values()))
        results = []

        for p in self.players:
            stat_vector = np.array([getattr(p, stat) for stat in weights.keys()])
            score = np.dot(stat_vector, weight_vector)
            results.append((p, round(score, 3)))

        return sorted(results, key=lambda pair: pair[1], reverse=True)[:n]