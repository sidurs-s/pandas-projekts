import pandas as pd
import numpy as np

# isnull() - atrod trūkstošās vērtības datos
# Reālos finanšu datos bieži trūkst datu (brīvdienas, kļūdas u.c.)

akcijas = pd.DataFrame({
    "datums": ["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05"],
    "cena":   [189.50, np.nan, 188.75, np.nan, 195.00]  # np.nan = trūkstošs
})

# isnull() parāda kur trūkst datu
print("Kur trūkst datu?")
print(akcijas.isnull())

# Noderīgāk - saskaitām cik trūkst katrā kolonnā
print(f"\nTrūkstošo cenu skaits: {akcijas['cena'].isnull().sum()}")
