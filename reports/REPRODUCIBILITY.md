# Reprodutibilidade

1. Instale os locks e gere a fixture DEMO conforme o README.
2. Execute os testes sem rede externa.
3. Inicie a API, execute Playwright e valide o estado do perfil.
4. Execute os 12 notebooks com `python -m scripts.run_notebooks`. Saídas locais em `data/notebook-runs/`.
5. Rode `python -m scripts.benchmark`. Registre fim, versões e ambiente junto com os números.
6. Para REAL PARTIAL, reinicie a API com esse modo após aquisição e processamento. Compare SHA-256, origem, escopo e ID da execução.

A execução local gerou os 12 notebooks. Os notebooks 01 e 02 consultam metadados de aquisição ou a malha REAL PARTIAL quando disponível; os experimentos usam DEMO. As camadas brutas podem mudar quando o catálogo é atualizado.
