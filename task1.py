import pandas as pd

data = {
    "Hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Score": [35, 45, 48, 52, 60, 68, 75, 82, 88, 95]
}

df = pd.DataFrame(data)

print("===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== DATA STATISTICS =====")
print(df.describe())