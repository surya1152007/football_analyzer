import pandas as pd
from player import Player

df = pd.read_csv('data/players_clean.csv')

# Check whether Assists/Shots/SCA/GCA are season totals or per-90 rates
print(df[['Player', 'Goals', 'Assists', 'Shots', 'SCA', 'GCA']].head(10))

# Build a Player object from the first row
first_player = Player(df.iloc[0])
print(first_player)
print("Goals per 90:", first_player.goals_per_90)
print("Goal contributions per 90:", first_player.goal_contributions_per_90)