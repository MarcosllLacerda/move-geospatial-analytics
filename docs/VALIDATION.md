# Validação executada

| Verificação | Evidência |
|---|---|
| Ruff | `ruff check move tests scripts` aprovado |
| Pytest | `MOVE_TEST_REAL=1 python -m pytest -q` aprovou 25 testes. A CI usa 24 testes locais e pula uma integração opt-in. |
| Pipeline | Aquisição, novo processamento real e DEMO e reuso de cache executados. 39 chaves em 3 censos, 200 setores e 169 estações elegíveis. |
| Build | `npm --prefix web run build` aprovado com TypeScript e Vite. Há avisos de diretivas use client da biblioteca de consultas. |
| Playwright | Sete testes locais aprovados, cinco DEMO e dois com dados reais. Validação de rotas, feições renderizadas, filtros, cenário, exportação e telas de 390, 768, 1440 e 1920 px. A CI mantém os dois testes reais como opt-in. |
| Notebooks | 12 executados. 01–04 e 06–11 consultam dados reais parciais. 05 e 12 exercitam o DEMO. |
| Benchmarks | Cinco repetições por perfil sobre a mesma máquina, [séries medidas](../reports/PERFORMANCE_BENCHMARK.md). |
| Docker | Compose validado, imagem construída com CA do ambiente via secret BuildKit, contêiner validado por interface, saúde e cobertura em DEMO. O contêiner REAL PARTIAL montou o perfil processado em leitura e confirmou 169 estações elegíveis e 5,07% de cobertura territorial no raio de 1.000 m. |
| DuckDB Spatial | `python -m scripts.check_spatial_sql` não encontrou a extensão. O host oficial retornou 403. |
| QGIS e Power BI | XML da simbologia validado. Aplicativos desktop não executados. |

A validação do modo REAL integral depende dos critérios de cobertura. O estado da CI remota consta do [PR #1](https://github.com/MarcosllLacerda/move-geospatial-analytics/pull/1/checks).
