# Aquisição observada

Em 15/12/2026, o gerenciador recebeu 403 para a malha do IBGE e o SIDRA. A verificação direta também recebeu 403 para Overpass. O fallback Geodata BR respondeu com 1.891.817 bytes, 645 registros estaduais e SHA-256 `dbaf27769eb9bc847043872b41490eafd84fcb78d807690ca0f3757713f7f347`. A distribuição é CC0; a data de referência da malha permanece desconhecida. O recorte correspondeu aos 39 códigos selecionados.

Reproduza com `python -m move.cli acquire`. Confira `data/bronze/manifest.json` e as URLs em [Fontes](../docs/DATA_SOURCES.md).
