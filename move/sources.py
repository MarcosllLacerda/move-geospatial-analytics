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
BRPOP_REV = "08137ea140484da72f32e3232a6baf45ccc3156a"
RAIL_REV = "bd42923114de7b6a28958c8db420c453336b4957"
BRPOP = f"https://raw.githubusercontent.com/rfsaldanha/brpop/{BRPOP_REV}/data-raw/ibge"
RAIL = f"https://raw.githubusercontent.com/Rafabs/SP-4-u-Web/{RAIL_REV}/public/data/map"
TRACT_REV = "650028a851ced337c015806a4f6244184fa87c16"
RAIL_YEAR = 2025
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
    provenance: str = ""
    redistributable: bool = False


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
           "São Paulo (UF), filtrado pelos códigos RMSP", MIRROR_REV,
           "IBGE → Geodata BR", True),
    Source("MOVE-04", "População residente • Censo 2022", "IBGE / SIDRA",
           f"https://apisidra.ibge.gov.br/values/t/4714/n6/{','.join(sorted(RMSP))}/v/93/p/2022",
           "2022", "Atribuição ao IBGE", "JSON", "39 municípios", "Tabela 4714, variável 93",
           "IBGE/SIDRA", True),
    Source("MOVE-04-9514", "População residente · Censo 2022 revisado", "IBGE / brpop",
           f"{BRPOP}/tabela9514.csv", "2022", "MIT (distribuição brpop); atribuição ao IBGE",
           "CSV", "Tabela municipal compacta, filtrada para os 39 códigos da RMSP", BRPOP_REV,
           "IBGE SIDRA 9514 → brpop/data-raw/ibge", True),
    Source("MOVE-04-HIST", "População residente · Censos 2000 e 2010", "IBGE / brpop",
           f"{BRPOP}/tabela202.csv", "2000 e 2010", "MIT (distribuição brpop); atribuição ao IBGE",
           "CSV", "Tabela municipal compacta, filtrada para os 39 códigos da RMSP", BRPOP_REV,
           "IBGE SIDRA 202 → brpop/data-raw/ibge", True),
    Source("MOVE-05-STATIONS", "Estações metroferroviárias", "Citylines.co / Sampa 4u",
           f"{RAIL}/sao-paulo_stations.geojson", "Publicação 04/08/2026; recorte histórico 31/12/2025",
           "ODbL 1.0 / DbCL 1.0 (Citylines.co)", "GeoJSON", "São Paulo; pontos do sistema metroferroviário",
           RAIL_REV, "Citylines.co → exportação regional preservada pelo Sampa 4u"),
    Source("MOVE-05-LINES", "Segmentos físicos de trilhos", "Citylines.co / Sampa 4u",
           f"{RAIL}/sao-paulo_sections.geojson", "Publicação 04/08/2026; recorte histórico 31/12/2025",
           "ODbL 1.0 / DbCL 1.0 (Citylines.co)", "GeoJSON", "São Paulo; segmentos do sistema metroferroviário",
           RAIL_REV, "Citylines.co → exportação regional preservada pelo Sampa 4u"),
    Source("MOVE-02-SAMPLE", "Setores censitários · amostra de São Paulo", "IBGE / UFABC Urbana",
           f"https://raw.githubusercontent.com/rafaelguerrae/ufabc-urbana/{TRACT_REV}"
           "/data-pipeline/samples/ibge_setores_sp_sample.geojson",
           "Censo 2022; extração documentada em 26/10/2026",
           "IBGE, atribuição; redistribuição do espelho em revisão", "GeoJSON",
           "Primeiros 200 setores de São Paulo, Água Rasa e Alto de Pinheiros", TRACT_REV,
           "IBGE SP_setores_CD2022.gpkg → UFABC Urbana, head(200)"),
)
UNAVAILABLE = [
    {"id": "MOVE-02", "name": "Malha de setores censitários", "institution": "IBGE",
     "url": "https://www.ibge.gov.br/geociencias/organizacao-do-territorio/malhas-territoriais.html",
     "state": "Indisponível", "detail": "GeoFTP bloqueado; o GPKG estadual excede 50 MB. Consulte a amostra MOVE-02-SAMPLE."},
    {"id": "MOVE-03", "name": "Agregados por setores censitários", "institution": "IBGE",
     "url": "https://www.ibge.gov.br/estatisticas/sociais/populacao/22827-censo-demografico-2022.html",
     "state": "Indisponível", "detail": "FTP bloqueado. A amostra atribuída de 200 setores inclui v0001 e CD_SETOR."},
    {"id": "MOVE-05", "name": "Transporte sobre trilhos", "institution": "OpenStreetMap / operadores",
     "url": "https://overpass-api.de/api/interpreter", "license": "ODbL para dados OSM",
     "state": "Indisponível", "detail": "Proxy recusou conexão com Overpass; operação não confirmada."},
    {"id": "MOVE-06", "name": "Rede de pedestres", "institution": "OpenStreetMap",
     "url": "https://www.openstreetmap.org/copyright", "license": "ODbL",
     "state": "Indisponível", "detail": "Proxy recusou Overpass; recortes locais ainda não validados."},
    {"id": "MOVE-07", "name": "Uso e cobertura do solo", "institution": "MapBiomas",
     "url": "https://brasil.mapbiomas.org/", "state": "Indisponível",
     "detail": "Recorte complementar ainda não adquirido."},
    {"id": "ALT-SEADE", "name": "Catálogo estadual e Fundação Seade", "institution": "Governo de São Paulo",
     "url": "https://www.seade.gov.br/", "state": "Bloqueada",
     "detail": "Proxy retornou 403 para Seade e dadosabertos.sp.gov.br; nenhuma tabela validada."},
    {"id": "ALT-IPEA", "name": "Ipeadata e malhas geobr", "institution": "Ipea",
     "url": "https://github.com/ipea/geobr", "state": "Investigada",
     "detail": "Código e metadados públicos; Ipeadata e distribuição Ipea retornaram 403 no proxy."},
    {"id": "ALT-BD", "name": "Catálogo Base dos Dados", "institution": "Base dos Dados",
     "url": "https://basedosdados.org/", "state": "Bloqueada",
     "detail": "Proxy retornou 403 para o catálogo; nenhum recorte obtido."},
    {"id": "ALT-METRO", "name": "Informações oficiais de operação", "institution": "ARTESP / Metrô SP",
     "url": "https://ccm.artesp.sp.gov.br/metroferroviario/", "state": "Bloqueada",
     "detail": "Proxy retornou 403 para CCM ARTESP, Metrô SP e GeoSampa; status presente não verificado."},
    {"id": "ALT-RECONCILIACAO", "name": "Cópia de comparação do Censo 2022", "institution": "Plataformas Cidadania / IBGE",
     "url": "https://github.com/Plataformas-Cidadania/perfil-osc-estatisticas/blob/"
            "54b91cca5389f8af4f4d48bf193a8c1718ed4275/data/Pop2022.csv",
     "state": "Usada na conferência", "license": "GPL-3.0 no repositório",
     "reference": "2022", "format": "CSV", "bytes": 148961,
     "detail": "39/39 valores coincidentes com a distribuição brpop. Fora do pipeline de produção."},
    {"id": "ALT-GEOREDUS", "name": "Metadados censitários GeoReDUS", "institution": "CEM / USP",
     "url": "https://github.com/GeoReDUS/georedus", "state": "Investigada",
     "detail": "CSV encontrado descreve indicadores; não contém observações municipais."},
    {"id": "ALT-SP-MAPAS", "name": "Estações e linhas no SP Mapas", "institution": "Núcleo Digital / PMSP",
     "url": "https://github.com/nucleo-digital/sp-mapas", "state": "Investigada",
     "detail": "Camadas de planejamento antigas e sem licença explícita no repositório. Usado Citylines.co."},
]
