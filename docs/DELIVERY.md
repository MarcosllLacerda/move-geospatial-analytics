# Relatório de entrega · Move Geospatial Analytics

**Estado.** Plataforma funcional em DEMO e atlas territorial em REAL PARTIAL. A investigação científica metropolitana sobre desigualdade e acessibilidade permanece aberta enquanto as séries demográficas, setores, estações e redes reais estiverem indisponíveis.

| Item | Resultado |
|---|---|
| Arquitetura | Bronze com cache e manifesto; Silver GeoParquet métrico; Gold tabular e análises sob demanda; FastAPI; React/MapLibre |
| Tecnologias | GeoPandas, Shapely, PyProj, PyArrow, DuckDB tabular, H3, NetworkX, NumPy/SciPy, scikit-learn, React, TypeScript, Vite, Playwright e Jupyter |
| Real parcial | 39 municípios, 39 polígonos, 0 reparos, 7.947,78 km² de área calculada; referência cronológica da malha desconhecida |
| Origem real | Geodata BR/IBGE, CC0, revisão 56dca53e56a8082a2d388c9b7f0464c708f6e5d9, 645 registros estaduais, 1.891.817 bytes recebidos, recorte reconciliado |
| Ausências reais | Setores e população censitária, estações e linhas em operação, nós/arestas de pedestres, renda e uso do solo |
| DEMO | 6 territórios, 24 setores, 21.060 residentes artificiais no período sintético de 2022, 7 estações, 2 linhas, grafo ferroviário com 7 nós e 5 arestas |
| Interface | Dez módulos, medidas de área/distância, mapa interativo, exportações HTML/CSV/GeoJSON/GeoParquet e catálogo |
| Qualidade | Testes Python, navegador e notebooks executados localmente; métricas industriais de produção ainda não estimadas |
| Branch candidata | `feat/move-geospatial` para revisão contra `main` |

## Evidências e reprodução

- [Fontes, URLs, períodos e licenças](DATA_SOURCES.md), [aquisição](../reports/DATA_ACQUISITION.md), [qualidade e reconciliação](../reports/DATA_QUALITY.md) e [limites de armazenamento](../reports/STORAGE_BUDGET.md).
- [Demografia](../reports/DEMOGRAPHIC_FINDINGS.md), [cobertura](../reports/TRANSPORT_COVERAGE.md), [sensibilidade](../reports/SENSITIVITY_ANALYSIS.md), [acessibilidade](../reports/ACCESSIBILITY_ANALYSIS.md), [H3/MAUP](../reports/H3_AND_MAUP.md), [Moran e LISA](../reports/SPATIAL_AUTOCORRELATION.md), [desigualdade e associação](../reports/SPATIAL_INEQUALITY.md), [agrupamento](../reports/TERRITORIAL_CLUSTERING.md), [redes](../reports/NETWORK_ANALYSIS.md) e [cenários](../reports/LOCATION_ALLOCATION.md).
- [Resultados da validação](VALIDATION.md), [benchmark local](../reports/PERFORMANCE_BENCHMARK.md), [instruções Windows/Linux](../README.md), [reprodução](../reports/REPRODUCIBILITY.md) e [auditoria](TECHNICAL_AUDIT.md).
- [Captura real parcial](screenshots/real-partial-overview.png), [captura DEMO](screenshots/01-overview.png) e [captura móvel](screenshots/01-overview-mobile.png). A pasta contém capturas dos dez módulos em DEMO e capturas adicionais do atlas real.

## Escopo restante

- Confirmar a publicação primária da composição da RMSP e a referência temporal e acurácia da malha municipal.
- Automatizar aquisição e processamento de malhas censitárias, agregados, séries anteriores, estações, redes e uso do solo. Validar operação das estações e os recortes locais de caminhada.
- Completar descoberta de arquivos nas fontes, retomada de transferência, atualização programada, benchmarks frios e validação de memória nativa.
- Validar a extensão oficial DuckDB Spatial, ampliar GeoParquet/SQL e avaliar dbt se houver mais transformações tabulares independentes.
- Ampliar regressão, testes de estabilidade de clustering, análise espacial real, inferência de robustez, modos de serviço ferroviário e cenários de demanda.
- Completar auditoria de acessibilidade visual e validação no QGIS e Power BI Desktop. Os relatórios entregues usam HTML e arquivos analíticos; PDF e PBIX não foram produzidos.
