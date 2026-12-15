# Fontes e cobertura

| Dataset | Fonte e escopo | Estado |
|---|---|---|
| MOVE-01 | [IBGE API de Malhas v3](https://servicodados.ibge.gov.br/api/docs/malhas?versao=3), recorte estadual consultado | HTTP 403 no proxy |
| MOVE-01-ALT | [Geodata BR](https://github.com/tbrugz/geodata-br/tree/56dca53e56a8082a2d388c9b7f0464c708f6e5d9), limites municipais IBGE distribuídos em GeoJSON por UF | 645 polígonos brutos, 39 códigos metropolitanos selecionados. CC0 1.0 na distribuição. Data de referência da malha não informada |
| MOVE-02 | [Malhas territoriais e censitárias do IBGE](https://www.ibge.gov.br/geociencias/organizacao-do-territorio/malhas-territoriais.html) | Nenhum recorte censitário adquirido e validado |
| MOVE-03 | [Censo 2022](https://www.ibge.gov.br/estatisticas/sociais/populacao/22827-censo-demografico-2022.html) | Dicionário e agregados por setor pendentes |
| MOVE-04 | [SIDRA 4714](https://sidra.ibge.gov.br/tabela/4714), 39 códigos, população residente de 2022 | HTTP 403 no proxy. Censos 2000/2010 e estimativas anuais pendentes |
| MOVE-05/06 | [Overpass](https://overpass-api.de/api/interpreter) e [OpenStreetMap](https://www.openstreetmap.org/copyright), ODbL | Overpass bloqueado. Estações em operação e redes de pedestres pendentes |
| MOVE-07 | [MapBiomas Brasil](https://brasil.mapbiomas.org/), complementar | Recorte municipal ainda não adquirido |
| DEMO-01 | Gerador `move/demo.py`, geometria projetada e observações artificiais | Executado; código e fixture sob MIT |

A composição foi registrada pelos códigos de `move/sources.py`, com referência ao art. 3º da [LC paulista 1.139/2011](https://www.al.sp.gov.br/repositorio/legislacao/lei.complementar/2011/lei.complementar-1139-16.06.2011.html). Os 39 códigos foram encontrados no arquivo bruto. A consulta à publicação primária da ALESP retornou 403 nesta instância. O arquivo alternativo usa alguns nomes históricos, por exemplo Embu, padronizado como Embu das Artes na interface.
