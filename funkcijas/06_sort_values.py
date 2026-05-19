import pandas as pd

# sort_values() - sakārto DataFrame pēc kādas kolonnas
# Noderīgi lai redzētu kuras akcijas pieaugušas vai kritušas visvairāk

akcijas = pd.DataFrame({
    "uznemums": ["Apple", "Google", "Tesla", "Amazon", "Microsoft"],
    "izmaina_%": [+2.5, -1.3, +5.8, -0.4, +1.1]
})

# Sakārtojam pēc procentuālās izmaiņas - no lielākās uz mazāko
print("Akcijas pēc pieauguma (no labākās uz sliktāko):")
print(akcijas.sort_values("izmaina_%", ascending=False))
