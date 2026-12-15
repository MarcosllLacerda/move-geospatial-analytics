# QGIS e Power BI

## QGIS

1. Gere REAL PARTIAL conforme o README e obtenha o ID em `/api/v1/metadata`.
2. Abra `data/profiles/real_partial/<id>/silver/territories.parquet` e `stations.parquet` com uma versão GDAL que leia GeoParquet. Consulte `manifest.json` junto ao diretório `silver` para a atribuição e o checksum. A interface também exporta municípios em GeoJSON.
3. Para a simbologia de população municipal, carregue [População municipal QML](qgis/population.qml) nas propriedades da camada. Use EPSG:31983 para medidas. Filtre `eligible = TRUE` para replicar os 169 pontos do recorte e use o campo `territorial_match` para conferir associações.
4. Faça buffer de 1.000 m, dissolva, interseccione com municípios e calcule a área em km². Compare com `/api/v1/territorial-coverage?meters=1000`. A aplicação utiliza 24 segmentos por quadrante para aproximar o círculo.

A análise usa Citylines.co via Sampa 4u (ODbL 1.0 / DbCL 1.0) e limites IBGE via Geodata BR (CC0). Os setores experimentais ficam no perfil local com atribuição ao IBGE. QGIS Desktop não foi executado nesta validação.

## Power BI

Carregue o CSV de indicadores exportado no módulo Relatórios. Trate `id` como texto e use-o na dimensão Município. A série do endpoint `/api/v1/population` disponibiliza `rows` com chave composta `id` + `year`. Crie relacionamento de um município para muitas observações. Use uma dimensão Censo ou um filtro de ano e preserve o campo `source`. Para cobertura territorial, a rota `territorial-coverage` fornece `rows` por município. Acrescente o parâmetro de raio e modele o fato por município e raio, sem somar o mesmo município entre raios.

```dax
Densidade 2022 = DIVIDE(SUM(Indicadores[population]), SUM(Indicadores[area_km2]))
Estacoes por 100 mil = 100000 * DIVIDE(SUM(Indicadores[stations]), SUM(Indicadores[population]))
```

Os denominadores usam a população 2022 e a geometria poligonal do recorte. A cobertura populacional experimental possui universo setorial próprio. Power BI Desktop não foi executado e nenhum PBIX foi criado.
