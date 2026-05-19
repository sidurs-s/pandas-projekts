import pandas as pd

# corr() - aprēķina korelāciju starp kolonnām
# Finanšu analīzē korelācija parāda vai divas akcijas kustās vienā virzienā
# Korelācija 1.0 = pilnīgi vienādi, 0 = nekāda saistība, -1.0 = pretēji

akcijas = pd.DataFrame({
    "Apple":     [189.50, 191.20, 188.75, 193.40, 195.00],
    "Microsoft": [415.20, 417.50, 414.30, 419.80, 421.00],
    "Tesla":     [245.80, 240.10, 251.30, 238.90, 235.00]
})

# Aprēķinām korelāciju starp visām akcijām
print("Korelācija starp akcijām:")
print(akcijas.corr().round(2))
print("\n1.0 = kustās vienādi, -1.0 = kustās pretēji, 0 = nav saistības")
