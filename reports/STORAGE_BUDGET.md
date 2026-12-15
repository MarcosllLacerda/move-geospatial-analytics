# Orçamento de armazenamento

| Rubrica | Observação | Limite padrão |
|---|---:|---:|
| Maior download e total transferido na aquisição inicial | 1.891.817 bytes | 50 MB/item e 300 MB/execução |
| GeoJSON de municípios entregue ao mapa | 97.270 bytes | 5 MB/resposta |
| Dados processados em uma inspeção de desenvolvimento, incluindo revisões | 243.672 bytes | 200 MB |
| Dados em disco na mesma inspeção, incluindo saídas locais de notebooks | 2.163.474 bytes | 1 GB |
| Dados demonstrativos no Git | Gerador, sem datasets materializados | 25 MB |

A medição de disco varia com versões retidas e notebooks. Rode `python -m move.cli storage` para atualizar. Os limites são decimais e excluem dependências.
