class Player:
    def __init__(self, row):
        # row is one row from the DataFrame (a pandas Series)
        self.name = row.get('Player', 'Unknown')
        self.nation = row.get('Nation', 'Unknown')
        self.position = row.get('Pos', 'Unknown')
        self.squad = row.get('Squad', 'Unknown')
        self.competition = row.get('Comp', 'Unknown')
        self.age = int(row.get('Age', 0))
        self.minutes = int(row.get('Min', 0))
        self.nineties = float(row.get('90s', 0))  # number of "full games" played (Min / 90)

        # Goals is a SEASON TOTAL in this dataset
        self.goals = int(row.get('Goals', 0))

        # These columns are ALREADY PER-90 RATES in this dataset, not totals.
        # Keep them as floats and do NOT divide by nineties again.
        self.assists_per_90 = float(row.get('Assists', 0))
        self.shots_per_90 = float(row.get('Shots', 0))
        self.shots_on_target_per_90 = float(row.get('SoT', 0))
        self.progressive_passes_per_90 = float(row.get('PasProg', 0))
        self.shot_creating_actions_per_90 = float(row.get('SCA', 0))
        self.goal_creating_actions_per_90 = float(row.get('GCA', 0))
        self.tackles_per_90 = float(row.get('Tkl', 0))
        self.interceptions_per_90 = float(row.get('Int', 0))

        self.pass_completion = float(row.get('PasTotCmp%', 0))

    @property
    def goals_per_90(self):
        return round(self.goals / self.nineties, 2) if self.nineties else 0

    @property
    def goal_contributions_per_90(self):
        # goals_per_90 is derived from a total, assists_per_90 is already a rate,
        # so this adds two per-90 values together directly - no double division.
        return round(self.goals_per_90 + self.assists_per_90, 2)

    @property
    def estimated_assists(self):
        # Rough season-total estimate, back-calculated from the per-90 rate.
        # Useful for "top assist providers" style rankings.
        return round(self.assists_per_90 * self.nineties, 1) if self.nineties else 0

    def __repr__(self):
        return (f"<Player: {self.name} ({self.squad}) - "
                f"{self.goals}G ({self.goals_per_90}/90), "
                f"{self.assists_per_90}A/90 | "
                f"GC/90: {self.goal_contributions_per_90}>")