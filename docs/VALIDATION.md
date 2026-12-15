# Validação executada

- Pytest: 17 testes aprovados. Inclui limites, checksums, ZIP, geometrias, reprojeção, união, conservação de população, H3, Moran, caminhos e cenários.
- Ruff: aprovado. Instalação Python e manifesto npm têm hashes/lock.
- TypeScript e build Vite: aprovados. O bundler reportou avisos de diretivas use client da biblioteca de consulta.
- Playwright: cinco testes locais. Navegação e interações nos dez módulos, camadas efetivamente desenhadas, estados e capturas. 390, 768, 1440 e 1920 px.
- REAL PARTIAL no Chromium: mapa renderizado, 39 municípios e estado de indisponibilidade em Acessibilidade observados a 1440 e 390 px.
- 12 notebooks executados. Dois inspecionam fontes ou malha real quando presentes; análises científicas dos notebooks usam DEMO.
- SQL tabular: consulta ao DuckDB executada. DuckDB Spatial bloqueado antes da consulta por ausência da extensão oficial.
- Docker: Compose validado, imagem construída e contêiner iniciado. A interface, o endpoint de saúde e uma estimativa de cobertura DEMO responderam por HTTP.
- QGIS e Power BI: fluxos documentados; execução desktop não realizada. A CI pode ser consultada no Pull Request após publicação.
