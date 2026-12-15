# Move Geospatial Analytics

Plataforma independente para investigar território, mobilidade e acessibilidade na Região Metropolitana de São Paulo. O perfil **REAL PARTIAL** contém 39 municípios, populações censitárias de 2000, 2010 e 2022, estações e segmentos históricos, cobertura territorial e uma amostra de 200 setores de São Paulo. O perfil **DEMO** oferece 6 territórios artificiais, 24 setores inventados e redes sintéticas com resultados reproduzíveis.

## Executar localmente

Requisitos para os comandos abaixo: Python 3.12 e Node.js 24.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install --require-hashes --only-binary=:all: -r requirements-dev.lock
npm --prefix web ci
npm --prefix web run build
python -m move.cli process --mode DEMO
uvicorn move.api:app --host 127.0.0.1 --port 8765
```

No PowerShell, ative com `& .\.venv\Scripts\Activate.ps1` ou use diretamente `.\.venv\Scripts\python.exe`. Abra a interface em `http://127.0.0.1:8765/` e a documentação da API em `/docs`. Para alterar o frontend, rode `npm --prefix web run dev` em outro terminal com a API em execução.

Para reproduzir o perfil real parcial, pare o servidor, execute os comandos abaixo e reinicie. Dados em `data/` são locais e ignorados pelo Git.

```sh
python -m move.cli acquire
python -m move.cli process --mode REAL_PARTIAL
MOVE_MODE=REAL_PARTIAL uvicorn move.api:app --port 8765
```

Em PowerShell, defina `$env:MOVE_MODE = "REAL_PARTIAL"` na mesma sessão do Uvicorn. O modo `REAL` exige cobertura validada para as análises principais e permanece indisponível. A política de rede pode bloquear IBGE, SIDRA ou Overpass. A aquisição usa distribuições públicas identificadas no catálogo. A geometria municipal alternativa permanece sem data conhecida. A cobertura populacional é restrita à amostra setorial e o recorte das estações representa 31/12/2025.

### Docker, testes e notebooks

```sh
docker compose up --build
python -m pytest -q
ruff check move tests scripts
cd web
npx playwright install chromium
npm test
```

Rode os testes Playwright com o servidor DEMO em execução. `MOVE_CHROMIUM` pode indicar um binário Chromium já instalado. A partir da raiz, rode `python -m scripts.run_notebooks` e `python -m scripts.benchmark` depois de gerar o perfil DEMO. O benchmark mede a fixture em cache aquecido. Use `python -m scripts.benchmark --mode REAL_PARTIAL` para medir o perfil real processado. Execute `MOVE_TEST_REAL=1 python -m pytest -q` e defina `MOVE_REAL_URL` para incluir verificações opt-in de dados reais já adquiridos. No PowerShell, use `$env:MOVE_TEST_REAL = "1"` e `$env:MOVE_REAL_URL = "http://127.0.0.1:8766/"`.

[Arquitetura](ARCHITECTURE.md) · [Fontes](docs/DATA_SOURCES.md) · [Metodologia](docs/GEOSPATIAL_METHODOLOGY.md) · [Entrega](docs/DELIVERY.md) · [Auditoria](docs/TECHNICAL_AUDIT.md) · [Trilha prática](learning/README.md)

O código usa a licença MIT. As condições de uso de cada fonte geográfica constam do catálogo.
