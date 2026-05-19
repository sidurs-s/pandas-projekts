import pandas as pd

# mean() - aprēķina vidējo vērtību
# Finanšu analīzē vidējā cena palīdz saprast akcijas "normālo" līmeni

cenas = pd.Series([189.50, 191.20, 188.75, 193.40, 195.00, 192.30, 190.80])

# Vidējā cena nedēļas laikā
videja = cenas.mean()
print(f"Vidējā akcijas cena: {videja:.2f} USD")

# Var arī aprēķināt vidējo pa kolonnām DataFrame
akcijas = pd.DataFrame({
    "Apple": [189.50, 191.20, 188.75],
    "Tesla": [245.80, 240.10, 251.30]
})
print("\nVidējā cena katrai akcijai:")
print(akcijas.mean())
