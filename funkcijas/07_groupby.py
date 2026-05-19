import pandas as pd

# groupby() - grupē datus pēc kādas kategorijas un aprēķina statistiku
# Finanšu analīzē - var grupēt akcijas pēc sektora un redzēt vidējo cenu

akcijas = pd.DataFrame({
    "uznemums": ["Apple", "Microsoft", "Tesla", "Ford", "Google", "Meta"],
    "sektors":  ["Tech", "Tech", "Auto", "Auto", "Tech", "Tech"],
    "cena":     [189.50, 415.20, 245.80, 12.40, 175.30, 505.10]
})

# Grupējam pēc sektora un aprēķinām vidējo cenu katrā sektorā
videja_pa_sektoriem = akcijas.groupby("sektors")["cena"].mean()

print("Vidējā akcijas cena pēc sektora:")
print(videja_pa_sektoriem)
