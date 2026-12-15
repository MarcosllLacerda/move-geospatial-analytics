from dataclasses import dataclass
from urllib.parse import urlencode

# Lei complementar paulista 1.139/2011, art. 3º. Identificadores IBGE.
RMSP = frozenset("""
3503901 3505708 3506607 3509007 3509205 3510609 3513009 3513801 3515004
3515103 3515707 3516309 3516408 3518305 3518800 3522208 3522505 3523107
3525003 3526209 3528502 3529401 3530607 3534401 3539103 3539806 3543303
3544103 3545001 3546801 3547304 3547809 3548708 3548807 3549953 3550308
3552502 3552809 3556453
""".split())
MIRROR_REV = "56dca53e56a8082a2d388c9b7f0464c708f6e5d9"


@dataclass(frozen=True)
class Source:
    id: str
    name: str
    institution: str
    url: str
    reference: str
    license: str
    format: str
    scope: str
    version: str


SOURCES = (
    Source("MOVE-01", "Limites municipais", "IBGE",
           "https://servicodados.ibge.gov.br/api/v3/malhas/estados/35?"
           + urlencode({"formato": "application/vnd.geo+json", "intrarregiao": "municipio",
                        "qualidade": "maxima"}),
           "Versão corrente do serviço", "Atribuição ao IBGE", "GeoJSON",
           "São Paulo (UF), filtrado pelos códigos RMSP", "API v3"),
    Source("MOVE-01-ALT", "Limites municipais • distribuição alternativa", "Geodata BR / IBGE",
           f"https://raw.githubusercontent.com/tbrugz/geodata-br/{MIRROR_REV}/geojson/geojs-35-mun.json",
           "Data da malha não especificada pelo distribuidor", "CC0 1.0 (Geodata BR)", "GeoJSON",
           "São Paulo (UF), filtrado pelos códigos RMSP", MIRROR_REV),
    Source("MOVE-04", "População residente • Censo 2022", "IBGE / SIDRA",
           f"https://apisidra.ibge.gov.br/values/t/4714/n6/{','.join(sorted(RMSP))}/v/93/p/2022",
           "2022", "Atribuição ao IBGE", "JSON", "39 municípios", "Tabela 4714, variável 93"),
)
UNAVAILABLE = [
    {"id": "MOVE-02", "name": "Malha de setores censitários", "institution": "IBGE",
     "url": "https://www.ibge.gov.br/geociencias/organizacao-do-territorio/malhas-territoriais.html",
     "state": "Indisponível", "detail": "Recorte censitário dentro do orçamento ainda não validado."},
    {"id": "MOVE-03", "name": "Agregados por setores censitários", "institution": "IBGE",
     "url": "https://www.ibge.gov.br/estatisticas/sociais/populacao/22827-censo-demografico-2022.html",
     "state": "Indisponível", "detail": "Dicionário e relacionamento com setores ainda não validados."},
    {"id": "MOVE-05", "name": "Transporte sobre trilhos", "institution": "OpenStreetMap / operadores",
     "url": "https://overpass-api.de/api/interpreter", "license": "ODbL para dados OSM",
     "state": "Indisponível", "detail": "Proxy recusou conexão com Overpass; operação não confirmada."},
    {"id": "MOVE-06", "name": "Rede de pedestres", "institution": "OpenStreetMap",
     "url": "https://www.openstreetmap.org/copyright", "license": "ODbL",
     "state": "Indisponível", "detail": "Proxy recusou Overpass; recortes locais ainda não validados."},
    {"id": "MOVE-07", "name": "Uso e cobertura do solo", "institution": "MapBiomas",
     "url": "https://brasil.mapbiomas.org/", "state": "Indisponível",
     "detail": "Recorte complementar ainda não adquirido."},
]
