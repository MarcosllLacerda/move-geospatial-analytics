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

## Verificação pré-merge sobre 7298901

| Gravidade | Achado | Estado |
|---|---|---|
| Médio | O resultado do cenário permanecia visível após alterar o raio. | Corrigido. A alteração invalida a simulação anterior. Playwright verifica o desaparecimento e o novo resultado de 500 m. |
| Médio | Playwright verificava a legenda do raio, mas não o valor populacional após cada filtro. | Corrigido. O teste exige 17,60% a 1.000 m pelo método areal, 71,43% a 2.000 m pelo método areal e 70,67% pelo centroide. |
| Baixo | A tabela de agrupamentos real chamava os municípios de setores. A mensagem da API de redes descrevia incorretamente as fontes disponíveis. | Corrigidos os dois rótulos. |
| Médio | A data da malha alternativa e a licença de redistribuição da amostra permanecem desconhecidas. | Limitação mantida. A estimativa populacional continua restrita à amostra e as exportações continuam municipais. |
| Informativo | A CI offline usa DEMO. | O perfil real foi verificado localmente com o cache das seis fontes. |

`python -m scripts.audit_real` confere os seis SHA-256, 39 códigos nos três censos, 201 pontos, 169 elegíveis, 200 setores e CRS EPSG:31983. A associação por ponto é reproduzida com `covers` por município. O script recalcula as áreas por interseção individual e união dos buffers, incluindo reconciliação municipal dentro de 1 m². Nenhum dado bruto novo foi adquirido.

- **Cobertura de área.** 127,7897 / 403,1024 / 961,6990 km² a 500 / 1.000 / 2.000 m. A sequência é monotônica e fica abaixo da área da união territorial.
- **Cobertura amostral.** 95.326 residentes. Ponderação areal 4,8360% / 17,6028% / 71,4256%. Centroide 5,0375% / 17,1401% / 70,6680%.
- **Densidade municipal.** Moran I Queen 0,332551 (p=0,003) e KNN 0,549780 (p=0,002), sem isolados, com 999 permutações e seed 35. A 5%, LISA ajustado detectou 1 município em Queen e 6 em KNN. Gi* ajustado detectou 0 em Queen e 6 em KNN. Os testes locais usam ajuste separado por método e não decorrem do p global.
- **Modelagem exploratória.** Cálculo direto de Silhouette confirmou 0,694091 para os grupos atribuídos. ARI mediano reportado pela subamostragem 1,0. Mínimos quadrados independentes reproduziram R² 0,311417 e Breusch–Pagan p=0,0001834. Moran dos resíduos reportado 0,1531 (p=0,057). A heterocedasticidade e a sensibilidade aos pesos limitam a leitura inferencial.
- **Segurança.** URLs HTTPS restritas ao catálogo e hosts permitidos, redirecionamentos desativados, limites de bytes e inspeção ZIP no código e na suíte local. SQL usa consultas fixas, a API restringe parâmetros e a interface usa texto para os tooltips. Não foi feito teste contra fontes externas. A revisão se limita a aplicação local, dados conhecidos e controles exercitados pela suíte.
