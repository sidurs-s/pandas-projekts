import pandas as pd

# describe() - parāda statistisko kopsavilkumu par skaitliskiem datiem
# Ļoti noderīgi finanšu analīzē - vienā komandā redzi min, max, vidējo utt.

akciju_cenas = pd.DataFrame({
    "Apple": [189.50, 191.20, 188.75, 193.40, 195.00],
    "Tesla": [245.80, 240.10, 251.30, 248.90, 255.00],
    "Google": [175.30, 177.50, 174.20, 179.80, 180.10]
})

# describe() automātiski aprēķina: count, mean, std, min, 25%, 50%, 75%, max
print("Statistikas kopsavilkums par akciju cenām:")
print(akciju_cenas.describe())
