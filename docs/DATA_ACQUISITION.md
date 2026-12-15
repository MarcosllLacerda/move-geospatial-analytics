# Aquisição

Execute `python -m move.cli acquire`. O catálogo fixa HTTPS e destinos permitidos, recusa redirecionamentos e codificações inesperadas, limita streaming, verifica tamanho e formato, calcula SHA-256 e registra data, licença e estado. A segunda execução valida o checksum antes de reutilizar o cache. Uma interrupção transitória recebe uma tentativa adicional. Uma transferência incompleta é removida; retomada por HTTP Range está pendente.

O analisador ZIP valida caminhos, links, contagem, limite expandido e CRC; as fontes ativas usam JSON. O catálogo de execução fica em `data/bronze/manifest.json`. Datas com referência desconhecida são registradas como tal.
