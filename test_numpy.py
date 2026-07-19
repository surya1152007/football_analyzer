from analyzer import PerformanceAnalyzer

analyzer = PerformanceAnalyzer('data/players_clean.csv')

print("Top 5 forwards by z-score (goal contributions vs position average):")
for player, z in analyzer.goal_contribution_zscores('FW')[:5]:
    print(f"{player.name} ({player.squad}) - zscore: {round(z, 2)}")

print("\nAge vs goal contribution correlation:", analyzer.age_performance_correlation())

print("\nTop 5 by efficiency index:")
for player, score in analyzer.efficiency_index(5):
    print(f"{player.name} ({player.squad}) - score: {score}")