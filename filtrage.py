# filtrage.py (Collaborateur B)
import pandas as pd
df = pd.read_csv("produits.csv") 
disponibles = df[df["Stock"] > 0]
print("Produits en stock :\n", disponibles) 
