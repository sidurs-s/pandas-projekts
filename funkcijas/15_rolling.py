import pandas as pd

# rolling() - aprēķina "slīdošo vidējo" (moving average)
# Tas ir viens no populārākajiem rādītājiem akciju tirdzniecībā!
# Slīdošais vidējais izlīdzina cenu svārstības un parāda tendenci

cenas = pd.Series([189.50, 191.20, 188.75, 193.40, 195.00,
                   192.30, 196.80, 194.50, 198.20, 200.10])

# 3 dienu slīdošais vidējais
videjais_3d = cenas.rolling(window=3).mean()

print("Akcijas cenas:")
print(cenas.values)
print("\n3 dienu slīdošais vidējais:")
print(videjais_3d.round(2).values)
print("\nPirmās 2 vērtības ir NaN jo nav pietiekami datu 3 dienu vidējam")
