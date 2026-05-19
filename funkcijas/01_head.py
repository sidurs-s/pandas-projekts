import pandas as pd

# head() - parāda pirmos n rindas no DataFrame
# Noderīgi, lai ātri apskatītu datu struktūru

# Izveidojam vienkāršu akciju cenu tabulu
akcijas = pd.DataFrame({
    "uznemums": ["Apple", "Google", "Tesla", "Amazon", "Microsoft"],
    "cena": [189.50, 175.30, 245.80, 192.40, 415.20],
    "valuta": ["USD", "USD", "USD", "USD", "USD"]
})

# head() bez argumenta parāda 5 pirmās rindas
print("Pirmās 3 rindas:")
print(akcijas.head(3))
