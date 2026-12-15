# Aquisição observada

Os endpoints IBGE, SIDRA, GeoFTP, OSM e Overpass foram bloqueados. Os arquivos regionais Citylines.co e os recortes do IBGE publicados em GitHub foram recebidos e verificados.

| Fonte | Bytes | SHA-256 |
|---|---:|---|
| MOVE-01-ALT | 1.891.817 | `dbaf27769eb9bc847043872b41490eafd84fcb78d807690ca0f3757713f7f347` |
| MOVE-04-9514 | 75.833 | `29d7c5f8f2b4793a500706ddac080a151a83b47c0cb8b40638ff5896685b625c` |
| MOVE-04-HIST | 106.600 | `6bbb66f232afa190414139bfa1e8652ee7d1b014273b37c8a3abda911d847460` |
| MOVE-05-STATIONS | 144.430 | `783a4aff10ced6d892d24d1d0f8324d58d24f05182f3f8f68fb416bd4a412c6e` |
| MOVE-05-LINES | 208.847 | `d774323c5d363f0eed54d9c438b04ddbf0d7749eba74bc707c8b3626609a49af` |
| MOVE-02-SAMPLE | 351.936 | `05ed5a4b97bbf520b3e8a53b6ec24bfe37275e512e0454256e4e712413f0d48c` |

Na continuação, 887.646 bytes foram transferidos em arquivos novos. O limite de 300 MB por execução foi respeitado. A malha CC0 de 1.891.817 bytes veio do cache validado. Em uma aquisição limpa com as mesmas fontes, os seis arquivos somam 2.779.463 bytes.

Reproduza com `python -m move.cli acquire`. Consulte [catálogo, licenças e cadeia de origem](../docs/DATA_SOURCES.md).
