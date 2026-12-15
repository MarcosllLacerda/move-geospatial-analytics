# Orçamento de armazenamento

| Rubrica | Bytes medidos | Limite padrão quando aplicável |
|---|---:|---:|
| Maior arquivo de origem | 1.891.817 | 50 MB |
| Novas transferências da continuação | 887.646 | 300 MB/execução |
| Fontes adquiridas. conteúdo sem compactação HTTP | 2.779.463 | — |
| Bronze. incluindo cache e manifesto | 2.790.328 | — |
| Silver do perfil real ativo | 215.147 | — |
| Gold do perfil real ativo | 33.720 | — |
| Perfis processados. incluindo revisões | 1.822.085 | 200 MB |
| Dados totais. incluindo notebooks locais | 4.682.566 | 1 GB |
| Dados DEMO materializados versionados | 0 | 25 MB |

| Exportação | Bytes |
|---|---:|
| GEOJSON | 111.959 |
| GEOPARQUET | 83.032 |
| CSV | 14.361 |
| HTML | 3.953 |

As respostas geográficas medidas ficam abaixo de 5 MB. Bronze usa CSV e GeoJSON sem compactação externa, por isso o tamanho descomprimido é igual ao desses arquivos. GeoParquet usa compressão interna. DuckDB tabular roda em memória, com zero bytes de banco persistente. O comando `python -m move.cli storage` mede o estado atual.
