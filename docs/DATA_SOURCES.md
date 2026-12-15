# Fontes e cobertura

| ID | Fonte e origem | Referência e licença | Resultado |
|---|---|---|---|
| MOVE-01 | [IBGE API de Malhas v3](https://servicodados.ibge.gov.br/api/docs/malhas?versao=3) e [malha SP 2022 no GeoFTP](https://geoftp.ibge.gov.br/organizacao_do_territorio/malhas_territoriais/malhas_municipais/municipio_2022/UFs/SP/SP_Municipios_2022.zip) | Malha oficial | Proxy 403 |
| MOVE-01-ALT | [Geodata BR](https://github.com/tbrugz/geodata-br/tree/56dca53e56a8082a2d388c9b7f0464c708f6e5d9) copia limites do IBGE | Data não informada, CC0 1.0 | 39 códigos filtrados de 645 feições estaduais |
| MOVE-04 | [IBGE SIDRA 4714](https://sidra.ibge.gov.br/tabela/4714) | Censo 2022 | API 403 |
| MOVE-04-9514 | [brpop](https://github.com/rfsaldanha/brpop/blob/08137ea140484da72f32e3232a6baf45ccc3156a/data-raw/ibge/SOURCES.md) documenta SIDRA 9514 | Censo 2022 revisado, MIT da distribuição com atribuição ao IBGE | 39 códigos e 20.731.920 residentes |
| MOVE-04-HIST | Mesmo repositório, SIDRA 202 | Censos 2000 e 2010, MIT da distribuição com atribuição ao IBGE | 39 códigos nos dois anos |
| MOVE-05-STATIONS / LINES | [Exportação Citylines.co publicada pelo Sampa 4u](https://github.com/Rafabs/SP-4-u-Web/tree/bd42923114de7b6a28958c8db420c453336b4957/public/data/map) | Snapshot publicado em 04/08/2026. Recorte histórico até 31/12/2025. ODbL 1.0 / DbCL 1.0 | 201 pontos consolidados e segmentos de 13 linhas documentadas no recorte |
| MOVE-02-SAMPLE | [UFABC Urbana](https://github.com/rafaelguerrae/ufabc-urbana/blob/650028a851ced337c015806a4f6244184fa87c16/data-pipeline/samples/ibge_setores.meta.json) recorta a malha IBGE com atributos | Censo 2022, EPSG:4674. Atribuição ao IBGE. Termos de redistribuição do espelho em revisão | 200 setores de Água Rasa e Alto de Pinheiros, população observada em todos |
| MOVE-02/03 | [IBGE Censo 2022](https://www.ibge.gov.br/estatisticas/sociais/populacao/22827-censo-demografico-2022.html), FTP e GeoFTP | Censo 2022 | Acesso direto bloqueado. GPKG estadual citado com aproximadamente 182 MB |
| MOVE-05/06 | [Overpass](https://overpass-api.de/) e [OSM API](https://api.openstreetmap.org/) | ODbL | Proxy 403, inclusive para recorte de pedestres de 0,002° por 0,002° |
| MOVE-07 | [MapBiomas](https://brasil.mapbiomas.org/) | Uso e cobertura da terra | Sem camada regional validada nesta continuação |

A composição metropolitana usa os códigos oficiais associados ao art. 3º da LC paulista 1.139/2011. A publicação da ALESP continuou inacessível no ambiente. Os 39 códigos da malha foram reconciliados nos três censos. A cópia [Plataformas Cidadania](https://github.com/Plataformas-Cidadania/perfil-osc-estatisticas/blob/54b91cca5389f8af4f4d48bf193a8c1718ed4275/data/Pop2022.csv) confirmou os mesmos 39 valores em 2022.

Seade, Ipeadata, Dados Abertos SP, Base dos Dados, GeoSampa, Metrô SP e CCM ARTESP retornaram 403 no proxy. O código do geobr estava acessível no GitHub. A distribuição Ipea da malha retornou 403. O CSV do GeoReDUS/CEM-USP encontrado descrevia indicadores. O SP Mapas oferecia geometrias antigas sem licença explícita no repositório. Esses candidatos não alimentam as análises.

Os [termos do Citylines.co](https://github.com/citylines/citylines/blob/86fe3957da5b812939bf6b811b333f2866addaac/api/config/locales/en.yml#L170) são a referência para licenciamento dos geodados. A licença MIT do Sampa 4u cobre o software, enquanto os geodados do Citylines.co permanecem sob ODbL/DbCL. A aplicação não inclui as bases brutas no Git. O catálogo local lista o arquivo, revisão, checksum, tamanho e data de aquisição.
