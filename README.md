# Pandas bibliotēkas demonstrācija — Akciju cenu analīze

## Bibliotēkas izvēles pamatojums

Es izvēlējos **pandas** bibliotēku, jo tā ir viena no populārākajām Python bibliotēkām datu analīzē. Īpaši finanšu jomā — bankās, investīciju uzņēmumos un datu analītiķu ikdienas darbā pandas tiek izmantota katru dienu.

Mans mērķis nākotnē ir strādāt ar finanšu datiem un statistiku, tāpēc šī bibliotēka man šķita visnoderīgākā un interesantākā.

---

## Izmantotās funkcijas (15)

| Nr. | Funkcija | Apraksts |
|-----|----------|----------|
| 1 | `head()` | Parāda pirmos n ierakstus |
| 2 | `tail()` | Parāda pēdējos n ierakstus |
| 3 | `describe()` | Statistikas kopsavilkums (min, max, vidējais u.c.) |
| 4 | `mean()` | Vidējā vērtība |
| 5 | `max()` / `min()` | Lielākā un mazākā vērtība |
| 6 | `sort_values()` | Datu sakārtošana pēc kolonnas |
| 7 | `groupby()` | Grupēšana un apkopošana |
| 8 | `isnull()` | Trūkstošo vērtību atrašana |
| 9 | `fillna()` | Trūkstošo vērtību aizpildīšana |
| 10 | `value_counts()` | Unikālo vērtību saskaitīšana |
| 11 | `rename()` | Kolonnu pārsaukšana |
| 12 | Filtrēšana `[]` | Datu atlase pēc nosacījuma |
| 13 | `corr()` | Korelācija starp kolonnām |
| 14 | `pct_change()` | Procentuālā izmaiņa starp rindām |
| 15 | `rolling()` | Slīdošais vidējais |

---

## Projekta struktūra

```
pandas_projekts/
│
├── main.py                  # Galvenā programma ar GUI
│
└── funkcijas/
    ├── 01_head.py
    ├── 02_tail.py
    ├── 03_describe.py
    ├── 04_mean.py
    ├── 05_max_min.py
    ├── 06_sort_values.py
    ├── 07_groupby.py
    ├── 08_isnull.py
    ├── 09_fillna.py
    ├── 10_value_counts.py
    ├── 11_rename.py
    ├── 12_filter.py
    ├── 13_corr.py
    ├── 14_pct_change.py
    └── 15_rolling.py
```

---

## Kā palaist programmu

1. Pārliecinies ka ir instalēta pandas bibliotēka:
```
pip install pandas
```

2. Palaid galveno programmu:
```
python main.py
```

3. Vai arī katru funkciju atsevišķi, piemēram:
```
python funkcijas/01_head.py
```

---

## Secinājumi

Strādājot ar pandas bibliotēku, sapratu ka tā ir ļoti jaudīgs rīks datu apstrādei. Pat ar pavisam vienkāršām funkcijām kā `describe()` vai `groupby()` var iegūt noderīgu informāciju no datiem.

Funkcijas `pct_change()` un `rolling()` mani pārsteidza visvairāk — tās tieši izmanto reālā akciju tirdzniecībā lai aprēķinātu ikdienas ienesīgumu un tendences. Nākotnē plānoju mācīties arī `numpy` un `matplotlib` lai varētu vizualizēt šos datus grafikos.
