# Dicionário

| Artefato | Chave | Campos centrais |
|---|---|---|
| Silver territories | id | Código IBGE textual, população de 2022 quando presente, geometria métrica e área poligonal km² |
| Silver tracts | id | CD_SETOR IBGE de 15 dígitos, territory_id N:1, observação de população v0001, distrito, referência, geometria e área. DEMO usa códigos fictícios |
| Silver stations | id | ID Citylines.co, source_ids preservados, longitude/latitude no mapa, modalidade, linhas da fonte, condição histórica, elegibilidade e associação municipal |
| Silver lines | id | Segmento físico de referência, linha da fonte e geometria recortada |
| Gold indicators | id | População e fonte, área km², densidade hab./km², participação, crescimentos, ranking, estações elegíveis por km² e por 100 mil moradores |
| Gold history | id + year | Censo ou observação sintética, contagem e fonte |
| Gold connections | par de ids | Ligação explicitamente declarada em DEMO |
| H3 | endereço H3 | Estações elegíveis por célula ou população setorial fracionária alocada por área, conforme o endpoint |

A ausência é representada por null. Zero em estações significa ausência de registro elegível **no inventário e no recorte**, sem confirmação de ausência de infraestrutura. A densidade usa a área poligonal da malha alternativa. As contagens setoriais com `population_state` suprimido ou ausente não viram zero. A API conserva o universo e o ano em cada observação da série.
