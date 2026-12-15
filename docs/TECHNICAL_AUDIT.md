# Auditoria técnica

| Gravidade | Achado | Evidência e resolução |
|---|---|---|
| Alto | Perfil científico real incompleto | IBGE/SIDRA, Overpass e ALESP retornaram 403 no proxy. O perfil REAL PARTIAL suporta análise de malhas. A UI mantém ausências visíveis e DEMO isolado. |
| Alto | Malha alternativa tem data desconhecida | O distribuidor oferece GeoJSON com licença CC0 e atribuição ao IBGE, sem referência cronológica explícita. Geometrias e 39 códigos foram verificados. Comparação com área oficial e harmonização com 2022 permanecem pendentes. |
| Médio | Regras de aquisição incompletas | Catálogo fechado, SHA e limites testados. Retomada por HTTP Range e descoberta dinâmica pendentes. O armazenamento histórico é cumulativo e tem teto. |
| Médio | DuckDB Spatial indisponível | O domínio oficial de extensões retornou 403. O SQL tabular foi observado; a consulta espacial e a reconciliação estão disponíveis para um ambiente com extensão oficial. GeoPandas/Shapely suportam a execução principal. |
| Médio | Análises experimentais têm hipóteses fortes | Ponderação areal uniforme, velocidade fixa por cenário, envoltórias e pesos espaciais distintos. Os resultados estão identificados nos relatórios e na interface. Clustering sem análise de estabilidade, regressão sem diagnósticos completos. |
| Médio | Uso multiusuário requer trabalho adicional | A superfície atual é local. Existe limite de corpo/resposta, validação de URLs e dados, sem autenticação, cotas por sessão ou revisão WCAG completa. |
| Baixo | Primeira compilação carregava worker inválido | A revisão no Chromium detectou que o elemento do mapa existia sem feições. O worker agora é empacotado e o teste exige feições presentes no canvas. |
| Baixo | Build Docker exigiu CA do ambiente e arquivos legíveis ao usuário | Montagem opcional do CA com BuildKit e cópia com permissões do usuário de execução. A verificação mantém TLS e os hashes de dependências. |
| Informativo | Performance medida em fixture | Benchmark local com cinco repetições e Python alocado. Não representa desempenho de produção. |

Os testes não cobrem cenários de fonte real com censos e redes, discrepâncias de fronteira com fontes oficiais, custo de renderização em produção, ou execução em QGIS e Power BI Desktop. Veja [Validação](VALIDATION.md) e [Reprodutibilidade](../reports/REPRODUCIBILITY.md).
