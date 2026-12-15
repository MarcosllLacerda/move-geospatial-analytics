# QGIS e Power BI

## QGIS

Baixe GeoJSON ou GeoParquet em Relatórios. Importe os limites como camada vetorial; use EPSG:31983 para medidas e confira os atributos no painel de propriedades. Em DEMO, abra adicionalmente `silver/stations.parquet` e `silver/tracts.parquet` do perfil ativo com uma versão GDAL que ofereça o driver Parquet. Para reproduzir cobertura, reprojete, aplique buffer dissolvido às estações e cruze com os setores. O QGIS Desktop não foi executado nesta validação.

## Power BI

Carregue o CSV de indicadores e trate `id` como texto. Em DEMO, carregue `history.json` como fato 1:N ligado à dimensão territorial por `id`; o par id/ano identifica a observação. Use segmentadores de ano e perfil. Densidade de uma seleção agrega numeradores e denominadores:

```dax
Densidade = DIVIDE(SUM(Indicadores[population]), SUM(Indicadores[area_km2]))
```

Geometrias ficam nos formatos GIS. O Power BI Desktop não foi executado e nenhum PBIX foi produzido.
