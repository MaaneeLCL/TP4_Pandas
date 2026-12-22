import pandas as pd

df = pd.read_csv("produits.csv")

print(df)

print("Prix moyen :", df["Prix"].mean())