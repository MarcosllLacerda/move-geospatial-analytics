# Reprodutibilidade

1. Crie o ambiente Python 3.12 e instale o lock. Compile o frontend via lock npm.
2. Execute `python -m move.cli acquire`, `python -m move.cli process --mode REAL_PARTIAL` e `python -m move.cli process --mode DEMO`.
3. Inicie dois servidores em portas distintas com `MOVE_MODE` correspondente. A saúde indica modo e ID. Compare release, checksums e universo territorial.
4. Rode a CI offline ou use `MOVE_TEST_REAL=1` e `MOVE_REAL_URL` para a verificação complementar com os dados locais.
5. Execute `python -m scripts.run_notebooks`. As saídas vão para `data/notebook-runs/`.
6. Rode `python -m scripts.benchmark --mode REAL_PARTIAL` e a variante DEMO. Consulte [benchmark](PERFORMANCE_BENCHMARK.md).

A continuação executou os 12 notebooks. Os notebooks 01–04 e 06–11 incluem consulta a fontes, qualidade ou análises reais parciais. O notebook 05 preserva somente a análise sintética da caminhada, e o 12 mede a fixture. As bases externas permanecem em Bronze no ambiente de execução.
