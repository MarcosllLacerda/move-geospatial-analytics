# Distribuições, associação e regressão exploratória

O Gini entre municípios, com peso igual para cada município, é 0,580 para densidade, 0,644 para estações por 100 mil habitantes e 0,684 para cobertura territorial a 1.000 m. A ausência de registro de estações representa zero no inventário, e cada distribuição usa sua própria unidade.

Na associação de densidade com cobertura territorial, Pearson = 0,558 e Spearman = 0,666 para 39 unidades. A regressão linear simples teve R² = 0,311. O diagnóstico Breusch–Pagan retornou p = 0,000183. O intervalo OLS disponível na API é exploratório, pois a variância dos erros não parece constante. Moran dos resíduos com Queen retornou I = 0,1531 e pseudo p = 0,057, sem evidência clara a 5%. As estimativas espaciais e o pequeno universo limitam inferência causal e generalização. Reproduza com `/api/v1/association`, `/api/v1/inequality` e notebook 08.
