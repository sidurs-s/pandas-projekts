import pandas as pd

# Filtrēšana ar nosacījumiem - atlasa tikai tās rindas kas atbilst nosacījumam
# Finanšu analīzē - atlasām tikai tās akcijas kas pieaugušas vai ir lētākas par X

akcijas = pd.DataFrame({
    "uznemums": ["Apple", "Google", "Tesla", "Amazon", "Microsoft"],
    "cena":     [189.50, 175.30, 245.80, 192.40, 415.20],
    "izmaina_%":[+2.5, -1.3, +5.8, -0.4, +1.1]
})

# Atlasām tikai akcijas kas šodien pieaugušas
pieaugusas = akcijas[akcijas["izmaina_%"] > 0]

print("Akcijas kas šodien pieaugušas:")
print(pieaugusas)

# Atlasām akcijas kas lētākas par 200 USD
letas = akcijas[akcijas["cena"] < 200]
print("\nAkcijas zem 200 USD:")
print(letas)
