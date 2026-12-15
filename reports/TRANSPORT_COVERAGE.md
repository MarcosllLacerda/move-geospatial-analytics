# Cobertura territorial e populacional da amostra

A união dos buffers das 169 estações elegíveis foi interseccionada com o limite da RMSP. O numerador territorial mede área, não pessoas.

| Raio | Área coberta (km²) | Percentual da RMSP | Área em pelo menos dois buffers (km²) |
|---:|---:|---:|---:|
| 500 m | 127,79 | 1,61% | 4,74 |
| 1000 m | 403,10 | 5,07% | 97,80 |
| 2000 m | 961,70 | 12,10% | 556,59 |

Os percentuais são monotônicos, a soma das interseções municipais corresponde à união metropolitana dentro de 10⁻⁶ km² e a área total não foi superada.

### Amostra experimental de população

A população de 95.326 residentes em 200 setores de Água Rasa e Alto de Pinheiros foi ponderada pela fração de área. O resultado supõe distribuição interna uniforme. A população corresponde a 2022 e a infraestrutura ao recorte de 31/12/2025.

| Raio | Ponderação areal | Centroide |
|---:|---:|---:|
| 500 m | 4,84% | 5,04% |
| 1000 m | 17,60% | 17,14% |
| 2000 m | 71,43% | 70,67% |

A amostra não estima cobertura de São Paulo ou da metrópole inteira. Reproduza com `/api/v1/territorial-coverage`, `/api/v1/coverage` e notebook 04.
