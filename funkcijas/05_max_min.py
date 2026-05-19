import pandas as pd

# max() un min() - atrod lielāko un mazāko vērtību
# Akciju tirdzniecībā tas ir "52-week high/low" - gada augstākā un zemākā cena

cenas = pd.Series([189.50, 191.20, 188.75, 193.40, 195.00, 182.30, 190.80])

# Augstākā un zemākā cena
augstaka = cenas.max()
zemaka = cenas.min()
starpiba = augstaka - zemaka

print(f"Augstākā cena:  {augstaka:.2f} USD")
print(f"Zemākā cena:    {zemaka:.2f} USD")
print(f"Svārstību diapazons: {starpiba:.2f} USD")
