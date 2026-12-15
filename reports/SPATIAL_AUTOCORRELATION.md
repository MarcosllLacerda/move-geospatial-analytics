# Autocorrelação municipal

| Indicador | Pesos | Moran I global | Pseudo p | Observações |
|---|---|---:|---:|---:|
| Densidade 2022 | Queen | 0,33255 | 0,003 | 39 |
| Densidade 2022 | 4 vizinhos próximos | 0,54978 | 0,002 | 39 |
| Cobertura territorial de 1.000 m | Queen | 0,28597 | 0,004 | 39 |

A densidade usa a área poligonal de referência desconhecida. Usaram-se 999 permutações, seed 35 e zero ilhas nos dois pesos da densidade. LISA aplica Benjamini–Hochberg aos resultados locais. Getis–Ord Gi* é exploratório com aproximação normal e teste múltiplo. A magnitude varia com a matriz de pesos. Reproduza com o notebook 07 ou `/api/v1/spatial-statistics`.
