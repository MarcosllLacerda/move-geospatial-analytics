# Decisões técnicas

- GeoParquet conserva CRS e geometria científica. DuckDB agrega a parte tabular; GeoPandas e Shapely executam as operações espaciais enquanto o endpoint oficial de extensões do DuckDB estiver bloqueado. A consulta espacial de referência está em `sql/spatial.sql`.
- O frontend usa React, TypeScript, TanStack Query e MapLibre, com fontes empacotadas e sem tiles remotos. As tabelas HTML dão acesso aos dados geográficos essenciais. Não houve necessidade de deck.gl, Plotly ou TanStack Table na escala validada.
- Os perfis usam artefatos independentes. DEMO inclui geometrias artificiais; REAL PARTIAL usa fronteiras públicas e deixa atributos indisponíveis como nulos.
- O arquivo estadual alternativo fica abaixo do teto individual de 50 MB. A extração do recorte usa códigos oficiais fixados e reconcilia o conjunto de 39 chaves. A data da malha alternativa não permite alegar equivalência temporal com 2022.
- Validação por fixtures e SQL tipado substitui dbt nesta entrega. Moran e Gi* usam NumPy/SciPy para tornar pesos, padronização e inferência explícitos. Redes artificiais usam NetworkX.
