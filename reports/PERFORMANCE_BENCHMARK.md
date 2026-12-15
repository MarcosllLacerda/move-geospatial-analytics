# Benchmark local

## REAL PARTIAL

Python 3.12.14, Linux-6.18.64-x86_64-with-glibc2.41, 5 CPUs visíveis. 5 repetições, 39 territórios, 200 setores e 169 estações. Cache aquecido.

| Operação | Mediana (ms) | Mín.–máx. (ms) | Pico Python (bytes) |
|---|---:|---:|---:|
| process_cache_hit | 1199.826 | 1038.511–2946.555 | 2689496 |
| load_geoparquet | 15.36 | 10.613–65.426 | 69640 |
| point_in_polygon | 34.483 | 14.232–509.828 | 109842 |
| duckdb_aggregate | 0.781 | 0.394–2.16 | 88 |
| moran_999 | 151.233 | 85.636–211.624 | 1090410 |
| asgi_health | 91.818 | 20.368–128.205 | 97393 |
| h3_resolution8 | 320.097 | 254.882–430.919 | 111706 |
| population_buffer_overlay | 409.558 | 209.876–651.433 | 170721 |
| territorial_buffer_overlay | 174.688 | 152.777–247.123 | 405906 |
| asgi_territorial_cache_hit | 66.259 | 30.031–83.23 | 534670 |

## DEMO

Python 3.12.14, Linux-6.18.64-x86_64-with-glibc2.41, 5 CPUs visíveis. 5 repetições, 6 territórios, 24 setores e 7 estações. Cache aquecido.

| Operação | Mediana (ms) | Mín.–máx. (ms) | Pico Python (bytes) |
|---|---:|---:|---:|
| process_cache_hit | 106.42 | 80.109–307.017 | 404252 |
| load_geoparquet | 40.979 | 19.433–80.715 | 32074 |
| point_in_polygon | 13.997 | 9.915–21.844 | 66528 |
| duckdb_aggregate | 0.624 | 0.508–1.513 | 64 |
| moran_999 | 31.568 | 21.566–41.403 | 375506 |
| asgi_health | 33.883 | 17.773–55.621 | 92600 |
| h3_resolution8 | 64.097 | 38.255–92.51 | 81096 |
| population_buffer_overlay | 12.443 | 12.139–12.732 | 58949 |
| walking_route | 1.299 | 1.141–3.483 | 47889 |

A memória é o pico de alocações rastreadas por tracemalloc. As medições excluem buffers nativos, aquisição fria e tempo de renderização. Reproduza com `python -m scripts.benchmark --mode REAL_PARTIAL` e `--mode DEMO`.
