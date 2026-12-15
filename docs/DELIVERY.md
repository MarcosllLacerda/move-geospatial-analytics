# Relatório de entrega · integração real parcial

A primeira versão entregou DEMO e uma malha real de 39 municípios. A continuação associou três censos municipais, estações e segmentos físicos de referência e 200 setores amostrais. A arquitetura Bronze, Silver, Gold, FastAPI e React/MapLibre foi preservada.

| Frente | Resultado observado |
|---|---|
| Demografia | 17.878.703 residentes em 2000, 19.683.975 em 2010 e 20.731.920 em 2022. Os 39 municípios reconciliam nos três anos. Crescimento de 5,32% de 2010 a 2022. |
| Malha | 39 municípios, 0 reparos, área poligonal 7.947,78 km². Geodata BR/IBGE CC0 sem data de referência. A densidade usa esse denominador calculado. |
| Trilhos | 269 pontos brutos, 204 ferroviários, 3 registros consolidados, 201 pontos mapeados, 197 com município e 169 elegíveis em 20 municípios. Segmentos físicos documentam 13 linhas no corte de 31/12/2025. |
| Cobertura de área | 1,61% em 500 m, 5,07% em 1.000 m e 12,10% em 2.000 m. União de buffers reconciliada por município. |
| Cobertura populacional | Amostra de 200 setores e 95.326 residentes em Água Rasa e Alto de Pinheiros. Ponderação areal em 1.000 m estimou 17,60% na amostra. Estimativa municipal e metropolitana permanece indisponível. |
| H3 e MAUP | 169 estações conservadas nas resoluções 7–9. Alocação por área conserva a população da amostra nos três níveis e permite comparação com os setores. |
| Estatística | Moran I da densidade = 0,333 com Queen, pseudo p = 0,003, 999 permutações. Clustering k=3 obteve Silhouette 0,694 e avaliação de estabilidade. Regressão exploratória retornou R² = 0,311 e heterocedasticidade. |
| Simulação | Um candidato hipotético no raio de 1.000 m acrescentou 2,65 km² de área coberta. Objetivo espacial e resultados identificados em km². |
| Redes | Geometrias físicas disponíveis. Grafo operacional, rotas de caminhada e isócronas reais aguardam fontes verificadas. DEMO segue funcional nesses módulos. |
| DuckDB | Agregações tabulares verificadas. Extensão oficial Spatial indisponível no ambiente. Operações espaciais executadas com GeoPandas/Shapely. |
| Interface e exportação | Seta SVG no atlas, camadas reais e controles nos módulos elegíveis, catálogos com proveniência, HTML/CSV/GeoJSON/GeoParquet com referência de execução. |
| Portfólio | Fluxo de engenharia e análise territorial reproduzível. As conclusões publicáveis permanecem condicionadas à referência das fontes, ao recorte histórico e ao universo da amostra. |

## Evidências

- [Fontes oficiais, alternativas, licenças e datas](DATA_SOURCES.md), [SHA-256 e bytes](../reports/DATA_ACQUISITION.md), [qualidade](../reports/DATA_QUALITY.md) e [limites](../reports/STORAGE_BUDGET.md).
- [Demografia](../reports/DEMOGRAPHIC_FINDINGS.md), [cobertura](../reports/TRANSPORT_COVERAGE.md), [acessibilidade](../reports/ACCESSIBILITY_ANALYSIS.md), [sensibilidade](../reports/SENSITIVITY_ANALYSIS.md), [H3/MAUP](../reports/H3_AND_MAUP.md).
- [Moran e LISA](../reports/SPATIAL_AUTOCORRELATION.md), [desigualdade e regressão](../reports/SPATIAL_INEQUALITY.md), [clustering](../reports/TERRITORIAL_CLUSTERING.md), [redes](../reports/NETWORK_ANALYSIS.md), [cenários](../reports/LOCATION_ALLOCATION.md).
- [Validação](VALIDATION.md), [benchmark](../reports/PERFORMANCE_BENCHMARK.md), [reprodução](../reports/REPRODUCIBILITY.md), [Windows/Linux](../README.md) e [QGIS/Power BI](INTEGRATIONS.md).
- [Atlas real](screenshots/real-partial-overview.png), [demografia](screenshots/real-partial-demography.png), [mobilidade](screenshots/real-partial-mobility.png), [cobertura](screenshots/real-partial-accessibility.png), [estatística](screenshots/real-partial-spatial-statistics.png), [catálogo](screenshots/real-partial-catalog.png) e [mobile](screenshots/real-partial-mobile.png).

As pendências incluem malha e áreas oficiais de referência conhecida, população setorial integral, topologia operacional ferroviária, redes de pedestres, extensão Spatial, licenças de exportação setorial e camada de uso do solo. Os domínios bloqueados e os efeitos científicos estão na [auditoria](TECHNICAL_AUDIT.md). A branch `feat/move-geospatial` é revisada no [PR #1](https://github.com/MarcosllLacerda/move-geospatial-analytics/pull/1).

## Verificação pré-merge

O recálculo independente confirmou os valores populacionais, os três raios de cobertura, Moran, Silhouette e o diagnóstico de heterocedasticidade. O laboratório agora invalida resultados quando o raio muda, e os testes visuais conferem valores em vez de apenas conferir as legendas. Veja [achados e limitações](TECHNICAL_AUDIT.md) e [comandos](VALIDATION.md). A recomendação é apresentar como estudo de portfólio REAL PARTIAL, com as ressalvas de cobertura, época e licenciamento acima.
