# Benchmark local

Fixture DEMO, 24 setores, 7 estações, 5 repetições, Python 3.12.14, Linux x86-64 e 5 CPUs visíveis.
Versões: duckdb 2.0.0, geopandas 1.2.1, shapely 2.2.0, h3 4.5.1.
Cache aquecido e sistema operacional sem limpeza de cache. O pico observado por tracemalloc é memória Python alocada durante o teste; exclui buffers nativos.

| Operação | Mediana (ms) | Mín.–máx. (ms) | Pico Python (bytes) |
|---|---:|---:|---:|
| process_cache_hit | 71.812 | 68.328–108.519 | 393819 |
| load_geoparquet | 6.91 | 6.508–8.469 | 33784 |
| point_in_polygon | 11.017 | 10.712–12.465 | 61985 |
| buffer_overlay | 10.467 | 9.931–10.923 | 56034 |
| duckdb_aggregate | 0.382 | 0.352–0.925 | 64 |
| h3_resolution8 | 22.678 | 22.276–23.991 | 71999 |
| walking_route | 0.676 | 0.648–1.992 | 47889 |
| moran_999 | 21.617 | 21.273–22.07 | 797024 |
| asgi_health | 8.283 | 6.918–8.797 | 92089 |

Reproduza com `python -m scripts.benchmark --repeat 5`. O teste ASGI é local, sem rede. Aquisição fria e tempo até renderização do mapa não foram cronometrados neste ensaio.
