from analyzer import PerformanceAnalyzer

analyzer = PerformanceAnalyzer('data/players_clean.csv')

print(f"Total players loaded: {len(analyzer.players)}\n")

print("Top 5 scorers:")
for p in analyzer.top_scorers(5):
    print(p)

print("\nTop 5 assist providers:")
for p in analyzer.top_assist_providers(5):
    print(p)