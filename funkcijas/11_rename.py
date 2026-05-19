import pandas as pd

# rename() - pārsauc kolonnu nosaukumus
# Noderīgi kad dati nāk no dažādiem avotiem ar dažādiem nosaukumiem

akcijas = pd.DataFrame({
    "sym": ["AAPL", "TSLA", "GOOG"],
    "px":  [189.50, 245.80, 175.30],
    "chg": [+2.5, +5.8, -1.3]
})

# Pārsaucam kolonnas uz saprotamākiem nosaukumiem
akcijas = akcijas.rename(columns={
    "sym": "simbols",
    "px":  "cena",
    "chg": "izmaina_%"
})

print("Pēc kolonnu pārsaukšanas:")
print(akcijas)
