# MOVE GEOSPATIAL ANALYTICS
## Editorial Geospatial Intelligence
### Master Implementation Specification

# 01. MISSÃO

Desenvolva integralmente o projeto Move Geospatial Analytics neste repositório.

O Move será uma plataforma profissional de inteligência geoespacial, análise territorial, mobilidade urbana, acessibilidade e ciência de dados espaciais, fundamentada prioritariamente em dados públicos reais da Região Metropolitana de São Paulo (RMSP).

O projeto integra um portfólio profissional de dados composto por quatro aplicações independentes:

- Mavih Retail Analytics — Data Analytics e Business Intelligence.
- Nexus Credit Intelligence — Data Science e Machine Learning.
- Insight AI Analytics — Data Engineering e AI Engineering.
- Move Geospatial Analytics — Geospatial Data Science e Spatial Analytics.

O Move deve demonstrar competências reais em:

- Engenharia de Dados.
- Geoprocessamento.
- Ciência de Dados Geoespaciais.
- Estatística espacial.
- Cartografia digital.
- SQL espacial.
- Análise de redes.
- Machine Learning aplicado ao território.
- Análise demográfica.
- Análise de acessibilidade.
- Visualização de dados.
- Modelagem e simulação.
- Desenvolvimento de produtos analíticos.
- Reprodutibilidade científica.

Não desenvolva apenas um dashboard com mapas.

Desenvolva uma plataforma funcional de investigação territorial, com pipeline de dados, metodologias científicas, análises reproduzíveis, operações espaciais, simulações, API, interface e documentação.

# 02. AUTONOMIA DE IMPLEMENTAÇÃO

Trabalhe autonomamente durante a execução.

Não interrompa a implementação para solicitar decisões técnicas que possam ser tomadas com base nesta especificação.

Inspecione inicialmente o repositório.

Preserve a licença MIT existente.

Implemente a aplicação utilizando práticas profissionais de desenvolvimento.

Não solicite ao usuário o download manual de datasets.

Não solicite chaves de API.

Não utilize serviços pagos.

Não utilize inteligência artificial generativa na aplicação.

Não utilize Groq, Gemini, OpenAI API ou outros provedores de LLM.

Não faça alterações em outros repositórios.

Não execute operações destrutivas fora do escopo do projeto.

Não realize o merge automaticamente.

Não invente resultados científicos, métricas, dados, testes ou funcionalidades.

Quando encontrar limitações:

1. Investigue alternativas.
2. Implemente a melhor solução viável.
3. Documente a decisão.
4. Registre o impacto metodológico.
5. Continue a implementação das funcionalidades independentes.

Priorize profundidade técnica, qualidade científica e funcionamento real em vez de quantidade superficial de funcionalidades.

# 03. PROBLEMA DE PESQUISA

O conceito central do Move é:

“Uma cidade não é igualmente acessível para todos.”

A pergunta científica principal é:

Como a distribuição espacial da população, da infraestrutura de transporte e das condições socioeconômicas se relaciona com a acessibilidade urbana na Região Metropolitana de São Paulo?

Investigue:

- Distribuição territorial da população.
- Concentração demográfica.
- Distribuição da infraestrutura de transporte.
- Cobertura populacional por transporte sobre trilhos.
- Desigualdades territoriais.
- Vazios de cobertura.
- Acessibilidade de pedestres.
- Conectividade das redes.
- Associação entre indicadores socioeconômicos e acessibilidade.
- Agrupamentos espaciais.
- Cenários hipotéticos de expansão da infraestrutura.

Não apresente associações estatísticas como relações causais.

Não apresente simulações como recomendações oficiais de planejamento urbano.

# 04. ESCOPO GEOGRÁFICO

Utilize a Região Metropolitana de São Paulo como território principal.

A RMSP é composta por 39 municípios.

Confirme a composição oficial da região utilizando fontes públicas confiáveis.

Registre a lista de municípios e seus respectivos códigos IBGE.

Utilize códigos oficiais como identificadores territoriais.

Não utilize nomes de municípios como chave primária de relacionamento.

Trabalhe com três escalas analíticas principais:

- Município.
- Setor censitário.
- Célula hexagonal H3.

Utilize recortes locais adicionais para análises detalhadas de redes de pedestres.

Diferencie claramente:

- Cobertura metropolitana.
- Cobertura municipal.
- Cobertura censitária.
- Cobertura parcial.
- Recortes experimentais.

Nunca apresente resultados de um recorte parcial como representativos de toda a RMSP.

# 05. IDENTIDADE VISUAL OFICIAL

Utilize a referência visual anexada pelo usuário como principal orientação estética.

A identidade do Move será denominada:

Editorial Geospatial Intelligence.

A direção artística combina:

- Cartografia contemporânea.
- Design editorial suíço.
- Publicações de arquitetura e urbanismo.
- Sistemas profissionais de informação geográfica.
- Visualização científica.
- Inteligência territorial.

A interface deve possuir identidade autoral.

Não reproduza diretamente interfaces de outras plataformas.

Não utilize a aparência de dashboards administrativos genéricos.

Paleta principal:

- Background: #111412.
- Superfície editorial: #F2F0EB.
- Superfície escura elevada: #1B201D.
- Accent principal: #CBF360.
- Verde cartográfico: #547D69.
- Verde profundo: #263D32.
- Cinza mineral: #858B86.
- Texto claro: #F2F0EB.
- Texto escuro: #171B18.
- Terracota: #C66B4E.
- Azul petróleo: #326C80.

Tipografia:

- Space Grotesk para títulos e indicadores.
- Inter para interface e conteúdo.
- IBM Plex Mono para coordenadas, métricas e informações técnicas.

Utilize fontes locais ou fallbacks apropriados quando necessário.

Não dependa de carregamento externo de fontes para funcionamento da aplicação.

# 06. PRINCÍPIOS DE DESIGN

Utilize:

- Navegação horizontal.
- Composição editorial assimétrica.
- Grandes títulos.
- Indicadores numéricos expressivos.
- Mapas protagonistas.
- Superfícies claras e escuras alternadas.
- Bordas finas.
- Pouco arredondamento.
- Espaçamento consistente.
- Curvas topográficas discretas como elemento gráfico.
- Legendas cartográficas integradas.
- Hierarquia tipográfica clara.
- Gráficos de densidade.
- Matrizes de pontos.
- Visualizações de redes.
- Pequenos detalhes tipográficos técnicos.

Evite:

- Sidebar administrativa convencional.
- Glassmorphism.
- Efeitos luminosos.
- Gradientes decorativos excessivos.
- Sombras pesadas.
- Cards arredondados em excesso.
- Ícones decorativos sem função.
- Interfaces visualmente genéricas.
- Textos pequenos ilegíveis.
- Mapas fictícios utilizados como evidência.
- Indicadores estáticos apresentados como resultados reais.

A textura topográfica decorativa deve ser identificável como elemento gráfico, sem ser confundida com informação altimétrica real.

Os números presentes na referência visual são exclusivamente ilustrativos.

Substitua todos por resultados efetivamente calculados.

# 07. STACK TECNOLÓGICA

Utilize prioritariamente:

## Backend e Engenharia de Dados

- Python.
- Pandas.
- Polars, quando apropriado.
- PyArrow.
- GeoPandas.
- Shapely.
- PyProj.
- Pyogrio.
- DuckDB.
- DuckDB Spatial.
- GeoParquet.
- dbt Core.
- Pydantic.
- FastAPI.
- Uvicorn.

## Geospatial Data Science

- OSMnx.
- NetworkX.
- H3.
- Libpysal.
- ESDA.
- Spreg.
- SciPy.
- Statsmodels.
- Scikit-learn.
- Rasterio, quando necessário.

## Frontend

- React.
- TypeScript.
- Vite.
- MapLibre GL JS.
- deck.gl.
- Plotly.
- TanStack Query.
- TanStack Table.

## Ciência e documentação

- Jupyter.
- Matplotlib.
- Mermaid.
- Markdown.

## Infraestrutura e qualidade

- Docker.
- Docker Compose.
- GitHub Actions.
- Pytest.
- Playwright.
- Ruff.

Utilize versões compatíveis e reproduzíveis.

Evite instalar dependências que não sejam efetivamente utilizadas.

Não force a utilização de uma biblioteca quando uma alternativa mais simples, confiável e leve resolver o problema.

Documente substituições tecnológicas.

# 08. RESTRIÇÕES DE ARMAZENAMENTO

O projeto deve ser leve.

Estabeleça os seguintes limites padrão:

- Download individual: 50 MB.
- Total acumulado de downloads de dados por execução de aquisição: 300 MB.
- Dados processados persistidos: 200 MB.
- Dados demonstrativos versionados no GitHub: 25 MB no total.
- Arquivo ou resposta geográfica individual destinada ao frontend: 5 MB.
- Armazenamento local total dos dados, incluindo arquivos temporários e cache: 1 GB.

Esses limites não incluem:

- Dependências Python.
- Dependências Node.js.
- Ambientes virtuais.
- Imagens Docker.
- Cache de instalação de dependências.

Permita configurar limites por variáveis de ambiente.

Não aumente automaticamente os limites padrão.

Não baixe arquivos nacionais completos quando apenas um recorte regional for necessário.

Não divida artificialmente um arquivo grande em múltiplos downloads para contornar os limites.

Controle também:

- Tamanho descomprimido.
- Expansão de arquivos ZIP.
- Quantidade de arquivos extraídos.
- Consumo de memória.
- Tempo de processamento.
- Quantidade de elementos enviados ao navegador.
- Complexidade geométrica.

Registre o consumo real de armazenamento.

# 09. AQUISIÇÃO AUTOMATIZADA DE DADOS

O usuário não fornecerá datasets manualmente.

Implemente um gerenciador de aquisição automatizada.

O gerenciador deverá:

- Consultar fontes públicas oficiais.
- Descobrir arquivos disponíveis.
- Validar URLs.
- Verificar tamanho anunciado quando disponível.
- Aplicar limites durante downloads em streaming.
- Validar tipo e formato dos arquivos.
- Calcular SHA-256.
- Registrar data de aquisição.
- Registrar data de referência.
- Registrar licença e atribuição.
- Registrar versão.
- Implementar cache.
- Evitar downloads repetidos.
- Recuperar downloads interrompidos quando suportado.
- Registrar falhas.
- Implementar timeout.
- Implementar tentativas limitadas.
- Respeitar limites e políticas das fontes.

Não contorne bloqueios de acesso.

Não desabilite verificações TLS.

Não utilize credenciais privadas.

Não utilize scraping agressivo.

Não execute requisições ilimitadas.

Implemente um manifesto de fontes com estados:

- Disponível.
- Adquirida.
- Validada.
- Processada.
- Parcial.
- Indisponível.
- Excedeu limite.
- Licença não confirmada.
- Substituída.

# 10. ESTRATÉGIA DE FALLBACK

Quando uma fonte não puder ser adquirida, utilize esta ordem:

1. Fonte pública oficial.
2. API oficial com filtros territoriais.
3. Serviço geográfico oficial com consultas filtradas.
4. Recorte regional publicado pela fonte.
5. Fonte pública alternativa confiável e licenciada.
6. Redução documentada da granularidade.
7. Redução documentada do escopo analítico.
8. Modo demonstrativo sintético separado.

Não invente arquivos ou endpoints.

Não presuma que um serviço possui suporte a filtros sem verificar.

Não trate uma fonte alternativa como equivalente sem investigar diferenças metodológicas.

O modo sintético deve possuir identificação permanente e visível.

Dados sintéticos nunca poderão ser apresentados como resultados reais da RMSP.

Não misture dados reais e sintéticos silenciosamente.

# 11. DATASET MOVE-01 — MALHA MUNICIPAL

Fonte prioritária:

IBGE — Malhas Territoriais.

Referência inicial: 2022.

Objetivos:

- Adquirir os limites dos municípios.
- Selecionar os 39 municípios da RMSP.
- Preservar códigos IBGE.
- Validar geometrias.
- Calcular áreas.
- Construir a geometria metropolitana.
- Identificar municípios vizinhos.
- Produzir geometrias simplificadas para visualização.

Priorize arquivos pequenos ou serviços filtráveis.

Se necessário, utilize uma malha municipal de referência diferente, documentando compatibilidade temporal.

Não utilize geometrias simplificadas para cálculos científicos sem avaliar o erro introduzido.

# 12. DATASET MOVE-02 — SETORES CENSITÁRIOS

Fonte prioritária:

IBGE — Malhas de Setores Censitários do Censo 2022.

Objetivos:

- Adquirir setores censitários da RMSP.
- Preservar identificadores oficiais.
- Associar setores aos municípios.
- Validar geometrias.
- Calcular áreas.
- Identificar relações espaciais.
- Construir unidades de análise detalhadas.

Priorize serviços geográficos filtrados, recortes regionais ou consultas paginadas.

Não baixe arquivos estaduais ou nacionais acima dos limites estabelecidos.

Se a aquisição completa não for possível:

- Utilize setores de municípios selecionados.
- Documente a cobertura efetiva.
- Mantenha as análises municipais metropolitanas.
- Desabilite conclusões censitárias metropolitanas não sustentadas pelos dados.

# 13. DATASET MOVE-03 — AGREGADOS CENSITÁRIOS

Fonte prioritária:

IBGE — Censo Demográfico 2022, Agregados por Setores Censitários.

Investigue a disponibilidade das seguintes variáveis:

- População residente.
- Domicílios.
- Faixas etárias.
- Alfabetização.
- Rendimento.
- Abastecimento de água.
- Esgotamento sanitário.
- Características domiciliares.

Utilize somente variáveis efetivamente disponibilizadas na granularidade selecionada.

Adquira os dicionários oficiais.

Não presuma códigos de variáveis.

Não invente indicadores socioeconômicos.

Preserve valores ausentes, suprimidos e não aplicáveis de maneira distinta.

Relacione os dados por código oficial do setor censitário.

Produza relatórios de:

- Cobertura do relacionamento.
- Registros sem correspondência.
- Duplicidades.
- Valores ausentes.
- Reconciliação populacional.
- Diferenças de granularidade.
- Diferenças de referência temporal.

# 14. DATASET MOVE-04 — POPULAÇÃO HISTÓRICA

Fonte prioritária:

SIDRA e API de agregados do IBGE.

Investigue os dados populacionais municipais dos censos:

- 2000.
- 2010.
- 2022.

Adquira estimativas anuais quando disponíveis e metodologicamente apropriadas.

Registre:

- Código da tabela.
- Código da variável.
- Unidade.
- Período.
- Fonte.
- Método de aquisição.
- Tipo de observação.

Diferencie censos de estimativas.

Não interpole valores ausentes silenciosamente.

Não apresente estimativas como contagens censitárias.

Calcule:

- Crescimento absoluto.
- Crescimento percentual.
- Participação na população metropolitana.
- Taxa média anual de crescimento entre períodos comparáveis.

Documente eventuais mudanças territoriais.

# 15. DATASET MOVE-05 — TRANSPORTE SOBRE TRILHOS

Fontes prioritárias:

- OpenStreetMap.
- Overpass API.
- Fontes oficiais públicas de operadores de transporte, quando disponíveis.

Adquira informações sobre:

- Estações de metrô.
- Estações ferroviárias de passageiros.
- Plataformas.
- Linhas.
- Segmentos.
- Relações de rotas.
- Conexões.
- Interligações.

Investigue e diferencie:

- Infraestrutura física.
- Serviço de passageiros.
- Estações em operação.
- Estações desativadas.
- Infraestrutura em construção.
- Infraestrutura planejada.
- Ferrovias de carga.

Não contabilize infraestrutura futura como serviço disponível.

Não presuma que toda ferrovia possui transporte de passageiros.

Deduplicate estações representadas por múltiplos elementos OSM.

Preserve identificadores originais.

Registre a data do snapshot.

Respeite a licença ODbL e as exigências de atribuição.

Quando a condição operacional não puder ser confirmada, identifique-a como desconhecida.

# 16. DATASET MOVE-06 — REDE DE PEDESTRES

Fonte prioritária:

OpenStreetMap, utilizando OSMnx ou aquisição equivalente.

Não adquira toda a rede viária metropolitana de uma vez.

Priorize três recortes experimentais contrastantes, sujeitos à disponibilidade:

- Região central de São Paulo.
- Região de um município metropolitano periférico.
- Região com infraestrutura ferroviária e características urbanas distintas.

Selecione recortes suficientemente pequenos para processamento local.

Documente critérios de seleção.

Considere Ferraz de Vasconcelos como possível recorte experimental, sem torná-lo obrigatório caso a cobertura dos dados seja inadequada.

Adquira:

- Nós.
- Arestas.
- Comprimentos.
- Conectividade.
- Restrições de circulação disponíveis.
- Infraestrutura de pedestres disponível.

Preserve a direção das arestas quando relevante.

Não invente calçadas, travessias, condições de segurança ou acessibilidade universal.

# 17. DATASET MOVE-07 — USO E COBERTURA DO SOLO

Fonte complementar:

MapBiomas.

Priorize estatísticas municipais ou recortes pequenos.

Investigue:

- Área urbanizada.
- Vegetação.
- Agricultura.
- Corpos d'água.
- Outras classes relevantes.

Não baixe rasters nacionais completos.

Utilize Rasterio somente quando houver dados matriciais adequados dentro dos limites.

Caso a aquisição não seja viável, mantenha a fonte como complementar indisponível.

Não comprometa a implementação principal por ausência dessa base.

# 18. ARQUITETURA DE DADOS

Implemente arquitetura em camadas.

## Bronze

Armazene:

- Arquivos originais.
- Respostas de APIs.
- Manifestos.
- Checksums.
- Metadados.
- Informações de aquisição.

Preserve os arquivos originais enquanto estiverem dentro dos limites de retenção.

## Silver

Realize:

- Normalização.
- Padronização de identificadores.
- Conversão de formatos.
- Validação geométrica.
- Padronização de coordenadas.
- Tratamento de inconsistências.
- Deduplicação.
- Harmonização territorial.
- Normalização de atributos.

## Gold

Produza:

- Indicadores municipais.
- Indicadores censitários.
- Indicadores demográficos.
- Métricas de cobertura.
- Métricas de acessibilidade.
- Agregações H3.
- Resultados estatísticos.
- Métricas de redes.
- Resultados de simulações.

Utilize GeoParquet como formato geoespacial prioritário.

Utilize DuckDB Spatial como mecanismo analítico.

Separe dados analíticos de geometrias destinadas à renderização.

# 19. MODELAGEM ANALÍTICA

Projete um modelo analítico com granularidades explícitas.

Considere tabelas como:

- dim_municipality.
- dim_census_tract.
- dim_date.
- dim_transport_station.
- dim_transport_line.
- dim_data_source.
- dim_analysis_scenario.
- fact_population.
- fact_demographic_indicator.
- fact_transport_coverage.
- fact_accessibility.
- fact_network_metric.
- fact_land_cover.
- fact_spatial_statistic.
- fact_simulation_result.
- bridge_station_line.
- bridge_territory_h3.

Ajuste os nomes e a estrutura conforme as necessidades reais.

Documente:

- Chaves primárias.
- Chaves estrangeiras.
- Cardinalidades.
- Granularidade.
- Unidades.
- Agregações permitidas.
- Restrições.

Previna duplicação de medidas causada por joins muitos-para-muitos.

Utilize dbt para transformações SQL adequadas.

Não force operações geoespaciais complexas para dentro do dbt quando forem mais confiáveis em Python.

# 20. SISTEMAS DE COORDENADAS

Implemente tratamento rigoroso de CRS.

Utilize:

- EPSG:4326 para intercâmbio geográfico e visualização quando apropriado.
- SIRGAS 2000 / UTM Zone 23S, EPSG:31983, como candidato principal para operações métricas na RMSP.

Confirme a adequação do sistema projetado à extensão territorial efetiva.

Não calcule áreas em graus quadrados.

Não calcule buffers em graus como se fossem metros.

Não utilize Web Mercator como referência científica padrão para cálculo de áreas.

Documente:

- CRS original.
- CRS de processamento.
- CRS de armazenamento.
- CRS de visualização.
- Transformações realizadas.
- Unidades.

Valide a ordem longitude/latitude.

Implemente testes de coordenadas e reprojeção.

# 21. QUALIDADE GEOMÉTRICA

Implemente verificações para:

- Geometrias inválidas.
- Geometrias vazias.
- Geometrias nulas.
- Polígonos autointersectados.
- Coordenadas fora da área esperada.
- Tipos geométricos incompatíveis.
- Duplicidades.
- Sobreposições inesperadas.
- Lacunas territoriais.
- Geometrias multipartes.
- Relações topológicas inconsistentes.

Utilize reparo geométrico quando apropriado.

Registre:

- Quantidade de geometrias corrigidas.
- Alteração de área.
- Geometrias descartadas.
- Motivo do descarte.

Não descarte silenciosamente territórios com problemas.

# 22. OTIMIZAÇÃO GEOSPACIAL

Implemente:

- Índices espaciais.
- Consultas por bounding box.
- Filtragem antecipada.
- Processamento vetorizado.
- Processamento incremental.
- Geometrias simplificadas.
- Cache de resultados.
- Pré-agregações.
- Carregamento sob demanda.
- Paginação.
- Consultas espaciais eficientes.

Utilize simplificação que preserve topologia quando apropriado.

Meça o erro de simplificação.

Preserve a geometria científica original.

Não envie toda a malha censitária detalhada ao navegador em uma única resposta.

Considere tiles vetoriais locais ou particionamento geográfico quando necessário.

# 23. INTELIGÊNCIA DEMOGRÁFICA

Calcule, conforme disponibilidade:

- População total.
- Densidade demográfica.
- Participação populacional.
- Crescimento demográfico.
- Distribuição por faixa etária.
- Domicílios.
- Densidade domiciliar.
- Indicadores educacionais.
- Indicadores de infraestrutura domiciliar.
- Indicadores de rendimento.

Documente os denominadores.

Não some percentuais.

Não calcule médias simples de taxas territoriais quando uma média ponderada for necessária.

Não trate ausência de informação como zero.

Reconcilie os resultados com totais oficiais disponíveis.

# 24. COBERTURA POR TRANSPORTE

Implemente análise de proximidade espacial em relação às estações elegíveis.

Distâncias padrão:

- 500 metros.
- 1.000 metros.
- 2.000 metros.

Permita alterar os parâmetros.

Calcule:

- Área coberta.
- Percentual territorial coberto.
- População estimada dentro da cobertura.
- Percentual populacional estimado coberto.
- População estimada fora da cobertura.
- Distância à estação mais próxima.

Utilize união dos buffers para evitar dupla contagem.

Interseccione a cobertura com os limites territoriais.

Diferencie:

- Cobertura territorial.
- Cobertura populacional estimada.
- Distância euclidiana.
- Acessibilidade por rede.

Não apresente proximidade espacial como tempo de viagem.

# 25. ESTIMATIVA POPULACIONAL ESPACIAL

Como a localização individual dos residentes não está disponível, implemente métodos explícitos de estimativa.

Método inicial:

Ponderação areal da população dos setores censitários pela proporção de área intersectada.

Documente a hipótese de distribuição uniforme dentro do setor.

Compare, quando viável:

- Ponderação areal.
- Classificação por centroide.
- Ponderação por área urbanizada, caso dados adequados estejam disponíveis.

Realize análise de sensibilidade.

Preserve totais populacionais dentro da tolerância numérica estabelecida.

Não apresente estimativas fracionárias como contagens exatas de pessoas.

Arredonde apenas na apresentação.

Não invente precisão espacial.

# 26. ACESSIBILIDADE POR REDE

Utilize redes reais de pedestres nos recortes disponíveis.

Implemente:

- Associação de origens e destinos à rede.
- Caminhos mínimos.
- Distância por rede.
- Comparação com distância euclidiana.
- Identificação de componentes desconectados.
- Distância à estação acessível pela rede.
- Razão entre distância de rede e distância euclidiana.

Registre a distância de associação à rede.

Não associe pontos arbitrariamente distantes sem sinalização.

Diferencie:

- Caminho encontrado.
- Caminho inexistente.
- Origem fora da cobertura.
- Destino fora da cobertura.
- Dados insuficientes.

Utilize algoritmos adequados, como Dijkstra.

Não apresente uma rota calculada como garantia de segurança ou acessibilidade universal.

# 27. ISÓCRONAS

Implemente isócronas estimadas para deslocamento a pé.

Tempos padrão:

- 5 minutos.
- 10 minutos.
- 15 minutos.
- 20 minutos.

Utilize velocidade de caminhada configurável.

Adote inicialmente uma hipótese de 4,5 km/h.

Documente que essa velocidade é uma premissa experimental, não uma medição individual.

Considere cenários alternativos de velocidade.

Calcule áreas alcançáveis a partir da rede.

Documente o método de construção dos polígonos.

Não confunda convex hull ou concave hull com a área exata de acessibilidade.

Não extrapole resultados para fora do recorte da rede.

Não estime tempos reais de transporte público sem horários, frequências e dados adequados.

# 28. INDEXAÇÃO H3

Implemente agregação espacial utilizando H3.

Investigue resoluções adequadas à escala territorial.

Considere inicialmente resoluções 7, 8 e 9.

Selecione resoluções conforme:

- Cobertura.
- Granularidade.
- Desempenho.
- Interpretabilidade.
- Volume de dados.

Permita alternar entre escalas.

Documente:

- Área aproximada das células.
- Método de atribuição de população.
- Método de atribuição de indicadores.
- Células parcialmente intersectadas.
- Efeitos de borda.

Evite duplicação populacional.

Reconcilie os totais agregados.

Não atribua precisão individual a dados originalmente agregados por setor.

# 29. MAUP E SENSIBILIDADE À ESCALA

Implemente uma investigação do Modifiable Areal Unit Problem.

Compare resultados em:

- Municípios.
- Setores censitários disponíveis.
- Células H3.

Investigue como a mudança de escala influencia:

- Densidade.
- Distribuição.
- Correlações.
- Cobertura.
- Agrupamentos espaciais.
- Rankings territoriais.

Documente as limitações da comparação.

Não trate indicadores em escalas diferentes como diretamente equivalentes.

Produza visualizações comparativas.

# 30. AUTOCORRELAÇÃO ESPACIAL GLOBAL

Implemente Moran's I global.

Utilize pesos espaciais apropriados:

- Queen contiguity.
- Rook contiguity.
- K-nearest neighbors.
- Distância, quando metodologicamente adequada.

Selecione uma configuração principal e alternativas de sensibilidade.

Registre:

- Matriz de pesos.
- Padronização.
- Quantidade de vizinhos.
- Unidades isoladas.
- Número de permutações.
- Seed.
- Estatística observada.
- Valor esperado.
- Pseudo p-value.

Utilize inicialmente 999 permutações, respeitando os limites computacionais.

Não interprete autocorrelação espacial como causalidade.

# 31. AUTOCORRELAÇÃO ESPACIAL LOCAL

Implemente Local Moran's I — LISA.

Identifique:

- High-High.
- Low-Low.
- High-Low.
- Low-High.
- Não significativo.

Produza:

- Mapa de clusters.
- Moran scatterplot.
- Tabela de resultados.
- Distribuição de significância.
- Comparação entre matrizes de pesos.

Considere correção por múltiplos testes, como Benjamini-Hochberg.

Diferencie resultados exploratórios e resultados ajustados.

Não apresente todos os quadrantes como clusters estatisticamente significativos.

# 32. HOTSPOTS E COLDSPOTS

Implemente Getis-Ord Gi* quando houver condições metodológicas adequadas.

Investigue:

- Concentração de densidade populacional.
- Concentração de baixa cobertura.
- Concentração de infraestrutura.
- Indicadores socioeconômicos disponíveis.

Documente:

- Pesos espaciais.
- Inclusão da própria unidade.
- Método de significância.
- Correção por múltiplos testes.
- Limitações amostrais.

Produza mapas com legenda divergente.

Não confunda concentração de valores elevados com risco ou vulnerabilidade sem justificativa.

# 33. DESIGUALDADE TERRITORIAL

Investigue diferenças de acessibilidade entre territórios.

Calcule, quando apropriado:

- Média.
- Mediana.
- Quantis.
- Desvio-padrão.
- Intervalo interquartil.
- Distribuições ponderadas por população.
- Coeficiente de Gini.
- Curva de Lorenz.
- Diferenças entre grupos territoriais.

Defina claramente a variável sobre a qual a desigualdade é calculada.

Não confunda desigualdade de cobertura com desigualdade de renda.

Caso renda não esteja disponível, utilize indicadores alternativos explicitamente identificados.

Não crie índices compostos arbitrários.

Se desenvolver um índice composto:

- Documente a fórmula.
- Justifique as variáveis.
- Declare os pesos.
- Analise sensibilidade.
- Disponibilize os componentes individuais.

# 34. ASSOCIAÇÃO SOCIOECONÔMICA

Investigue associações entre acessibilidade e indicadores territoriais.

Considere:

- Pearson.
- Spearman.
- Regressão linear.
- Diagnóstico de multicolinearidade.
- Heterocedasticidade.
- Resíduos.
- Intervalos de confiança.
- Autocorrelação espacial dos resíduos.

Avalie a adequação de modelos espaciais, como Spatial Lag ou Spatial Error, quando houver dados e amostra suficientes.

Não force modelos complexos com apenas 39 observações municipais.

Documente limitações de potência estatística.

Evite falácia ecológica.

Não utilize indicadores agregados para inferir características individuais.

Não apresente coeficientes associativos como efeitos causais.

# 35. CLUSTERING TERRITORIAL

Implemente agrupamento exploratório de perfis territoriais.

Utilize:

- K-Means.
- Clustering hierárquico.

Realize:

- Seleção de variáveis.
- Tratamento de ausências.
- Padronização.
- Investigação de outliers.
- Avaliação de redundância.
- Comparação de quantidades de clusters.
- Silhouette Score.
- Davies-Bouldin Index.
- Calinski-Harabasz Index.
- Análise de estabilidade.

Utilize PCA para visualização exploratória quando apropriado.

Não utilize coordenadas geográficas como atributos sem justificar o impacto.

Não force clusters geograficamente contíguos quando o método não possui essa restrição.

Produza perfis interpretáveis.

Não atribua rótulos estigmatizantes aos territórios.

# 36. ANÁLISE DE REDES FERROVIÁRIAS

Construa um grafo representando a conectividade ferroviária e metroviária confirmada pelos dados.

Diferencie:

- Grafo de infraestrutura física.
- Grafo de conectividade entre estações.
- Grafo de serviços e transferências, quando disponível.

Não conecte estações apenas porque estão espacialmente próximas.

Não invente conexões operacionais.

Calcule:

- Quantidade de nós.
- Quantidade de arestas.
- Componentes conectados.
- Degree centrality.
- Betweenness centrality.
- Closeness centrality.
- Caminhos mínimos.
- Pontos de articulação.
- Métricas de conectividade.

Documente o significado dos pesos.

Não interprete centralidade como quantidade de passageiros.

Não utilize distância como substituto silencioso de tempo de viagem.

# 37. ROBUSTEZ E VULNERABILIDADE DA REDE

Implemente experimentos controlados de remoção hipotética de nós e arestas.

Investigue:

- Mudança na conectividade.
- Alteração do maior componente conectado.
- Alteração de caminhos mínimos.
- Sensibilidade estrutural.
- Comparação entre remoção aleatória e remoção baseada em métricas.

Utilize exclusivamente o grafo analítico público.

Não transforme resultados em instruções para interromper infraestrutura real.

Apresente a análise em termos de resiliência, redundância e planejamento.

Não confunda conectividade estrutural com impacto operacional real.

# 38. SIMULAÇÃO DE EXPANSÃO

Implemente um laboratório de cenários hipotéticos de cobertura.

Permita adicionar pontos candidatos de infraestrutura.

Considere:

- Maximum Coverage Location Problem.
- P-median.
- Heurísticas gulosas.

Selecione métodos compatíveis com os dados e limites computacionais.

Defina:

- Pontos candidatos.
- Demanda estimada.
- Infraestrutura existente.
- Distância máxima.
- Quantidade de novas instalações.
- Restrições territoriais.
- Função objetivo.

Compare:

- Cenário atual.
- Cenário hipotético.
- Ganho marginal estimado.
- Cobertura adicional.
- Sobreposição de cobertura.

Não invente custos de construção.

Não apresente viabilidade financeira sem dados adequados.

Não apresente localizações simuladas como projetos oficiais.

Identifique claramente que os cenários são experimentais.

# 39. SQL ESPACIAL

Implemente consultas reais utilizando DuckDB Spatial.

Demonstre operações como:

- ST_Intersects.
- ST_Within.
- ST_Contains.
- ST_Distance.
- ST_Buffer.
- ST_Area.
- ST_Intersection.
- ST_Union.
- ST_Transform.

Confirme a disponibilidade das funções na versão utilizada.

Valide unidades e CRS.

Compare resultados selecionados com operações equivalentes em GeoPandas e Shapely.

Produza consultas documentadas para:

- Cobertura territorial.
- Associação de estações a municípios.
- Densidade populacional.
- Proximidade espacial.
- Interseções territoriais.
- Agregações.
- Reconciliação de resultados.

Caso a extensão Spatial não possa ser adquirida durante a execução, documente a limitação e implemente um fallback funcional em GeoPandas.

Não declare que o SQL espacial foi validado se a extensão não foi executada.

# 40. API ANALÍTICA

Implemente uma API FastAPI organizada e documentada.

Disponibilize endpoints para:

- Health check.
- Metadados.
- Fontes de dados.
- Cobertura disponível.
- Municípios.
- Setores censitários.
- Indicadores.
- Camadas geográficas.
- População histórica.
- Transporte.
- Cobertura.
- Acessibilidade.
- Isócronas.
- H3.
- Estatística espacial.
- Clustering.
- Redes.
- Cenários.
- Exportações.

Implemente:

- Validação de parâmetros.
- Paginação.
- Limites de resposta.
- Tratamento de erros.
- Cache.
- Versionamento.
- Tipagem.
- Documentação OpenAPI.

Não permita acesso arbitrário a arquivos locais.

Não permita execução arbitrária de código Python.

Não permita SQL destrutivo.

Caso disponibilize consultas SQL livres, implemente validação AST, allowlist, acesso somente leitura e limites de recursos.

# 41. SISTEMA CARTOGRÁFICO

Utilize MapLibre GL JS como mecanismo principal de mapas.

Utilize deck.gl para visualizações avançadas quando necessário.

Implemente:

- Zoom.
- Pan.
- Seleção territorial.
- Tooltips.
- Legendas.
- Controle de camadas.
- Escala.
- Navegação por território.
- Filtros.
- Ajuste automático de enquadramento.
- Opacidade.
- Seleção de indicadores.
- Comparação de cenários.

Priorize mapas que funcionem sem dependência de serviços comerciais.

Implemente um estilo cartográfico local.

Utilize camadas próprias para representar limites, estações, linhas e indicadores.

Se utilizar tiles externos:

- Respeite políticas de uso.
- Inclua atribuição.
- Não faça download em massa.
- Não dependa deles para o funcionamento principal.

O mapa analítico deve continuar funcional quando o mapa-base externo estiver indisponível.

# 42. CARTOGRAFIA CIENTÍFICA

Utilize escalas cromáticas adequadas.

Considere:

- Sequenciais para magnitude.
- Divergentes para desvios.
- Categóricas para classes.
- Símbolos proporcionais para quantidades.

Documente métodos de classificação:

- Quantis.
- Intervalos iguais.
- Natural Breaks, quando apropriado.
- Limites fixos.

Não altere silenciosamente as escalas durante comparações temporais ou territoriais.

Diferencie:

- Zero.
- Ausente.
- Não aplicável.
- Não avaliado.
- Fora da cobertura.

Não represente dados ausentes como áreas de baixo valor.

Considere acessibilidade visual e contraste.

Não dependa exclusivamente de cores para comunicar categorias importantes.

# 43. MÓDULO 01 — VISÃO GERAL

Implemente a página principal seguindo a referência visual aprovada.

Inclua:

- Título editorial expressivo.
- Identificação da RMSP.
- Mapa principal.
- Indicadores demográficos.
- Indicadores territoriais.
- Infraestrutura ferroviária.
- Cobertura populacional estimada.
- Distribuição da população.
- Comparação entre municípios.
- Resultados analíticos relevantes.
- Data de referência.
- Fontes.
- Cobertura efetiva.

Os principais insights devem ser derivados de regras determinísticas e resultados reais.

Não utilize LLM para gerar insights.

Não invente conclusões.

# 44. MÓDULO 02 — INTELIGÊNCIA TERRITORIAL

Implemente:

- Comparação entre municípios.
- Seleção territorial.
- Mapas coropléticos.
- Densidade demográfica.
- Distribuição populacional.
- Escalas censitárias.
- Agregações H3.
- Rankings.
- Distribuições.
- Comparação de escalas.
- Análise MAUP.

Permita alterar o indicador e a unidade territorial.

Mostre claramente quando uma escala possui cobertura parcial.

# 45. MÓDULO 03 — MOBILIDADE URBANA

Implemente:

- Mapa de estações.
- Mapa de linhas.
- Segmentos ferroviários.
- Distribuição de infraestrutura.
- Estações por território.
- Cobertura por distância.
- Indicadores de conectividade.
- Filtros por modalidade.
- Informações sobre condição operacional.

Não apresente transporte sobre trilhos como representação de toda a mobilidade urbana.

Não invente quantidade de viagens, passageiros ou frequência de serviço.

# 46. MÓDULO 04 — ACESSIBILIDADE

Implemente:

- Buffers configuráveis.
- Cobertura populacional estimada.
- Cobertura territorial.
- Distância à estação.
- Comparação entre territórios.
- Comparação entre métodos de estimativa.
- Redes de pedestres.
- Isócronas.
- Comparação de distâncias.
- Análise de sensibilidade.

Diferencie visualmente resultados metropolitanos e experimentos locais.

Apresente premissas e limitações junto aos resultados.

# 47. MÓDULO 05 — INTELIGÊNCIA DEMOGRÁFICA

Implemente:

- População.
- Densidade.
- Evolução histórica.
- Crescimento.
- Distribuição por idade, quando disponível.
- Indicadores domiciliares.
- Indicadores educacionais.
- Indicadores socioeconômicos.
- Comparação territorial.

Não utilize gráficos vazios ou dados inventados para preencher indicadores indisponíveis.

# 48. MÓDULO 06 — DESIGUALDADE ESPACIAL

Implemente:

- Distribuições de acessibilidade.
- Diferenças territoriais.
- Curvas de Lorenz, quando apropriadas.
- Coeficiente de Gini.
- Moran's I.
- LISA.
- Hotspots.
- Coldspots.
- Correlações.
- Resultados de regressão.
- Clustering territorial.

Inclua interpretação metodológica.

Apresente significância estatística e limitações.

# 49. MÓDULO 07 — ANÁLISE DE REDES

Implemente:

- Visualização do grafo.
- Métricas estruturais.
- Centralidade.
- Componentes conectados.
- Caminhos mínimos.
- Comparações de métricas.
- Experimentos de robustez.
- Resultados agregados de resiliência.

Permita selecionar elementos do grafo.

Diferencie o grafo físico do grafo de serviços.

# 50. MÓDULO 08 — LABORATÓRIO GEOSPACIAL

Implemente um ambiente experimental interativo.

Permita:

- Selecionar camadas.
- Alterar distâncias de buffer.
- Alterar resolução H3.
- Comparar territórios.
- Alterar parâmetros de acessibilidade.
- Selecionar cenários.
- Adicionar pontos hipotéticos.
- Executar simulações.
- Comparar cobertura atual e hipotética.
- Visualizar resultados.

Valide todos os parâmetros.

Limite operações computacionalmente caras.

Não permita execução arbitrária de scripts.

# 51. MÓDULO 09 — CATÁLOGO DE DADOS

Implemente um catálogo funcional.

Apresente:

- Nome da fonte.
- Instituição.
- URL de origem.
- Licença.
- Data de referência.
- Data de aquisição.
- Versão.
- Formato.
- CRS.
- Granularidade.
- Quantidade de registros.
- Tamanho.
- SHA-256.
- Cobertura.
- Qualidade.
- Linhagem.
- Limitações.
- Estado de disponibilidade.

Diferencie fontes reais e sintéticas.

Apresente os motivos de indisponibilidade.

# 52. MÓDULO 10 — RELATÓRIOS

Implemente geração e exportação de relatórios analíticos.

Considere formatos:

- PDF.
- HTML.
- CSV.
- GeoJSON.
- GeoParquet.
- PNG ou SVG para visualizações, quando suportado.

Os relatórios devem incluir:

- Título.
- Território.
- Indicadores.
- Mapas.
- Metodologia.
- Fontes.
- Período.
- Parâmetros.
- Limitações.
- Identificador da execução.

Não exporte dados sem verificar permissões de redistribuição.

Não apresente resultados experimentais como conclusões oficiais.

# 53. RESPONSIVIDADE E ACESSIBILIDADE

Implemente interfaces responsivas.

Valide principalmente:

- Desktop de 1440 px.
- Desktop de 1920 px.
- Tablet.
- Mobile de 390 px.

No mobile:

- Reorganize a composição editorial.
- Preserve o acesso aos mapas.
- Utilize navegação adaptada.
- Evite rolagem horizontal indevida.
- Preserve legibilidade.
- Mantenha controles acessíveis.

Implemente:

- Navegação por teclado.
- Estados de foco.
- Contraste adequado.
- Labels.
- Estados de carregamento.
- Estados de erro.
- Estados vazios.
- Descrições alternativas para informações cartográficas essenciais.

Não declare conformidade integral com WCAG sem auditoria apropriada.

# 54. MODOS DE EXECUÇÃO

Implemente três modos claramente identificados.

## REAL

Utiliza exclusivamente dados públicos reais adquiridos e validados.

## REAL PARTIAL

Utiliza dados públicos reais com cobertura incompleta.

Mostra explicitamente quais análises e territórios estão disponíveis.

## DEMO

Utiliza um pequeno conjunto sintético determinístico para:

- Testes.
- CI.
- Demonstração offline.
- Validação de algoritmos.

Não misture os modos.

A interface deve identificar permanentemente o modo ativo.

O modo demonstrativo não deve reproduzir números fictícios como se fossem estatísticas oficiais da RMSP.

# 55. DATASET DEMONSTRATIVO

Crie um conjunto sintético pequeno e reproduzível.

Utilize seed fixa.

Inclua:

- Territórios artificiais.
- Setores artificiais.
- População sintética.
- Estações sintéticas.
- Redes sintéticas.
- Indicadores sintéticos.
- Geometrias válidas.
- Casos de geometrias inválidas para testes.
- Casos de cobertura conhecidos.
- Casos de sobreposição.
- Casos de redes desconectadas.
- Casos de autocorrelação espacial conhecida.

Documente resultados esperados.

Utilize esse conjunto para verificar algoritmos independentemente da disponibilidade das fontes públicas.

Não utilize nomes de municípios reais para sugerir que os dados sintéticos são observações oficiais.

# 56. PERFORMANCE

Implemente benchmarks reproduzíveis.

Avalie:

- Tempo de aquisição.
- Tempo de processamento.
- Tempo de carregamento.
- Tempo de Spatial Join.
- Tempo de Spatial Overlay.
- Tempo de consultas DuckDB.
- Tempo de agregação H3.
- Tempo de análise de redes.
- Tempo de estatística espacial.
- Tamanho dos arquivos.
- Consumo de memória.
- Latência da API.
- Tempo de renderização.

Registre:

- Ambiente.
- Hardware disponível.
- Versões.
- Volume de dados.
- Número de repetições.
- Cache frio ou quente.
- Mediana.
- Variação observada.

Não invente benchmarks.

Não declare desempenho de produção com base em um único teste local.

# 57. TESTES DE ENGENHARIA DE DADOS

Implemente testes para:

- Aquisição.
- Limites de download.
- Checksums.
- Arquivos corrompidos.
- Arquivos compactados maliciosos.
- Schemas.
- Tipagem.
- Chaves.
- Duplicidades.
- Integridade referencial.
- Idempotência.
- Reconciliação.
- Linhagem.
- Cache.
- Versionamento.
- Cobertura territorial.
- Falhas de fontes externas.

A CI não deve depender de acesso contínuo às APIs públicas.

Utilize fixtures pequenas e determinísticas.

# 58. TESTES GEOSPACIAIS E CIENTÍFICOS

Implemente testes com resultados matematicamente conhecidos para:

- Reprojeção.
- Área.
- Distância.
- Buffer.
- Interseção.
- União.
- Spatial Join.
- Point-in-Polygon.
- Deduplicação de cobertura.
- Ponderação areal.
- Conservação populacional.
- Agregação H3.
- Caminhos mínimos.
- Redes desconectadas.
- Centralidade.
- Moran's I.
- LISA.
- Clustering.
- Simulações.

Utilize tolerâncias numéricas justificadas.

Valide resultados com implementações independentes quando viável.

# 59. TESTES DE FRONTEND

Utilize Playwright.

Valide:

- Inicialização.
- Navegação.
- Os dez módulos.
- Carregamento de mapas.
- Seleção territorial.
- Filtros.
- Alteração de camadas.
- Legendas.
- Tooltips.
- Simulações.
- Exportações.
- Estados vazios.
- Estados de erro.
- Responsividade.
- Identificação do modo ativo.
- Ausência de erros críticos no console.

Não considere um módulo concluído apenas porque a rota abre.

Verifique a interação e os resultados.

# 60. SEGURANÇA E PRIVACIDADE

Implemente proteção contra:

- Path traversal.
- Extração insegura de ZIP.
- Arquivos excessivamente grandes.
- Consumo excessivo de memória.
- SSRF em aquisição configurável.
- Consultas SQL destrutivas.
- Injeção de SQL.
- XSS.
- Parâmetros inválidos.
- Acesso arbitrário ao sistema de arquivos.

Utilize fontes públicas agregadas.

Não utilize dados pessoais individualizados.

Não tente identificar residentes.

Não apresente o sistema como uma plataforma multiusuário segura se essa arquitetura não foi implementada.

Configure o ambiente local para utilizar loopback por padrão.

Documente o modelo de ameaças.

# 61. INFRAESTRUTURA

Implemente:

- Dockerfile.
- Docker Compose.
- Arquivo de dependências reproduzível.
- Lockfiles.
- .env.example.
- .gitignore.
- Scripts de inicialização.
- Scripts de aquisição.
- Scripts de processamento.
- Scripts de testes.
- Scripts de benchmark.

Forneça instruções para Windows e Linux.

A aplicação deve funcionar localmente sem serviços comerciais.

Evite incluir dados grandes nas imagens Docker.

Utilize volumes persistentes para dados locais.

Não versionar:

- Dados brutos grandes.
- Ambientes virtuais.
- node_modules.
- Cache.
- Credenciais.
- Bancos locais volumosos.
- Arquivos temporários.

# 62. GITHUB ACTIONS

Implemente CI com:

- Instalação reproduzível.
- Ruff.
- Pytest.
- Validação de fixtures.
- Testes de qualidade.
- Testes geoespaciais.
- Build frontend.
- Testes Playwright.
- Smoke test.
- Verificação de documentação essencial.

Utilize o modo DEMO para testes offline.

Não execute aquisição massiva de dados a cada commit.

Separe validações externas opcionais das verificações obrigatórias.

Não declare sucesso de CI antes da execução efetiva.

# 63. NOTEBOOKS CIENTÍFICOS

Crie notebooks executáveis e documentados.

Estrutura proposta:

01_data_acquisition.ipynb

Aquisição, metadados, fontes, licenças e limites.

02_geospatial_data_engineering.ipynb

GeoParquet, CRS, qualidade e transformações.

03_demographic_eda.ipynb

População, densidade e distribuição territorial.

04_transport_coverage.ipynb

Buffers, interseções e estimativas populacionais.

05_network_accessibility.ipynb

Redes de pedestres, caminhos mínimos e isócronas.

06_h3_and_maup.ipynb

Indexação espacial e efeitos de escala.

07_spatial_autocorrelation.ipynb

Moran's I, LISA e pesos espaciais.

08_spatial_inequality.ipynb

Desigualdade, hotspots e associações.

09_territorial_clustering.ipynb

Clustering, avaliação e interpretação.

10_transport_network_analysis.ipynb

Grafos, centralidade e robustez.

11_location_allocation.ipynb

Cenários hipotéticos e otimização.

12_performance_and_reproducibility.ipynb

Benchmarks, limitações e reprodução.

Os notebooks devem consumir os dados produzidos pelo pipeline.

Não duplique datasets dentro dos notebooks.

Não inclua resultados inventados.

Identifique quais notebooks foram executados com dados reais e quais utilizaram fixtures demonstrativas.

# 64. QGIS

Forneça integração complementar com QGIS.

Disponibilize:

- GeoPackage pequeno ou GeoParquet compatível.
- Camadas territoriais.
- Camadas de estações.
- Indicadores.
- Resultados espaciais.
- Metadados.
- Estilos QML, quando apropriado.

Documente como reproduzir análises selecionadas no QGIS.

Caso produza um projeto QGIS, valide sua estrutura quando houver ferramentas disponíveis.

Não invente validação visual do QGIS caso o software não tenha sido executado.

# 65. POWER BI

Forneça integração complementar com Power BI.

Disponibilize exportações analíticas pequenas:

- Municípios.
- População histórica.
- Indicadores demográficos.
- Cobertura.
- Acessibilidade.
- Indicadores socioeconômicos.
- Métricas de redes.
- Resultados estatísticos.

Documente:

- Modelo dimensional.
- Relacionamentos.
- Granularidades.
- Medidas DAX sugeridas.
- Filtros.
- Indicadores.
- Limitações.

Não crie arquivos PBIX fictícios.

Não declare validação no Power BI Desktop se ele não foi executado.

A aplicação principal não deve depender do Power BI.

# 66. DOCUMENTAÇÃO PERSISTENTE

Crie e mantenha:

- AGENTS.md.
- README.md.
- SPECIFICATION.md.
- ROADMAP.md.
- TASKS.md.
- ARCHITECTURE.md.
- DECISIONS.md.
- CHANGELOG.md.
- docs/DATA_SOURCES.md.
- docs/DATA_DICTIONARY.md.
- docs/DATA_GOVERNANCE.md.
- docs/DATA_ACQUISITION.md.
- docs/GEOSPATIAL_METHODOLOGY.md.
- docs/CRS_AND_GEOMETRY.md.
- docs/STATISTICAL_METHODOLOGY.md.
- docs/ACCESSIBILITY_METHODOLOGY.md.
- docs/NETWORK_METHODOLOGY.md.
- docs/CARTOGRAPHIC_GUIDELINES.md.
- docs/SECURITY.md.
- docs/THREAT_MODEL.md.
- docs/VALIDATION.md.
- docs/DELIVERY.md.

Mantenha TASKS.md atualizado durante toda a implementação.

Identifique tarefas:

- Concluídas.
- Parcialmente concluídas.
- Bloqueadas.
- Não iniciadas.
- Fora do escopo.

Não marque tarefas como concluídas sem evidências.

# 67. RELATÓRIOS CIENTÍFICOS

Crie:

- reports/DATA_ACQUISITION.md.
- reports/DATA_QUALITY.md.
- reports/STORAGE_BUDGET.md.
- reports/DEMOGRAPHIC_FINDINGS.md.
- reports/TRANSPORT_COVERAGE.md.
- reports/ACCESSIBILITY_ANALYSIS.md.
- reports/H3_AND_MAUP.md.
- reports/SPATIAL_AUTOCORRELATION.md.
- reports/SPATIAL_INEQUALITY.md.
- reports/TERRITORIAL_CLUSTERING.md.
- reports/NETWORK_ANALYSIS.md.
- reports/LOCATION_ALLOCATION.md.
- reports/SENSITIVITY_ANALYSIS.md.
- reports/PERFORMANCE_BENCHMARK.md.
- reports/REPRODUCIBILITY.md.

Cada relatório deve apresentar:

- Objetivo.
- Dados.
- Cobertura.
- Metodologia.
- Parâmetros.
- Resultados.
- Evidências.
- Limitações.
- Instruções de reprodução.

Quando não houver dados suficientes, registre a impossibilidade de executar a análise.

Não preencha relatórios com resultados fictícios.

# 68. TRILHA DE APRENDIZADO

Crie uma pasta learning/.

Desenvolva documentação educacional detalhada sobre:

- Fundamentos de GIS.
- Dados vetoriais.
- Dados raster.
- Sistemas de coordenadas.
- GeoPandas.
- Shapely.
- GeoParquet.
- DuckDB Spatial.
- SQL espacial.
- Spatial Join.
- Spatial Overlay.
- Buffer Analysis.
- H3.
- MAUP.
- Estatística espacial.
- Moran's I.
- LISA.
- Getis-Ord Gi*.
- Análise de redes.
- OSMnx.
- NetworkX.
- Isócronas.
- Acessibilidade.
- Clustering espacial.
- Location-Allocation.
- Cartografia digital.
- Engenharia de Dados Geoespaciais.
- Reprodutibilidade científica.

Relacione cada conceito com implementações reais do projeto.

Inclua exemplos de código, interpretação, limitações e exercícios de investigação.

O objetivo é permitir que o proprietário do projeto compreenda e explique tecnicamente as decisões em entrevistas profissionais.

# 69. ESTUDO DE CASO PARA PORTFÓLIO

Crie:

docs/PORTFOLIO_CASE_STUDY.md

Estruture o estudo de caso em:

- Contexto.
- Problema de pesquisa.
- Motivação.
- Perguntas analíticas.
- Fontes de dados.
- Engenharia de Dados.
- Arquitetura.
- Qualidade.
- Metodologia geoespacial.
- Estatística espacial.
- Análise de acessibilidade.
- Análise de redes.
- Modelagem.
- Simulações.
- Identidade visual.
- Resultados reais.
- Limitações.
- Aprendizados.
- Próximos passos.

Não invente impactos sociais.

Não invente clientes.

Não invente validação institucional.

Não apresente o projeto como contratado por órgãos públicos.

Identifique-o como projeto independente de investigação e portfólio profissional.

# 70. CAPTURAS REAIS DA INTERFACE

Após implementar a aplicação, execute-a.

Utilize Playwright para produzir capturas reais.

Crie:

- docs/screenshots/01-overview.png.
- docs/screenshots/02-territorial-intelligence.png.
- docs/screenshots/03-urban-mobility.png.
- docs/screenshots/04-accessibility.png.
- docs/screenshots/05-demographic-intelligence.png.
- docs/screenshots/06-spatial-inequality.png.
- docs/screenshots/07-network-analysis.png.
- docs/screenshots/08-geospatial-laboratory.png.
- docs/screenshots/09-data-catalog.png.
- docs/screenshots/10-reports.png.

Produza capturas mobile complementares.

Otimize o tamanho das imagens.

Não gere mockups para representar a aplicação implementada.

Não utilize a referência visual como captura da aplicação.

As imagens devem representar páginas efetivamente renderizadas.

Revise:

- Hierarquia.
- Legibilidade.
- Contraste.
- Consistência.
- Mapas.
- Legendas.
- Estados.
- Gráficos.
- Responsividade.
- Fidelidade à identidade visual.

# 71. AUDITORIA TÉCNICA INTERNA

Crie:

docs/TECHNICAL_AUDIT.md

Audite:

- Arquitetura.
- Código.
- Dependências.
- Segurança.
- Aquisição.
- Armazenamento.
- Licenças.
- Integridade dos dados.
- Sistemas de coordenadas.
- Geometrias.
- SQL espacial.
- Estatística.
- Estimativas populacionais.
- Redes.
- Simulações.
- API.
- Interface.
- Performance.
- Testes.
- Reprodutibilidade.

Classifique achados em:

- Crítico.
- Alto.
- Médio.
- Baixo.
- Informativo.

Corrija problemas dentro do escopo.

Registre evidências e limitações.

Não declare ausência de problemas apenas porque os testes automatizados passaram.

# 72. ORDEM DE IMPLEMENTAÇÃO

Execute o projeto por fases.

Fase 01 — Inspeção do repositório e planejamento.

Fase 02 — Documentação persistente.

Fase 03 — Configuração da arquitetura.

Fase 04 — Gerenciador de aquisição e limites.

Fase 05 — Fixtures demonstrativas.

Fase 06 — Aquisição de malhas municipais.

Fase 07 — Aquisição de população e indicadores.

Fase 08 — Aquisição de setores censitários.

Fase 09 — Aquisição de transporte sobre trilhos.

Fase 10 — Aquisição de recortes de pedestres.

Fase 11 — Pipeline Bronze, Silver e Gold.

Fase 12 — Qualidade geométrica e CRS.

Fase 13 — DuckDB Spatial e modelo analítico.

Fase 14 — Primeira entrega vertical funcional, contendo dados, API, mapa e indicador.

Fase 15 — Inteligência demográfica.

Fase 16 — Cobertura por transporte.

Fase 17 — Acessibilidade e isócronas.

Fase 18 — H3 e MAUP.

Fase 19 — Estatística espacial.

Fase 20 — Desigualdade territorial.

Fase 21 — Clustering e regressão.

Fase 22 — Análise de redes.

Fase 23 — Simulação de expansão.

Fase 24 — Implementação completa dos módulos.

Fase 25 — Catálogo e relatórios.

Fase 26 — Otimização.

Fase 27 — Notebooks.

Fase 28 — Testes e CI.

Fase 29 — Docker.

Fase 30 — Documentação educacional.

Fase 31 — Estudo de caso.

Fase 32 — Capturas reais.

Fase 33 — Auditoria técnica.

Fase 34 — Correções finais.

Fase 35 — Pull Request.

Priorize a entrega vertical funcional antes de expandir horizontalmente a quantidade de funcionalidades.

Não deixe toda a validação para o final.

# 73. CRITÉRIOS DE CONCLUSÃO

O projeto somente poderá ser declarado concluído dentro do escopo efetivamente validado quando:

- A aplicação iniciar corretamente.
- O pipeline for reproduzível.
- A aquisição automatizada estiver implementada.
- Os limites de armazenamento forem respeitados.
- A cobertura dos dados estiver documentada.
- As fontes estiverem identificadas.
- As geometrias estiverem validadas.
- Os sistemas de coordenadas estiverem corretos.
- Os indicadores forem calculados.
- Os resultados forem reconciliados.
- Os mapas forem interativos.
- Os módulos implementados forem funcionais.
- As metodologias forem documentadas.
- Os testes relevantes forem executados.
- A interface estiver revisada.
- Os relatórios estiverem disponíveis.
- Os notebooks executados estiverem identificados.
- A documentação de reprodução estiver completa.
- A auditoria técnica estiver registrada.
- Nenhum resultado fictício estiver sendo apresentado como real.

Se dados reais não puderem ser adquiridos, declare explicitamente que o projeto está concluído apenas como demonstração técnica ou implementação parcial, conforme o caso.

Não declare a investigação científica da RMSP concluída sem dados reais suficientes.

# 74. PULL REQUEST

Trabalhe em uma branch dedicada.

Utilize commits claros.

Não faça merge automaticamente.

Crie ou atualize um Pull Request para main.

Inclua:

- Resumo.
- Arquitetura.
- Fontes adquiridas.
- Cobertura.
- Funcionalidades.
- Resultados científicos.
- Testes.
- Benchmarks.
- Limitações.
- Capturas.
- Instruções de execução.

Confirme que os arquivos necessários foram efetivamente enviados ao repositório.

Não deixe resultados finais apenas em diretórios temporários do ambiente.

# 75. RELATÓRIO FINAL DE ENTREGA

Ao finalizar a execução, apresente um relatório detalhado contendo:

1. Estado geral do projeto.
2. Arquitetura implementada.
3. Tecnologias efetivamente utilizadas.
4. Fontes investigadas.
5. Fontes adquiridas.
6. Fontes indisponíveis.
7. URLs e referências utilizadas.
8. Licenças.
9. Datas de referência.
10. Cobertura territorial.
11. Quantidade de municípios.
12. Quantidade de setores censitários.
13. Quantidade de estações.
14. Quantidade de linhas confirmadas.
15. Quantidade de nós e arestas.
16. Quantidade de registros.
17. Tamanho dos downloads.
18. Tamanho dos dados processados.
19. Armazenamento total.
20. Verificação dos limites.
21. Resultados de qualidade.
22. Reconciliação populacional.
23. Indicadores demográficos.
24. Resultados de cobertura.
25. Resultados de acessibilidade.
26. Resultados H3 e MAUP.
27. Resultados de estatística espacial.
28. Resultados de desigualdade.
29. Resultados de clustering.
30. Resultados de regressão.
31. Resultados de redes.
32. Resultados de simulações.
33. Benchmarks.
34. Testes Python.
35. Testes dbt.
36. Testes Playwright.
37. Notebooks executados.
38. Estado do Docker.
39. Estado da CI.
40. Capturas produzidas.
41. Problemas encontrados.
42. Correções realizadas.
43. Decisões técnicas.
44. Limitações científicas.
45. Funcionalidades pendentes.
46. Instruções de execução.
47. Branch.
48. Commit final.
49. Pull Request.
50. Avaliação objetiva do estado de conclusão.

Diferencie resultados efetivamente observados de funcionalidades planejadas.

Não invente resultados para preencher o relatório.

# 76. INSTRUÇÃO FINAL

Inicie imediatamente a implementação.

Não responda apenas com um planejamento.

Não produza somente documentação.

Não produza somente um protótipo.

Não aguarde aprovação intermediária.

Implemente, execute, valide, documente e revise o projeto.

O objetivo final é construir uma plataforma profissional de Geospatial Data Science que demonstre domínio de Engenharia de Dados, análise territorial, estatística espacial, redes, acessibilidade, cartografia e desenvolvimento de produtos analíticos.

Preserve a identidade visual Editorial Geospatial Intelligence aprovada pelo usuário.

Respeite rigorosamente os limites de aquisição e armazenamento.

Priorize dados reais, metodologia científica, honestidade analítica e reprodutibilidade.

MOVE GEOSPATIAL ANALYTICS

Uma cidade não é igualmente acessível para todos.
## Continuação · dados reais parciais

O perfil REAL PARTIAL pode combinar censos municipais, infraestrutura histórica documentada e amostras setoriais de origem pública. A referência de cada camada, o universo do denominador e a disponibilidade por análise devem acompanhar seus resultados. Para o Censo, preserve observações de 2000, 2010 e 2022. Use união de buffers em CRS métrico e compare área territorial, população amostral e distância em rede como medidas distintas. A topologia operacional e a confirmação do serviço exigem evidências próprias. Consulte `docs/DELIVERY.md` para o escopo validado.
