import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import numpy as np

# =============================================
#   Pandas bibliotēkas demonstrācija
#   Tēma: Akciju cenu analīze
#   Autors: Roberts
# =============================================

# --- Dati ar kuriem strādājam ---
AKCIJAS = pd.DataFrame({
    "uznemums":  ["Apple", "Google", "Tesla", "Amazon", "Microsoft"],
    "simbols":   ["AAPL",  "GOOG",   "TSLA",  "AMZN",   "MSFT"],
    "sektors":   ["Tech",  "Tech",   "Auto",  "Tech",   "Tech"],
    "cena":      [189.50,  175.30,   245.80,  192.40,   415.20],
    "izmaina_%": [+2.5,    -1.3,     +5.8,    -0.4,     +1.1]
})

NEDELAS_CENAS = pd.DataFrame({
    "Apple":     [189.50, 191.20, 188.75, 193.40, 195.00],
    "Tesla":     [245.80, 240.10, 251.30, 238.90, 235.00],
    "Microsoft": [415.20, 417.50, 414.30, 419.80, 421.00]
}, index=["Pirmd.", "Otrd.", "Trešd.", "Ceturtd.", "Piektd."])


# --- Funkcijas katrai pandas metodei ---

def f_head():
    rezultats = AKCIJAS.head(3)
    return "head(3) — pirmās 3 rindas:\n\n" + rezultats.to_string(index=False)

def f_tail():
    rezultats = AKCIJAS.tail(3)
    return "tail(3) — pēdējās 3 rindas:\n\n" + rezultats.to_string(index=False)

def f_describe():
    rezultats = AKCIJAS[["cena", "izmaina_%"]].describe()
    return "describe() — statistikas kopsavilkums:\n\n" + rezultats.round(2).to_string()

def f_mean():
    videja_cena = AKCIJAS["cena"].mean()
    videja_izm  = AKCIJAS["izmaina_%"].mean()
    return (f"mean() — vidējā vērtība:\n\n"
            f"Vidējā akcijas cena:    {videja_cena:.2f} USD\n"
            f"Vidējā izmaiņa šodien: {videja_izm:+.2f}%")

def f_max_min():
    maks = AKCIJAS["cena"].max()
    min_ = AKCIJAS["cena"].min()
    maks_firma = AKCIJAS.loc[AKCIJAS["cena"].idxmax(), "uznemums"]
    min_firma  = AKCIJAS.loc[AKCIJAS["cena"].idxmin(), "uznemums"]
    return (f"max() un min() — augstākā un zemākā cena:\n\n"
            f"Dārgākā: {maks_firma} — {maks:.2f} USD\n"
            f"Lētākā:  {min_firma} — {min_:.2f} USD\n"
            f"Starpība: {maks - min_:.2f} USD")

def f_sort_values():
    sakartots = AKCIJAS[["uznemums","izmaina_%"]].sort_values("izmaina_%", ascending=False)
    return "sort_values() — sakārtots pēc izmaiņas:\n\n" + sakartots.to_string(index=False)

def f_groupby():
    grupets = AKCIJAS.groupby("sektors")["cena"].mean().round(2)
    return "groupby() — vidējā cena pēc sektora:\n\n" + grupets.to_string()

def f_isnull():
    dati_ar_truksumu = AKCIJAS.copy()
    dati_ar_truksumu.loc[1, "cena"] = np.nan
    dati_ar_truksumu.loc[3, "cena"] = np.nan
    trukst = dati_ar_truksumu["cena"].isnull().sum()
    return (f"isnull() — trūkstošās vērtības:\n\n"
            f"Trūkstošo cenu skaits: {trukst} no {len(dati_ar_truksumu)}\n\n"
            f"(Reālos datos tas notiek brīvdienās vai datu kļūdu dēļ)")

def f_fillna():
    cenas = pd.Series([189.50, np.nan, 188.75, np.nan, 195.00],
                      index=["Pirmd.","Otrd.","Trešd.","Ceturtd.","Piektd."])
    aizpilditas = cenas.ffill()
    return (f"fillna() — trūkstošo vērtību aizpildīšana:\n\n"
            f"Pirms:\n{cenas.to_string()}\n\n"
            f"Pēc (forward fill):\n{aizpilditas.to_string()}")

def f_value_counts():
    darijumi = pd.Series(["Apple","Tesla","Apple","Google","Apple",
                          "Tesla","Amazon","Google","Apple","Tesla"])
    sk = darijumi.value_counts()
    return "value_counts() — darījumu skaits pa akcijām:\n\n" + sk.to_string()

def f_rename():
    df = AKCIJAS[["simbols","cena","izmaina_%"]].copy()
    df = df.rename(columns={"simbols":"Simbols","cena":"Cena (USD)","izmaina_%":"Izmaiņa %"})
    return "rename() — kolonnu pārsaukšana:\n\n" + df.to_string(index=False)

def f_filter():
    pieaugusas = AKCIJAS[AKCIJAS["izmaina_%"] > 0][["uznemums","cena","izmaina_%"]]
    return ("filter — akcijas kas šodien pieaugušas (izmaiņa > 0%):\n\n"
            + pieaugusas.to_string(index=False))

def f_corr():
    korelacija = NEDELAS_CENAS.corr().round(2)
    return ("corr() — korelācija starp akcijām:\n\n"
            + korelacija.to_string()
            + "\n\n1.0 = kustās vienādi  |  -1.0 = kustās pretēji")

def f_pct_change():
    apple = NEDELAS_CENAS["Apple"]
    izm = (apple.pct_change() * 100).round(2)
    rezultats = pd.DataFrame({"Cena": apple, "Izmaiņa %": izm})
    return "pct_change() — Apple ikdienas izmaiņa:\n\n" + rezultats.to_string()

def f_rolling():
    apple = NEDELAS_CENAS["Apple"]
    vid = apple.rolling(window=3).mean().round(2)
    rezultats = pd.DataFrame({"Cena": apple, "3d vidējais": vid})
    return ("rolling(3).mean() — 3 dienu slīdošais vidējais:\n\n"
            + rezultats.to_string()
            + "\n\n(NaN = nav pietiekami datu)")


# --- Saraksts ar visām funkcijām ---
FUNKCIJAS = [
    ("head()          — pirmās rindas",          f_head),
    ("tail()          — pēdējās rindas",          f_tail),
    ("describe()      — statistikas kopsavilkums", f_describe),
    ("mean()          — vidējā cena",             f_mean),
    ("max() / min()   — augstākā/zemākā cena",   f_max_min),
    ("sort_values()   — sakārtošana",             f_sort_values),
    ("groupby()       — grupēšana pēc sektora",   f_groupby),
    ("isnull()        — trūkstošie dati",         f_isnull),
    ("fillna()        — aizpilda trūkstošos",     f_fillna),
    ("value_counts()  — darījumu skaits",         f_value_counts),
    ("rename()        — kolonnu pārsaukšana",     f_rename),
    ("filter          — filtrēšana pēc vērtības", f_filter),
    ("corr()          — korelācija",              f_corr),
    ("pct_change()    — procentuālā izmaiņa",     f_pct_change),
    ("rolling()       — slīdošais vidējais",      f_rolling),
]


# --- GUI izveide ---

class PandasDemo(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pandas bibliotēkas demonstrācija — Akciju cenas")
        self.geometry("980x640")
        self.resizable(True, True)
        self.minsize(900, 580)
        self.configure(bg="#0f1923")
        self._build_ui()

    def _build_ui(self):
        # Virsraksts
        virsraksts = tk.Label(
            self,
            text="📈  Pandas - Akciju cenu analīze",
            font=("Courier", 16, "bold"),
            fg="#00d4aa",
            bg="#0f1923"
        )
        virsraksts.pack(pady=(18, 4))

        apraksts = tk.Label(
            self,
            text="Izvēlies funkciju kreisajā sarakstā, lai redzētu piemēru",
            font=("Courier", 10),
            fg="#7a8fa6",
            bg="#0f1923"
        )
        apraksts.pack(pady=(0, 14))

        # Galvenais sadalījums
        saturs = tk.Frame(self, bg="#0f1923")
        saturs.pack(fill="both", expand=True, padx=18, pady=(0, 18))

        # Kreisais panelis — funkciju saraksts
        kreisais = tk.Frame(saturs, bg="#141f2e", bd=0)
        kreisais.pack(side="left", fill="y", padx=(0, 12))

        saraksta_virsraksts = tk.Label(
            kreisais,
            text="Funkcijas",
            font=("Courier", 10, "bold"),
            fg="#00d4aa",
            bg="#141f2e",
            pady=10
        )
        saraksta_virsraksts.pack(fill="x")

        self.saraksts = tk.Listbox(
            kreisais,
            font=("Courier", 10),
            bg="#141f2e",
            fg="#c8d8e8",
            selectbackground="#00d4aa",
            selectforeground="#0f1923",
            relief="flat",
            bd=0,
            width=47,
            activestyle="none",
            highlightthickness=0
        )
        self.saraksts.pack(fill="both", expand=True, padx=8, pady=(0, 10))

        for nos, _ in FUNKCIJAS:
            self.saraksts.insert(tk.END, "  " + nos)

        self.saraksts.bind("<<ListboxSelect>>", self._paradi_rezultatu)

        # Labais panelis — rezultāts
        labais = tk.Frame(saturs, bg="#0f1923")
        labais.pack(side="left", fill="both", expand=True)

        rezultata_virsraksts = tk.Label(
            labais,
            text="Rezultāts",
            font=("Courier", 10, "bold"),
            fg="#00d4aa",
            bg="#0f1923"
        )
        rezultata_virsraksts.pack(anchor="w", pady=(0, 6))

        teksts_frame = tk.Frame(labais, bg="#141f2e")
        teksts_frame.pack(fill="both", expand=True)

        self.rezultats = tk.Text(
            teksts_frame,
            font=("Courier", 11),
            bg="#141f2e",
            fg="#e0eaf5",
            relief="flat",
            bd=0,
            padx=14,
            pady=14,
            wrap="word",
            state="disabled",
            highlightthickness=0,
            cursor="arrow"
        )
        self.rezultats.pack(fill="both", expand=True)

        # Apakšā — padoms
        tk.Label(
            self,
            text="Projekts izveidots ar Python pandas bibliotēku  •  Dati ir demonstratīvi",
            font=("Courier", 8),
            fg="#3a4f63",
            bg="#0f1923"
        ).pack(pady=(0, 12))

    def _paradi_rezultatu(self, event):
        atlase = self.saraksts.curselection()
        if not atlase:
            return
        indekss = atlase[0]
        _, funkcija = FUNKCIJAS[indekss]

        try:
            teksts = funkcija()
        except Exception as e:
            teksts = f"Kļūda: {e}"

        self.rezultats.configure(state="normal")
        self.rezultats.delete("1.0", tk.END)
        self.rezultats.insert(tk.END, teksts)
        self.rezultats.configure(state="disabled")


if __name__ == "__main__":
    app = PandasDemo()
    app.mainloop()
