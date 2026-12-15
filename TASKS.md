# Estado das frentes

| Frente | Estado | Evidência |
|---|---|---|
| Inspeção, especificação e documentação persistente | Concluída | SPECIFICATION.md, arquitetura, relatórios, auditoria e trilha |
| Aquisição e armazenamento | Parcialmente concluída | Fallback CC0, SHA, cache, limites, testes; descoberta, retomada e automação das demais fontes pendentes |
| Fontes oficiais prioritárias | Bloqueada nesta instância | Proxy respondeu 403 para serviços IBGE/SIDRA, Overpass e ALESP |
| ETL, SQL tabular, qualidade e mapa real | Concluída para limites municipais | 39 códigos reconciliados, GeoParquet e atlas validados |
| DuckDB Spatial | Bloqueada nesta instância | Extensão oficial indisponível; operações executadas com GeoPandas |
| Ciência espacial e cenários | Parcialmente concluída | Experimentos reproduzidos em DEMO; cobertura e inferências reais pendentes |
| API e dez módulos | Parcialmente concluída | Fluxos testados em DEMO; disponibilidade real limitada pelo catálogo |
| Qualidade, notebooks, benchmarks e capturas | Concluída no recorte documentado | docs/VALIDATION.md e reports/ |
| QGIS e Power BI Desktop | Não iniciada (execução) | Integrações e reprodução documentadas |
| CI | Configurada | Execução remota depende do evento no GitHub |
