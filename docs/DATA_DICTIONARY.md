# Dicionário

| Artefato | Chave | Campos centrais |
|---|---|---|
| Silver territories | id | Código IBGE textual ou código DEMO, nome, população opcional, geometria, área km² |
| Silver tracts | id | Código artificial, territory_id N:1, população inteira e área km² |
| Silver stations / lines | id | Nome, linha, estado sintético e geometria |
| Gold indicators | id | Área km², população, densidade em habitantes/km² |
| Gold history | id + year | População do ano, tipo de observação |
| Gold connections | par de ids | Ligação física sintética explicitamente declarada |
| Camada H3 calculada | endereço H3 | Área efetiva da interseção e população fracionária alocada |

A ausência vira null. O total municipal só representa observações disponíveis; consulte `populated_territories`. Não agregue densidades por soma. Evite unir setores e estações antes de agregar, pois a cardinalidade pode multiplicar medidas.
