# Metodologia geoespacial

A malha real é filtrada pelos 39 códigos e reprojetada em EPSG:31983. A área tabular usa geometria poligonal validada. O frontend usa uma cópia simplificada a 45 m em CRS métrico antes da conversão para EPSG:4326. Sobreposições são quantificadas pela diferença entre soma de áreas e união. O contorno externo e a compatibilidade temporal com malhas censitárias ainda exigem referência independente.

Em DEMO, células H3 nas resoluções 7–9 são selecionadas por interseção aproximada e refinadas por interseção poligonal métrica. O algoritmo reconcilia a área por setor e aloca população à grade na proporção da área, com normalização das áreas dos fragmentos. Densidade usa apenas a área intersectada. MAUP compara distribuição e Gini da densidade nas três escalas; a alocação uniforme afeta a interpretação no H3.
