# CRS e geometria

Entrada GeoJSON em EPSG:4326, processamento e GeoParquet em EPSG:31983, saída web em longitude/latitude. O recorte real cai entre 48°O e 45°O e dentro da zona UTM 23S. A validação verifica CRS, extensão, chave, nulidade, tipo após reparo, área, sobreposição e multipartes. A diferença de área por reparo integra o manifesto. A validação da acurácia posicional e das lacunas frente a uma malha oficial da mesma época permanece pendente.
