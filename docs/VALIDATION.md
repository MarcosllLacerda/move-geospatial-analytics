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

## Rodada pré-merge

- `python -m scripts.audit_real` e `MOVE_TEST_REAL=1 python -m pytest -q` usam os dados processados disponíveis localmente. A primeira verificação é complementar à CI offline.
- `npm --prefix web run build` seguido de `npm test` em `web/`, com os servidores DEMO e REAL PARTIAL e `MOVE_REAL_URL`, exercita o desktop, o mobile e o ciclo de edição de cenários. `MOVE_CAPTURES=1` salva as capturas.
- `python -m scripts.benchmark --mode REAL_PARTIAL` repetiu cinco medições. Medianas observadas de 8,61 ms na leitura GeoParquet, 17,21 ms na junção espacial e 37,91 ms em Moran. As medições são locais com cache aquecido.
- Armazenamento observado de 4.682.479 bytes, com 1.822.085 processados. Maior arquivo fonte de 1.891.817 bytes e seis fontes com 2.779.463 bytes ao todo. A aplicação usa limite de 5 MB para resposta geográfica. O repositório mantém geradores de DEMO, sem versionar o cache de dados.

Na auditoria final foram aprovados 25 testes Python, 7 Playwright e as 12 execuções de notebook. O Chromium percorreu os dez módulos em 1440 px e 390 px. As capturas mobile de cada módulo estão em `docs/screenshots/mobile-*.png`. O build TypeScript/Vite e a verificação de dependências npm de produção passaram. Os casos controlados da suíte incluem destinos de aquisição, redirecionamentos, limites, caminhos em ZIP, validação de cenários, exportação e ausência de fallback sintético no perfil real.
