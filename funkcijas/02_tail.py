import pandas as pd

# tail() - parāda pēdējos n rindas no DataFrame
# Noderīgi, lai apskatītu jaunākos datus (piem. pēdējās dienas cenas)

akcijas = pd.DataFrame({
    "datums": ["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05"],
    "cena": [189.50, 191.20, 188.75, 193.40, 195.00]
})

# tail() parāda pēdējās rindas - noderīgi lai redzētu jaunākās cenas
print("Pēdējās 3 dienas:")
print(akcijas.tail(3))
