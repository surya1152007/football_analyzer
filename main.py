from analyzer import PerformanceAnalyzer
from dashboard import show_dashboard
from compare import compare_players

CSV_PATH = 'data/players_clean.csv'


def print_menu():
    print("\n=== Football Player Performance Analyzer ===")
    print("1. Top Scorers")
    print("2. Top Assist Providers")
    print("3. Top Goal Contributors")
    print("4. Top by Efficiency Index")
    print("5. Full Dashboard (charts)")
    print("6. Compare Players (radar chart)")
    print("7. Exit")


def print_players(players, stat_getter, stat_label):
    for i, p in enumerate(players, start=1):
        print(f"{i}. {p.name} ({p.squad}) - {stat_label}: {stat_getter(p)}")


def main():
    print("Loading data...")
    analyzer = PerformanceAnalyzer(CSV_PATH)
    print(f"Loaded {len(analyzer.players)} players.\n")

    while True:
        print_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == '1':
            n = input("How many players? (default 10): ").strip()
            n = int(n) if n.isdigit() else 10
            print_players(analyzer.top_scorers(n), lambda p: p.goals, "Goals")

        elif choice == '2':
            n = input("How many players? (default 10): ").strip()
            n = int(n) if n.isdigit() else 10
            print_players(analyzer.top_assist_providers(n), lambda p: p.assists_per_90, "Assists/90")

        elif choice == '3':
            n = input("How many players? (default 10): ").strip()
            n = int(n) if n.isdigit() else 10
            print_players(analyzer.top_goal_contributors(n), lambda p: p.goal_contributions_per_90, "GC/90")

        elif choice == '4':
            n = input("How many players? (default 10): ").strip()
            n = int(n) if n.isdigit() else 10
            results = analyzer.efficiency_index(n)
            for i, (p, score) in enumerate(results, start=1):
                print(f"{i}. {p.name} ({p.squad}) - Efficiency: {score}")

        elif choice == '5':
            print("Opening dashboard... (close the chart window to return to the menu)")
            show_dashboard(analyzer)

        elif choice == '6':
            names_input = input("Enter 2-3 player names, separated by commas: ")
            names = [n.strip() for n in names_input.split(',') if n.strip()]
            compare_players(analyzer, names)

        elif choice == '7':
            print("Goodbye!")
            break

        else:
            print("Invalid option, please choose 1-7.")


if __name__ == '__main__':
    main()