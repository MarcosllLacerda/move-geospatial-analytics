# Trilha prática de análise geoespacial

Gere o perfil DEMO antes dos exercícios. Use os 12 notebooks e compare as observações com os relatórios. As coordenadas e valores são artificiais. Para testar a origem e os limites de disponibilidade, reproduza também REAL PARTIAL.

## 1 · Vetores, CRS e processamento

Em GIS vetorial, pontos representam estações, linhas codificam conexões e polígonos são unidades territoriais. Em rasters, o fenômeno aparece como uma grade regular de amostras. O projeto não processa rasters nesta entrega. Um raster de uso do solo permitiria substituir área total pela área urbanizada na ponderação, desde que resolução e época fossem compatíveis. O H3 indexa vetores por células hexagonais; isso por si só não transforma os dados em raster.

```python
from move.pipeline import load_profile
import geopandas as gpd
g = gpd.read_parquet(load_profile("DEMO") / "silver" / "territories.parquet")
print(g.crs, (g.area / 1e6).sum())
```

Exercício: converta para EPSG:4326 e explique por que a unidade angular não serve para buffers de 500 m. No notebook 02, confronte a soma das áreas com a área da união e investigue como detectar lacunas com uma referência independente. Explore o Parquet com GeoPandas para manter a geometria e com DuckDB para agregar os atributos. Compare as exigências de CRS no `sql/spatial.sql`.

## 2 · Junção, overlay e desenho de buffers

Uma junção espacial transfere atributos quando geometrias satisfazem um predicado. Overlay constrói a geometria resultante. Em `move/analysis.py`, dissolva buffers e compare o resultado com a soma das áreas de buffers separados para estações próximas. Observe por que preservar a população de cada setor exige repartir áreas entre células H3, sem fazer uma junção N:N que multiplique população.

Exercício: rode os notebooks 04 e 06. Passe de 500 m para 2.000 m e verifique se a cobertura cresce com o raio. Compare a mediana de densidade em municípios, setores e H3. Explique por que os resultados mudam com a unidade de agregação (MAUP).

## 3 · Estatística e agrupamentos

Moran global compara valores centrados com a média espacial dos vizinhos. LISA localiza quadrantes de similaridade ou contraste; a significância considera simultaneamente vários testes por meio do ajuste BH. Gi* usa uma soma local que inclui a unidade. Refaça o cálculo com Queen e KNN no notebook 07. Compare o peso da vizinhança com o efeito de alterar a resolução H3.

Exercício: altere o conjunto de atributos de clustering no notebook 09. Justifique a padronização e audite outliers em vez de atribuir rótulos aos territórios. Examine por que Pearson, Spearman e regressão simples sobre 24 setores artificiais não validam uma hipótese social.

## 4 · Redes, isócronas e cenários

Em NetworkX, o peso da aresta é comprimento, e Dijkstra encontra caminho de menor custo. OSMnx pode construir grafos de pedestres baseados em OpenStreetMap após confirmar área, tags e licença; a rede desta execução é sintética. Confira em notebook 05 a ausência de caminho entre componentes e discuta a diferença entre distância e tempo. Compare a geometria da envoltória de alcance com os pontos efetivamente atingidos.

Exercício: no notebook 11, compare ganhos marginais de três candidatos. Descreva como um algoritmo guloso de localização-alocação deve recalcular a massa ainda não coberta a cada escolha. Em uma análise real, liste quais restrições seriam necessárias antes de interpretar o resultado como cenário de planejamento.

## 5 · Cartografia e reprodutibilidade

A separação Bronze/Silver/Gold conserva a origem e evita simplificação científica inadvertida. O mapa em EPSG:4326 tem uma rampa fixa por indicador; o cálculo fica em EPSG:31983. Use as abas territoriais, verifique o catálogo e compare chaves e totais da exportação CSV com GeoParquet. No notebook 12, diferencie cache aquecido de execução fria e memória Python de memória total do processo.

Exercício: gere uma captura para cada perfil e explique o que cada indicador permite afirmar. Mostre ao leitor onde conferir o checksum, o método, a data da observação e o ID de execução.
