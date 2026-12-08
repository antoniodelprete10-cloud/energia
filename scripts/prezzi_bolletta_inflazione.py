# Costruisce i CSV delle dataviz Radar sull'energia (separatore ; e virgola decimale).
# Conversioni dichiarate:
#  - TTF (FMI, $/MMBtu) e Henry Hub (EIA, $/MMBtu) -> €/MWh: valore / cambio EUR/USD medio mensile / 0,293071 (1 MMBtu = 0,293071 MWh)
#  - PSV in €/Smc (CCIAA Genova / ARERA, PCS 0,03852 GJ/Smc) -> €/MWh: valore * 3,6 / 0,03852
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
MMBTU_MWH = 0.293071

def ym(y0=2019, y1=2026, last_m=11):
    out = []
    for y in range(y0, y1 + 1):
        for m in range(1, 13):
            if y == y1 and m > last_m:
                break
            out.append(f"{y}-{m:02d}")
    return out

MONTHS = ym()

# Henry Hub spot, $/MMBtu (EIA, RNGWHHD mensile)
hh_rows = {
    2019: [3.11, 2.69, 2.95, 2.65, 2.64, 2.40, 2.37, 2.22, 2.56, 2.33, 2.65, 2.22],
    2020: [2.02, 1.91, 1.79, 1.74, 1.75, 1.63, 1.76, 2.30, 1.92, 2.39, 2.61, 2.58],
    2021: [2.71, 5.35, 2.62, 2.66, 2.91, 3.26, 3.84, 4.07, 5.16, 5.51, 5.05, 3.76],
    2022: [4.38, 4.69, 4.90, 6.60, 8.14, 7.70, 7.28, 8.81, 7.88, 5.66, 5.45, 5.53],
    2023: [3.27, 2.38, 2.31, 2.16, 2.15, 2.18, 2.55, 2.58, 2.64, 2.98, 2.71, 2.52],
    2024: [3.18, 1.72, 1.49, 1.60, 2.12, 2.54, 2.07, 1.99, 2.28, 2.20, 2.12, 3.01],
    2025: [4.13, 4.19, 4.12, 3.42, 3.12, 3.02, 3.20, 2.91, 2.97, 3.19, 3.79, 4.26],
    2026: [7.72, 3.62, 3.04, 2.77, 2.94, 3.15, 2.89, 2.78, 2.95, 2.99, 3.03],
}

# Prezzo del gas naturale UE (TTF), $/MMBtu (FMI, PNGASEUUSDM via FRED); nov 2026: Banca Mondiale (Pink Sheet)
ttf_rows = {
    2019: [7.16106, 5.98634, 5.19718, 4.95325, 4.36018, 3.48304, 3.59594, 3.27020, 3.08680, 3.33972, 4.78102, 4.24355],
    2020: [3.62627, 2.99548, 2.78982, 2.08388, 1.46261, 1.64730, 1.64086, 2.61157, 3.85500, 4.81382, 4.78351, 5.82864],
    2021: [7.30282, 6.17134, 6.20520, 7.28272, 9.00470, 10.32414, 12.52425, 15.27903, 22.23283, 29.81414, 27.38383, 37.36336],
    2022: [27.89094, 26.98428, 41.72769, 31.98987, 27.46417, 32.91261, 51.14591, 69.97724, 55.17913, 20.80664, 28.79080, 35.36873],
    2023: [19.88619, 16.73726, 13.87044, 13.68399, 9.97005, 10.29373, 9.61172, 10.71742, 11.42793, 13.38884, 13.71432, 11.29629],
    2024: [9.53119, 8.09818, 8.51104, 9.12958, 10.10962, 10.80663, 10.23979, 12.19385, 11.75081, 12.755, 13.811, 13.757],
    2025: [14.75910, 15.37638, 13.15601, 11.57196, 11.62380, 12.30059, 11.47065, 10.97523, 11.003, 10.897, 10.355, 9.46],
    2026: [11.987, 11.19, 17.67, 15.393, 16.153, 15.092, 17.93, 20.922, 25.494, 28.626, 28.37],
}

# Cambio medio mensile, dollari per euro (Federal Reserve, EXUSEU via FRED)
fx_rows = {
    2019: [1.1418, 1.1349, 1.1296, 1.1234, 1.1187, 1.1295, 1.1211, 1.1129, 1.1011, 1.1058, 1.1051, 1.1114],
    2020: [1.1098, 1.0911, 1.1046, 1.0871, 1.0907, 1.1259, 1.1488, 1.1831, 1.1785, 1.1768, 1.1826, 1.2168],
    2021: [1.2178, 1.2094, 1.1902, 1.1965, 1.2146, 1.2048, 1.1821, 1.1767, 1.1765, 1.1600, 1.1416, 1.1301],
    2022: [1.1317, 1.1349, 1.1019, 1.0803, 1.0567, 1.0567, 1.0168, 1.0129, 0.9899, 0.9853, 1.0192, 1.0591],
    2023: [1.0777, 1.0702, 1.0711, 1.0962, 1.0867, 1.0840, 1.1067, 1.0910, 1.0672, 1.0565, 1.0819, 1.0909],
    2024: [1.0899, 1.0793, 1.0870, 1.0724, 1.0810, 1.0763, 1.0847, 1.1020, 1.1104, 1.0895, 1.0621, 1.0472],
    2025: [1.0356, 1.0413, 1.0813, 1.1232, 1.1274, 1.1534, 1.1671, 1.1647, 1.1739, 1.1641, 1.1558, 1.1710],
    2026: [1.1744, 1.1824, 1.1557, 1.1697, 1.1681, 1.1516, 1.1423, 1.1594, 1.1505, 1.1198, 1.1086],
}

# PSV, media mensile
# 2019-2020: €/MWh (GME, via lucegasfibra.it)
psv_mwh_2019_20 = {
    2019: [23.924, 20.522, 18.328, 18.637, 17.251, 14.225, 12.608, 11.525, 12.584, 12.863, 15.994, 14.712],
    2020: [13.184, 10.714, 10.06, 8.625, 6.568, 5.975, 6.43, 8.219, 11.456, 13.341, 13.908, 16.461],
}
# 2021-2025: €/Smc (Camera di commercio di Genova; dal 2024 coincide con la CMEM ARERA)
psv_smc = {
    2021: [0.213, 0.193, 0.195, 0.229, 0.270, 0.300, 0.378, 0.452, 0.666, 0.914, 0.861, 1.213],
    2022: [0.920, 0.871, 1.355, 1.072, 0.961, 1.098, 1.849, 2.498, 1.962, 0.835, 0.975, 1.247],
    2023: [0.724, 0.608, 0.498, 0.475, 0.364, 0.354, 0.336, 0.355, 0.396, 0.464, 0.455, 0.388],
    2024: [0.333, 0.297, 0.307, 0.326, 0.352, 0.386, 0.378, 0.433, 0.415, 0.436, 0.482, 0.509],
    2025: [0.533, 0.566, 0.455, 0.402, 0.403, 0.418, 0.392, 0.381, 0.373, 0.354, 0.349, 0.328],
}
# 2026: €/MWh, componente CMEM,m ARERA (media mensile PSV day ahead)
psv_mwh_2026 = [37.75, 35.21, 52.12, 46.01, 46.89, 47.18, 56.69, 64.15, 78.80, 88.36, 90.12]
SMC_TO_MWH = 3.6 / 0.03852

def flat(d):
    out = []
    for y in sorted(d):
        out += d[y]
    return out

hh = flat(hh_rows); ttf = flat(ttf_rows); fx = flat(fx_rows)
psv = flat(psv_mwh_2019_20) + [v * SMC_TO_MWH for v in flat(psv_smc)] + psv_mwh_2026
# Valori Arera (CMEM,m in €/MWh) verificati sui comunicati originali: sostituiscono quelli ricavati dai €/Smc arrotondati
ARERA = {"2025-08": 35.5968, "2025-10": 33.0532, "2025-11": 32.5892}
for k, v in ARERA.items(): psv[MONTHS.index(k)] = v
assert len(hh) == len(ttf) == len(fx) == len(psv) == len(MONTHS), (len(hh), len(ttf), len(fx), len(psv), len(MONTHS))

def it(v, dec=2):
    return f"{v:.{dec}f}".replace(".", ",")

rows = ["Mese;TTF (€/MWh);PSV (€/MWh);Henry Hub (€/MWh);Cambio USD per EUR;Nota"]
for i, mth in enumerate(MONTHS):
    t = ttf[i] / fx[i] / MMBTU_MWH
    h = hh[i] / fx[i] / MMBTU_MWH
    note = ""
    if mth == "2026-11":
        note = "TTF di novembre da Banca Mondiale (dato FMI non ancora diffuso); cambio provvisorio"
    rows.append(";".join([mth, it(t), it(psv[i]), it(h), it(fx[i], 4), note]))
open(os.path.join(OUT, "prezzi-gas.csv"), "w", encoding="utf-8").write("\n".join(rows) + "\n")

# Bolletta gas, utente tipo ARERA (servizio di tutela della vulnerabilità, 1.100 Smc/anno), c€/Smc
bol = [
    "Periodo;Approvvigionamento del gas;Vendita al dettaglio;Trasporto e gestione del contatore;Oneri di sistema;Imposte;Totale;Consumo annuo (Smc);Nota",
    "Novembre 2025;37,54;6,02;24,81;4,98;31,32;104,67;1100;Imposte calcolate per differenza dal totale",
    "Novembre 2026;98,96;5,83;27,25;4,98;41,99;179,01;1100;",
]
open(os.path.join(OUT, "bolletta-gas.csv"), "w", encoding="utf-8").write("\n".join(bol) + "\n")

# Istat, beni energetici NIC: variazione tendenziale di novembre
ist = [
    "Mese;Beni energetici (var. % annua);Nota",
    "Novembre 2022;67,6;Dato definitivo",
    "Novembre 2023;-24,4;Dato definitivo",
    "Novembre 2024;-5,5;Dato definitivo",
    "Novembre 2025;-4,2;Dato definitivo",
    "Novembre 2026;32,4;Dato provvisorio",
]
open(os.path.join(OUT, "energetici-novembre.csv"), "w", encoding="utf-8").write("\n".join(ist) + "\n")

det = [
    "Voce;Var. % annua;Gruppo;Icona",
    "Gas, mercato tutelato;63,6;Regolamentati;flame",
    "Elettricità, mercato tutelato;60,2;Regolamentati;bulb",
    "Gas, mercato libero;42,1;Non regolamentati;flame",
    "Gasolio per riscaldamento;41,3;Non regolamentati;radiator",
    "Elettricità, mercato libero;38,4;Non regolamentati;bulb",
    "Gasolio per mezzi di trasporto;32,0;Non regolamentati;pump",
    "Benzina;14,9;Non regolamentati;pump",
]
open(os.path.join(OUT, "energetici-dettaglio-nov2026.csv"), "w", encoding="utf-8").write("\n".join(det) + "\n")

# controlli
import math
pk = max(range(len(MONTHS)), key=lambda i: ttf[i] / fx[i] / MMBTU_MWH)
print("picco TTF", MONTHS[pk], round(ttf[pk] / fx[pk] / MMBTU_MWH, 2))
for m in ["2025-11", "2026-03", "2026-10", "2026-11"]:
    i = MONTHS.index(m)
    t = ttf[i] / fx[i] / MMBTU_MWH; h = hh[i] / fx[i] / MMBTU_MWH
    print(m, "TTF", round(t, 2), "PSV", round(psv[i], 2), "HH", round(h, 2), "rapporto", round(t / h, 1))
cum = 1
for v in [67.6, -24.4, -5.5, -4.2, 32.4]:
    cum *= 1 + v / 100
print("cumulata nov21-nov26", round((cum - 1) * 100, 1))
print("spesa annua", 104.67 * 11, 179.01 * 11, (179.01 - 104.67) * 11)
