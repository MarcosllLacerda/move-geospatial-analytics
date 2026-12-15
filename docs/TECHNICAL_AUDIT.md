# Auditoria técnica

| Gravidade | Achado | Evidência e resolução |
|---|---|---|
| Alto | Cobertura científica parcial | Censos municipais e cobertura territorial reproduzidos. A amostra de 200 setores não sustenta estimativa para toda a cidade ou RMSP. Serviço operacional, caminhadas e uso do solo ainda sem dados integrados. |
| Médio | Malha alternativa sem referência temporal | Geometrias e 39 chaves verificadas. Densidades usam área poligonal. A comparação oficial de área e a harmonização temporal ficaram bloqueadas por 403 do IBGE/GeoFTP. |
| Médio | Atualidade ferroviária | O inventário analítico usa dados anuais congelados em 31/12/2025. A distribuição não confirma operação atual. O pipeline preserva datas, IDs originais e estados de elegibilidade. |
| Médio | Licença do espelho setorial | A amostra decorre da malha original do IBGE com atribuição. Termos de redistribuição do espelho não declarados. Camada usada para análise local, sem exportação específica dos setores. |
| Médio | Aquisição incompleta | HTTPS, manifesto, limites e lock foram validados. Retomada Range e descoberta automática continuam pendentes. |
| Médio | DuckDB Spatial indisponível | Origem oficial da extensão respondeu 403 e a biblioteca local não contém o binário. GeoPandas/Shapely realizam as operações espaciais. |
| Médio | Inferência exploratória | Pesos alteram Moran, há heterocedasticidade na associação linear e indicadores possuem escalas diferentes. Diagnósticos e amplitude científica constam dos relatórios. |
| Baixo | Glifo do atlas, respostas JSON e seleção cartográfica | A seta foi substituída por SVG. Nulos ferroviários são serializados como null. O mapa identifica escala, unidade e ausência de dados. |
| Informativo | Execução local | API local com limites de entrada e resposta. Auditoria multiusuário, WCAG integral e desempenho de produção estão fora desta validação. |
