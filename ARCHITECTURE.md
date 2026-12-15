# Arquitetura

```mermaid
flowchart LR
    A[Fontes públicas] --> B[Bronze: cache e manifesto]
    B --> S[Silver: geometrias e chaves]
    F[Fixture sintética isolada] --> S
    S --> G[Gold: indicadores e GeoParquet]
    G --> P[FastAPI]
    P --> W[React e MapLibre]
    G --> N[Jupyter e exportações]
```

O perfil selecionado determina o diretório, a população elegível e as análises disponíveis. DEMO usa uma malha artificial; a disponibilidade de recursos em REAL PARTIAL depende do manifesto. O navegador recebe apenas camadas compactas em longitude e latitude.

## Continuação real

Bronze registra o censo municipal revisado, o histórico, geodados de trilhos e a amostra setorial. Silver harmoniza os códigos, preserva geometria científica em EPSG:31983, associa pontos a municípios e consolida complexos declarados. Gold agrega população, crescimento e densidade e conserva a origem. A API calcula cobertura territorial e cobertura da amostra em rotas próprias, sob limites de payload. A disponibilidade é derivada do manifesto processado e deixa o grafo operacional restrito às fontes efetivamente validadas. O formato GeoParquet conserva os metadados de origem da exportação.
