# Energia e Gnl – dataviz Radar QN

Pagina indice con anteprime e codici per il CMS: https://antoniodelprete10-cloud.github.io/energia/

| Dataviz | Indirizzo |
|---|---|
| Il viaggio del gas liquefatto | https://antoniodelprete10-cloud.github.io/energia/viaggio-gnl/ |
| 2A · Dagli Stati Uniti il 72% del Gnl importato dall'Italia | https://antoniodelprete10-cloud.github.io/energia/planisfero/ |
| 2B · Dal gas russo al Gnl americano: come sono cambiate le forniture italiane | https://antoniodelprete10-cloud.github.io/energia/sostituzione/ |
| 2C · Agli Stati Uniti il 63% della spesa europea per il Gnl | https://antoniodelprete10-cloud.github.io/energia/dipendenza/ |
| 4A · In Italia il gas costa quasi dieci volte più che negli Usa | https://antoniodelprete10-cloud.github.io/energia/ottovolante/ |
| 4B · Per la famiglia tipo vulnerabile la bolletta del gas sale del 71% | https://antoniodelprete10-cloud.github.io/energia/bolletta/ |
| 4C · L'energia costa il 52% in più rispetto a novembre 2021 | https://antoniodelprete10-cloud.github.io/energia/inflazione/ |
| Gli stoccaggi europei | https://antoniodelprete10-cloud.github.io/energia/stoccaggi/ |

## Struttura
- `assets/` – stile e script Radar (radar.css, radar.js, icone.js, embed.js, embed.min.js)
- `data/` – CSV sorgente (separatore `;`, virgola decimale)
- `scripts/` – script Python che ricostruiscono i CSV dalle fonti, con le conversioni dichiarate
- una cartella per dataviz con `index.html`

## Fonti
- 2A, 2B: Eurostat, importazioni mensili di gas naturale (nrg_ti_gasm) e annuali per origine (nrg_ti_gas); Edison, Arera
- 2C: Eurostat, comunicati trimestrali e Statistics Explained sulle importazioni di prodotti energetici; Commissione europea
- 4A: Arera (CMEM), Camera di commercio di Genova e Gme (PSV); FMI e Banca Mondiale (TTF); EIA (Henry Hub); Federal Reserve (cambio)
- 4B: Arera, prezzo di riferimento per il cliente tipo del Servizio di tutela della vulnerabilità
- 4C: Istat, prezzi al consumo
- Stoccaggi: Gas Infrastructure Europe, Agsi+ (dati del 6 dicembre 2026 tramite Voltstack)
- Mappa: Natural Earth via world-atlas (cdn.jsdelivr.net)

## Snippet per il CMS
L'iframe di ogni dataviz va seguito dallo script di `assets/embed.min.js` (inline, già con l'origine https://antoniodelprete10-cloud.github.io): i codici completi sono nella pagina indice
