# Estado das frentes

| Frente | Estado | Evidência |
|---|---|---|
| População municipal e histórica | Validada | 39 códigos em 2000, 2010 e 2022. Conferência cruzada de 2022 |
| Estações e segmentos físicos | Validada no recorte histórico | 204 registros ferroviários, 3 consolidações, 13 linhas documentadas, 169 pontos elegíveis |
| Cobertura territorial | Validada | União e reconciliação em 500, 1.000 e 2.000 m |
| Cobertura populacional | Parcial | 200 setores amostrais de São Paulo. Sem estimativa municipal ou metropolitana |
| Estatística espacial e cenários | Validada no recorte | Moran, LISA, Gi*, perfis, associação e simulações territoriais |
| Base municipal oficial 2022 e áreas oficiais | Bloqueada nesta instância | IBGE, GeoFTP e ALESP bloqueados. Malha CC0 sem data permanece ativa |
| Grafo ferroviário operacional e rede de pedestres | Bloqueada | Segmentos físicos disponíveis. Topologia operacional sem confirmação. Overpass e OSM API bloqueados |
| DuckDB Spatial | Bloqueada | Extensão oficial indisponível, GeoPandas/Shapely com DuckDB tabular |
| Uso e cobertura do solo | Pendente | Sem recorte integrado |
| Interface, notebooks, Docker e CI | Validação registrada | Comandos e resultados em docs/VALIDATION.md |
| QGIS e Power BI Desktop | Integrações documentadas | Sem execução nos aplicativos externos |

- Auditoria pré-merge executada sobre 7298901. Resultados reproduzíveis em `scripts/audit_real.py`. Verificações de filtros e invalidação de cenário integradas à suíte.
