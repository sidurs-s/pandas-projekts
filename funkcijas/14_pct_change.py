import pandas as pd

# pct_change() - aprēķina procentuālo izmaiņu starp rindām
# Finanšu analīzē tas ir ikdienas ienesīgums (daily return) - visbūtiskākais rādītājs

cenas = pd.Series(
    [189.50, 191.20, 188.75, 193.40, 195.00],
    index=["Pirmd.", "Otrd.", "Trešd.", "Ceturtd.", "Piektd."]
)

# Aprēķinām ikdienas izmaiņu procentos
izmaina = cenas.pct_change() * 100  # reizinām ar 100 lai iegūtu procentus

print("Apple akcijas cenas:")
print(cenas)
print("\nIkdienas izmaiņa (%):")
print(izmaina.round(2))
