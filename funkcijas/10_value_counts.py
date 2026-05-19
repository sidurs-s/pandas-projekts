import pandas as pd

# value_counts() - saskaita cik reizes katra vērtība parādās
# Noderīgi lai redzētu kuras akcijas tirgojam visbiežāk

darījumi = pd.Series([
    "Apple", "Tesla", "Apple", "Google", "Apple",
    "Tesla", "Amazon", "Google", "Apple", "Tesla"
])

# Saskaita cik darījumu bijis ar katru akciju
print("Darījumu skaits pa akcijām:")
print(darījumi.value_counts())
