import pandas as pd
import numpy as np

# fillna() - aizpilda trūkstošās vērtības ar kādu vērtību
# Finanšu datos bieži aizpilda trūkstošās cenas ar iepriekšējo dienas cenu

cenas = pd.Series([189.50, np.nan, 188.75, np.nan, 195.00])

# Aizpildam trūkstošās vērtības ar iepriekšējo vērtību (forward fill)
aizpilditas = cenas.fillna(method="ffill")

print("Oriģinālās cenas:")
print(cenas)
print("\nPēc aizpildīšanas:")
print(aizpilditas)
