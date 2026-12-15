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
