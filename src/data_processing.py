import numpy as np
import pandas as pd

# Wczytanie danych
df = pd.read_csv("data/results.csv")
print(df.head())
print(df.info())

# Parsowanie daty i konwersja typow danych
df["date"] = pd.to_datetime(df["date"])

df = df.astype({
    "home_team": "category",
    "away_team": "category",
    "tournament": "category",
    "city": "category",
    "country": "category",
})

# Sortowanie danych po dacie
df = df.sort_values("date").reset_index(drop=True)

# Target - tworzenie etykiety klasyfikacyjnej: wynik meczu
df["target"] = np.where(
    df["home_score"] > df["away_score"], "HomeWin",
    np.where(df["home_score"] < df["away_score"], "AwayWin", "Draw"),
)

print("Balans klas:")
print(df["target"].value_counts(normalize=True))

# Walidacja danych - sprawdzenie brakow danych i duplikatow
print(df.isnull().sum())
df = df.dropna()

print(df.duplicated().sum())
df = df.drop_duplicates()

# Zapis do nowego pliku CSV
df.to_csv("data/processed_results.csv", index=False)
