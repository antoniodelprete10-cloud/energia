import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from raw_monthly import D
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
def it(v, d=1): return f"{v:.{d}f}".replace(".", ",")

# Eurostat nrg_ti_gasm, somme annue (milioni di m3) 2015-2024: partner = paese di frontiera per il gas via tubo, origine per il GNL
A = {
 2015: dict(AT=29918, CH=10638, SI=25, HR=233, DZ=54, LY=7108, TN=7242, NG=20, QA=5962),
 2016: dict(AT=28268, CH=6696, SI=7, NO=90, HR=249, DZ=82, LY=4809, TN=18872, NG=90, US=67, PE=176, QA=5754, NSP=125),
 2017: dict(AT=30181, CH=7248, SI=24, NO=50, HR=134, DZ=1067, LY=4640, TN=18881, US=48, TT=79, QA=7102, NSP=168),
 2018: dict(AT=29691, CH=7765, SI=24, NO=119, HR=96, DZ=768, EG=121, LY=4467, TN=17095, NG=138, US=267, QA=6743, PG=140, NSP=443),
 2019: dict(AT=29858, CH=11126, SI=16, NO=220, RU=150, HR=42, DZ=3095, EG=469, LY=5701, TN=10206, NG=81, US=1720, TT=804, QA=7321, PG=85, NSP=18),
 2020: dict(HR=31, AT=28434, CH=8600, AL=11, GQ=77, DZ=2922, LY=4460, TN=12026, NG=181, US=2130, QA=7355),
 2021: dict(HR=20, ES=88, AT=29063, SI=40, CH=2169, AL=7214, DZ=1157, EG=73, LY=3231, TN=21169, NG=339, US=599, TT=173, QA=7393),
 2022: dict(AO=91, HR=25, SI=23, AT=13989, ES=424, DZ=1917, EG=689, LY=2620, TN=23554, AL=10325, CH=7594, RU=193, QA=7289, OM=89, US=2914, TT=221, CG=356, NG=90),
 2023: dict(BE=97, HR=29, SI=40, AT=2842, FR=61, ES=760, DZ=2442, EG=269, LY=2522, TN=23040, AL=10014, CH=6567, NO=89, RU=89, QA=6828, US=5295, CG=182, MZ=155, NG=282),
 2024: dict(ES=17, HR=21, AT=5606, SI=25, CH=6005, AL=10314, RU=89, AO=278, CD=11, GQ=101, DZ=1927, EG=32, LY=1407, TN=21068, US=5177, TT=198, QA=6890),
}
TOT = {2015:61200,2016:65285,2017:69622,2018:67877,2019:70912,2020:66227,2021:72728,2022:72403,2023:61603,2024:59166}
def window(lo, hi):
    return {k: sum(v[lo:hi]) for k, v in D.items() if k != "TOTAL"}
P = {}
for y, d in A.items(): P[str(y)] = d
P["2025"] = window(0, 12)
P["Gen-ott 2025"] = window(0, 10)
P["Gen-ott 2026"] = window(12, 22)

CAT = [  # (colonna, via, codici)
 ("Algeria", "tubo", ["TN"]),
 ("Tarvisio (dall'Austria)", "tubo", ["AT"]),
 ("Azerbaigian (Tap)", "tubo", ["AL"]),
 ("Nord Europa (via Svizzera)", "tubo", ["CH"]),
 ("Libia", "tubo", ["LY"]),
 ("Altri via tubo", "tubo", ["SI", "HR"]),
 ("Stati Uniti", "gnl", ["US"]),
 ("Qatar", "gnl", ["QA"]),
 ("Algeria GNL", "gnl", ["DZ"]),
 ("Altri GNL", "gnl", None),  # tutto il resto
 ("Non specificato", "altro", ["NSP"]),
]
used = set(c for _, _, cs in CAT if cs for c in cs)
head = ["Periodo"] + [c for c, _, _ in CAT] + ["Totale"]
rows = [";".join(head)]
for per, d in P.items():
    vals = []
    for name, via, codes in CAT:
        v = sum(x for k, x in d.items() if (k in codes if codes else k not in used))
        vals.append(v / 1000)
    tot = sum(d.values()) / 1000
    if per.isdigit() and int(per) in TOT: assert abs(tot * 1000 - TOT[int(per)]) < 1.5, per
    assert abs(sum(vals) - tot) < 0.002
    rows.append(";".join([per] + [it(v, 3) for v in vals] + [it(tot, 3)]))
open(os.path.join(OUT, "import-italia.csv"), "w").write("\n".join(rows) + "\n")
vie = "Categoria;Via\n" + "\n".join(f"{c};{'Gasdotto' if v=='tubo' else ('GNL' if v=='gnl' else 'Non specificato')}" for c, v, _ in CAT) + "\n"
open(os.path.join(OUT, "import-categorie.csv"), "w").write(vie)

# Prezzo TTF medio (FMI $/MMBtu / cambio Fed / 0,293071)
ttf = {
 2015:[9.50,9.29,9.29,7.39,7.37,7.30,6.68,6.66,6.49,6.01,5.87,5.81],
 2016:[5.09,4.79,4.09,4.02,3.99,4.04,4.30,4.25,3.96,4.01,4.54,5.16],
 2017:[6.27814,6.10030,4.94502,5.03513,5.07717,4.98382,5.09603,5.53606,6.04061,5.89252,6.73404,7.20979],
 2018:[6.64830,7.84104,8.53636,7.06473,7.46086,7.50442,7.62106,8.10411,9.51888,8.59591,8.20449,7.89295],
}
fx = {
 2015:[1.1615,1.1350,1.0819,1.0822,1.1167,1.1226,1.0997,1.1136,1.1229,1.1228,1.0727,1.0889],
 2016:[1.0855,1.1092,1.1134,1.1346,1.1312,1.1232,1.1055,1.1207,1.1218,1.1014,1.0792,1.0545],
 2017:[1.0635,1.0650,1.0691,1.0714,1.1050,1.1233,1.1530,1.1813,1.1913,1.1755,1.1743,1.1836],
 2018:[1.2197,1.2340,1.2334,1.2270,1.1823,1.1679,1.1685,1.1547,1.1667,1.1488,1.1364,1.1380],
}
import csv
mon = {}
for r in csv.DictReader(open(os.path.join(OUT, "prezzi-gas.csv")), delimiter=";"):
    mon[r["Mese"]] = float(r["TTF (€/MWh)"].replace(",", "."))
for y in ttf:
    for i in range(12): mon[f"{y}-{i+1:02d}"] = ttf[y][i] / fx[y][i] / 0.293071
def avg(keys): return sum(mon[k] for k in keys) / len(keys)
pr = ["Periodo;TTF medio (€/MWh);Mesi"]
for y in range(2015, 2026):
    pr.append(f"{y};{it(avg([f'{y}-{m:02d}' for m in range(1,13)]),2)};gen-dic")
pr.append(f"Gen-ott 2025;{it(avg([f'2025-{m:02d}' for m in range(1,11)]),2)};gen-ott")
pr.append(f"Gen-ott 2026;{it(avg([f'2026-{m:02d}' for m in range(1,11)]),2)};gen-ott")
open(os.path.join(OUT, "prezzo-ttf-annuo.csv"), "w").write("\n".join(pr) + "\n")

# GNL verso l'Italia per paese di origine (milioni di m3)
def lng(d):
    us, qa, dz = d.get("US", 0), d.get("QA", 0), d.get("DZ", 0)
    oth = sum(v for k, v in d.items() if k not in used and k not in ("US", "QA", "DZ"))
    return us, qa, dz, oth
g = ["Periodo;Stati Uniti;Qatar;Algeria;Altri Paesi"]
for per in ["2021", "2022", "2023", "2024", "2025", "Gen-ott 2025", "Gen-ott 2026"]:
    g.append(";".join([per] + [it(v / 1000, 3) for v in lng(P[per])]))
open(os.path.join(OUT, "gnl-italia.csv"), "w").write("\n".join(g) + "\n")
for l in g: print(l)
for l in pr: print(l)

# Altri fornitori di Gnl, Paese per Paese (periodi omogenei)
NOMI = {"TT": "Trinidad e Tobago", "NG": "Nigeria", "GQ": "Guinea Equatoriale", "EG": "Egitto", "ES": "Spagna (ricarichi)",
        "MR": "Mauritania", "SN": "Senegal", "CD": "Congo", "RU": "Russia", "NO": "Norvegia"}
al = ["Periodo;Codice;Paese;Gnl (mld m3)"]
for per in ["Gen-ott 2025", "Gen-ott 2026"]:
    d = P[per]
    for k, v in sorted(d.items(), key=lambda kv: -kv[1]):
        if k in used or k in ("US", "QA", "DZ") or v <= 0: continue
        assert k in NOMI, k
        al.append(f"{per};{k};{NOMI[k]};{it(v/1000, 3)}")
open(os.path.join(OUT, "gnl-italia-altri.csv"), "w").write("\n".join(al) + "\n")
print("\n".join(al))
