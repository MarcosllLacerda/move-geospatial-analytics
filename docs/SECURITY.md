# Segurança

Uso local com loopback. A API expõe somente caminhos tipados e operações predefinidas. Não há endpoints de SQL livre ou execução de scripts. GeoJSON tem teto de resposta; cenários têm corpo de até 4 KiB e cinco pontos. O mapa insere labels com textContent, o catálogo usa links fixos da ingestão e o relatório HTML escapa campos de texto. Dados do repositório são agregados.
