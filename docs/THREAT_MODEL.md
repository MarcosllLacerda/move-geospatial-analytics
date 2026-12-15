# Modelo de ameaças

| Ameaça | Controle |
|---|---|
| SSRF e redirecionamento | Catálogo fechado, HTTPS, nomes de host permitidos, redirecionamento desativado |
| Arquivos excessivos e ZIP traversal | Limites por item, streaming, disco, expansão, membros e inspeção sem extração |
| Mutação arbitrária / injeção | API de leitura e simulação em memória, SQL fixo, parâmetros Pydantic |
| Exposição de arquivos | Caminhos construídos internamente; static mount aponta para web/dist |
| XSS | React escapa labels, popups por textContent e relatório HTML por escape |
| Denegação de serviço | Parâmetros e payload limitados, cache pequeno, teto de memória do DuckDB |

A aplicação depende dos controles do host. Uso público multiusuário exigiria autenticação, quota por usuário, telemetria e revisão adicional de origens e dados.
