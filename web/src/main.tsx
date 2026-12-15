import { useEffect, useState } from 'react'
import type { ReactNode } from 'react'
import { createRoot } from 'react-dom/client'
import { QueryClient, QueryClientProvider, useMutation } from '@tanstack/react-query'
import type { FeatureCollection } from 'geojson'
import { MapView } from './Map'
import type { Layer } from './Map'
import { api, base, fmt, useData } from './data'
import type { Metadata, Row } from './data'
import '@fontsource/inter/latin-400.css'
import '@fontsource/inter/latin-500.css'
import '@fontsource/inter/latin-600.css'
import '@fontsource/space-grotesk/latin-500.css'
import '@fontsource/space-grotesk/latin-700.css'
import '@fontsource/ibm-plex-mono/latin-400.css'
import './style.css'

const modules = [
  ['overview','Visão geral','O território em perspectiva','Geografia, população e infraestrutura em uma leitura integrada.'],
  ['territorial','Território','Inteligência territorial','Compare áreas, distribuição e efeitos da escala escolhida.'],
  ['mobility','Mobilidade','Mobilidade urbana','Estações e ligações no recorte com infraestrutura disponível.'],
  ['accessibility','Acessibilidade','Acessibilidade','Compare proximidade em linha reta e alcance em uma rede de pedestres.'],
  ['demography','Demografia','Inteligência demográfica','Observe a distribuição da população e compare os períodos disponíveis.'],
  ['inequality','Desigualdade','Desigualdade espacial','Investigue a distribuição de cobertura e a dependência entre setores vizinhos.'],
  ['networks','Redes','Análise de redes','Explore os componentes, as conexões e as medidas de centralidade.'],
  ['lab','Laboratório','Laboratório geoespacial','Teste hipóteses de expansão em um cenário separado da linha de base.'],
  ['catalog','Catálogo','Catálogo de dados','Verifique origem, abrangência, licença e rastreabilidade dos dados.'],
  ['reports','Relatórios','Relatórios analíticos','Exporte os indicadores, limites territoriais e metadados da execução.'],
] as const
type Page = typeof modules[number][0]
const route = (): Page => modules.find(([id]) => id === location.hash.slice(1))?.[0] ?? 'overview'
const metrics: Record<string,[string,string]> = {
  area_km2:['Área territorial','km²'],
  density:['Densidade demográfica','hab./km²'],
  population:['População','hab.'],
  stations:['Estações elegíveis','estações'],
  stations_per_100k:['Estações por 100 mil habitantes','estações/100 mil hab.'],
  population_share_pct:['Participação metropolitana','%'],
  growth_pct_2010_2022:['Crescimento 2010–2022','%'],
  covered_area_pct:['Cobertura territorial','%'],
}
const query = new QueryClient({defaultOptions:{queries:{staleTime:60_000,retry:false}}})
type Resource = {rows?: Row[]; layer?: FeatureCollection; [key: string]: unknown}
type Coverage = Resource & {covered:number; outside:number; population:number; coverage_pct:number | null; area_km2:number;
  scope?:string; population_reference?:number; station_reference?:number}
type TerritorialCoverage = Resource & {area_km2:number;covered_area_pct:number;uncovered_km2:number;
  overlap_km2:number;station_count:number;reference:number}
type History = {rows: Row[];series:Row[]}
type Candidate = {lon:number;lat:number}
type ScenarioResult = {baseline:number;expanded:number;gain:number;chosen:Row[];result:Coverage | TerritorialCoverage;unit:string}

function Stat({label, value, unit}: {label: string; value: ReactNode; unit?: string}) {
  return <div className="stat"><span>{label}</span><strong>{value}{unit && <small> {unit}</small>}</strong></div>
}

function Table({rows, columns}: {rows: Row[]; columns: [string,string][]}) {
  if (!rows.length) return <p className="muted">Nenhum registro disponível para este recorte.</p>
  return <div className="table-scroll" tabIndex={0}><table><thead><tr>{columns.map(([key,label]) =>
    <th key={key} scope="col">{label}</th>)}</tr></thead>
    <tbody>{rows.map((row,index) => <tr key={`${row.id ?? ''}-${index}`}>{columns.map(([key]) =>
      <td key={key}>{key==='year'?row[key]:fmt(row[key] as string | number | null, key === 'q' || key === 'p' ? 4 : 2)}</td>)}</tr>)}</tbody>
  </table></div>
}

function Bars({rows, value, label, unit, onSelect, selected}: {
  rows:Row[]; value:string;label:string;unit:string;onSelect?:(id:string)=>void;selected?:string
}) {
  const visible = rows.filter(row => typeof row[value]==='number')
  const maximum = Math.max(...visible.map(row => Number(row[value])),1)
  if (!visible.length) return <p className="muted">Indicador indisponível para o recorte atual.</p>
  return <div className="bars">{visible.map((row,index) => {
    const clickable = onSelect && row.id
    const content = <><span>{row[label]}</span><span className="bar-track"><i style={{width:`${Number(row[value])/maximum*100}%`}}/></span>
      <b>{fmt(row[value] as number,1)} <small>{unit}</small></b></>
    return clickable
      ? <button key={String(row.id)} className={`bar ${row.id===selected?'active':''}`} onClick={() => onSelect(String(row.id))}>{content}</button>
      : <div className="bar" key={index}>{content}</div>
  })}</div>
}

function Empty({children}: {children:ReactNode}) {
  return <div className="empty"><strong>Análise indisponível neste perfil</strong><p>{children}</p></div>
}

function App() {
  const [page,setPage] = useState<Page>(route)
  useEffect(() => {
    function navigate() { setPage(route()); window.scrollTo({top:0, behavior:'instant'}) }
    window.addEventListener('hashchange',navigate)
    return () => window.removeEventListener('hashchange',navigate)
  },[])
  const result = useData<Metadata>('metadata')
  const meta = result.data
  return <>
    <a className="skip" href="#content" onClick={event=>{event.preventDefault();document.getElementById('content')?.focus()}}>Ir para o conteúdo</a>
    <header className="header"><div className="header-content">
      <a href="#overview" className="brand" aria-label="Move, visão geral"><span className="brand-mark" aria-hidden="true"><i/><i/><i/></span>
        <span><b>move<span>.</span></b><small>GEOSPATIAL ANALYTICS</small></span></a>
      <nav aria-label="Módulos">{modules.map(([id,label]) => <a key={id} href={`#${id}`}
        aria-current={id===page?'page':undefined}>{label}</a>)}</nav>
      <span className="mode"><i/>{meta?.mode ?? 'Conectando'}</span>
    </div></header>
    <main id="content" tabIndex={-1}>
      {result.isPending && <p className="status" role="status">Carregando dados da execução…</p>}
      {result.error && <p className="status error" role="alert">{result.error.message} <button onClick={() => result.refetch()}>Tentar novamente</button></p>}
      {meta && <Workspace key={page} page={page} meta={meta}/>}
    </main>
    <footer><div><a href="#overview" className="footer-brand">move.</a><span>Inteligência geoespacial</span></div>
      <div>{meta?.mode==='DEMO'?'Dados sintéticos • demonstração técnica':'Região Metropolitana de São Paulo'}<span>{meta?.run_id}</span></div></footer>
  </>
}

function Workspace({page,meta}: {page:Page;meta:Metadata}) {
  const [,label,title,description] = modules.find(([id]) => id===page)!
  const simulation = meta.mode==='DEMO'
  const realStations = !simulation && meta.layers.includes('stations')
  const territorialAvailable = !simulation && Boolean(meta.capabilities?.territorial_coverage)
  const realDemography = !simulation && meta.summary.population!==null
  const canSimulate = simulation || territorialAvailable
  const hasSpatial = simulation || realDemography
  const hasCensusSample = Boolean(meta.capabilities?.census_sample)
  const hasSampleCoverage = Boolean(meta.capabilities?.population_coverage)
  const [metric,setMetric] = useState(meta.summary.population===null?'area_km2':'density')
  const [territory,setTerritory] = useState('')
  const [scale,setScale] = useState('territories')
  const [meters,setMeters] = useState(1000)
  const [method,setMethod] = useState('area')
  const [stationFilter,setStationFilter] = useState('eligible')
  const [spatialMetric,setSpatialMetric] = useState('density')
  const [resolution,setResolution] = useState(8)
  const [minutes,setMinutes] = useState(10)
  const [speed,setSpeed] = useState(4.5)
  const [station,setStation] = useState('E1')
  const [destination,setDestination] = useState('E3')
  const [weights,setWeights] = useState('queen')
  const [algorithm,setAlgorithm] = useState('kmeans')
  const [k,setK] = useState(3)
  const [point,setPoint] = useState<Candidate>()
  const [candidates,setCandidates] = useState<Candidate[]>([])
  const [selectCount,setSelectCount] = useState(0)
  const allCandidates = point ? [...candidates,point] : candidates
  const [layerEnabled,setLayerEnabled] = useState(true)
  const hasMap = page!=='catalog' && page!=='reports'
  const territoryData = useData<FeatureCollection>('layers/territories',hasMap)
  const indicators = useData<{rows:Row[];total:number}>('indicators')
  const stations = useData<FeatureCollection>('layers/stations',
    (simulation || realStations) && ['overview','mobility','accessibility','networks','lab'].includes(page))
  const lines = useData<FeatureCollection>('layers/lines',meta.layers.includes('lines') &&
    ['overview','mobility','networks'].includes(page))
  const tracts = useData<FeatureCollection>('layers/tracts',(simulation && page==='inequality') || ((simulation || hasCensusSample) && page==='territorial' && scale==='tracts') ||
    (hasSampleCoverage && page==='accessibility'))
  const hex = useData<Resource>(`h3?resolution=${resolution}`,(simulation || hasCensusSample) && page==='territorial' && scale==='hex')
  const maup = useData<Resource>(`maup?resolution=${resolution}`,(simulation || hasCensusSample) && page==='territorial' && scale==='hex')
  const stationHexes = useData<Resource>(`station-h3?resolution=${resolution}`,
    territorialAvailable && page==='territorial' && scale==='station-hex')
  const coveredTerritory = useData<TerritorialCoverage>(`territorial-coverage?meters=${meters}`,
    territorialAvailable && ['overview','mobility','accessibility','lab','reports','inequality'].includes(page))
  const coverage = useData<Coverage>(`coverage?meters=${meters}&method=${method}`,
    (simulation && ['overview','mobility','accessibility','lab'].includes(page)) ||
    (hasSampleCoverage && page==='accessibility'))
  const sensitivity = useData<Coverage>(`coverage?meters=${meters}&method=${method==='area'?'centroid':'area'}`,
    (simulation || hasSampleCoverage) && page==='accessibility')
  const history = useData<History>(`population${territory?`?code=${territory}`:''}`,page==='demography')
  const isochrones = useData<Resource>(`isochrones?station=${station}&minutes=${minutes}&speed=${speed}`,simulation && page==='accessibility')
  const path = useData<Resource>(`accessibility?origin=${station}&destination=${destination}`,simulation && page==='accessibility')
  const spatial = useData<Resource>(`spatial-statistics?weights=${weights}&metric=${spatialMetric}`,hasSpatial && page==='inequality')
  const inequality = useData<Resource>(
    !simulation && ['density','covered_area_pct','stations_per_100k'].includes(spatialMetric)
      ? `inequality?metric=${spatialMetric}` : 'inequality',hasSpatial && page==='inequality')
  const cluster = useData<Resource>(`clustering?k=${k}&algorithm=${algorithm}`,(simulation || territorialAvailable && realDemography) && page==='inequality')
  const associations = useData<Resource>('association',(simulation || territorialAvailable && realDemography) && page==='inequality')
  const network = useData<Resource>('networks',simulation && page==='networks')
  const sources = useData<Row[]>('sources',page==='catalog')
  const scenario = useMutation({mutationFn: () => api<ScenarioResult>('scenarios',{
    method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({meters,points:allCandidates,select_count:selectCount||null})})})
  const rows = indicators.data?.rows ?? []
  const selected = rows.find(row => row.id===territory)
  const [metricLabel,unit] = metrics[metric]
  const mapMetric = scale==='station-hex' ? 'stations' :
    !simulation && page==='accessibility' && coveredTerritory.data ? 'covered_area_pct' :
      !simulation && page==='inequality' ? spatialMetric : metric
  const stationFeatures = stations.data?.features.filter(item =>
    (simulation || (stationFilter==='all' || item.properties?.eligible)) &&
    (!territory || simulation || item.properties?.territory_id===territory)) ?? []
  const stationRows = stationFeatures.map(item => item.properties as Row)
  const groups = new Map<string,number>()
  for (const row of stationRows.filter(row=>row.eligible)) {
    for (const line of String(row.line).split(' / ')) groups.set(line,(groups.get(line)??0)+1)
  }
  const stationLines = [...groups].sort(([left],[right])=>left.localeCompare(right,'pt-BR', {numeric:true}))
    .map(([name,count])=>({name,count}))
  const stationNames = new Map(rows.map(row=>[row.id,row.name]))
  const sourceGeometry = territoryData.data
  const ranking = [...rows].sort((a,b) => Number(b[metric] ?? -1)-Number(a[metric] ?? -1))
  const mapLayers: Layer[] = []
  const coverageByMunicipality = new Map((coveredTerritory.data?.rows??[]).map(row=>[row.id,row.covered_area_pct]))
  const coverageMap = sourceGeometry && coveredTerritory.data ? {...sourceGeometry,
    features:sourceGeometry.features.map(item => ({...item, properties:{...item.properties,
      covered_area_pct:coverageByMunicipality.get(item.properties?.id)??null}}))} : sourceGeometry
  const territorialLayer = page==='territorial' && scale==='tracts' ? tracts.data :
    page==='territorial' && scale==='hex' ? hex.data?.layer :
      page==='territorial' && scale==='station-hex' ? stationHexes.data?.layer :
        page==='accessibility' || (page==='inequality' && mapMetric==='covered_area_pct') ? coverageMap : sourceGeometry
  if (territorialLayer) mapLayers.push({id:page==='territorial'?scale:'territories',name:metrics[mapMetric]?.[0]??metricLabel,data:territorialLayer})
  const statisticalUnits = simulation ? tracts.data : sourceGeometry
  if (page==='inequality' && statisticalUnits && spatial.data?.rows) {
    const values = new Map(spatial.data.rows.map(row=>[row.id,row.cluster]))
    const colors: Record<string,string> = {HH:'#c66b4e',LL:'#326c80',HL:'#cbf360',LH:'#c9a6bc'}
    mapLayers.push({id:'lisa',name:'LISA · clusters significativos',data:{type:'FeatureCollection',
      features:statisticalUnits.features.flatMap(item=>{
        const cluster = String(values.get(item.properties?.id))
        return colors[cluster] ? [{...item,properties:{...item.properties,name:`${item.properties?.name??item.properties?.id} · ${cluster}`,color:colors[cluster]}}] : []
      })}})
  }
  if (stations.data) mapLayers.push({id:'stations',name:simulation?'Estações simuladas':'Estações · Citylines.co',
    data:{type:'FeatureCollection',features:stationFeatures}})
  if (lines.data) mapLayers.push({id:'lines',name:simulation?'Ligações simuladas':'Segmentos físicos · Citylines.co',data:lines.data})
  if (hasSampleCoverage && page==='accessibility' && tracts.data)
    mapLayers.push({id:'census-sample',name:'Amostra de setores · Censo 2022',data:tracts.data})
  if (simulation && layerEnabled && coverage.data?.layer && ['mobility','accessibility','lab'].includes(page))
    mapLayers.push({id:'coverage',name:`Buffer de ${meters} m`,data:coverage.data.layer})
  if (layerEnabled && coveredTerritory.data?.layer && ['mobility','accessibility','lab'].includes(page))
    mapLayers.push({id:'territorial-coverage',name:`Buffer de ${meters} m`,data:coveredTerritory.data.layer})
  if (isochrones.data?.layer) mapLayers.push({id:'isochrone',name:'Envoltória de alcance',data:isochrones.data.layer})
  if (path.data?.layer?.features.length) mapLayers.push({id:'route',name:'Caminho estimado',data:path.data.layer})
  if (scenario.data?.result.layer) mapLayers.push({id:'scenario',name:'Cobertura hipotética',data:scenario.data.result.layer})
  if (allCandidates.length && page==='lab') mapLayers.push({id:'point',name:'Pontos candidatos',data:{type:'FeatureCollection',
    features:allCandidates.map((item,index)=>({type:'Feature',geometry:{type:'Point',coordinates:[item.lon,item.lat]},
      properties:{name:`Candidato ${index+1}`}}))}})
  const unavailable = !simulation && (
    (page==='mobility' && !realStations) || (['accessibility','lab'].includes(page) && !territorialAvailable) ||
    (page==='inequality' && !realDemography) || page==='networks'
  )
  const errors = [territoryData,indicators,stations,lines,tracts,hex,maup,stationHexes,coveredTerritory,coverage,sensitivity,history,isochrones,path,
    spatial,inequality,cluster,associations,network,sources].flatMap(result => result.error ? [result.error.message] : [])
  const territorySelect = <label>Território<select aria-label="Território" value={territory} onChange={e=>setTerritory(e.target.value)}>
    <option value="">Todo o recorte</option>{rows.map(row=><option key={String(row.id)} value={String(row.id)}>{row.name}</option>)}</select></label>
  const metricSelect = <label>Indicador<select aria-label="Indicador" value={metric} onChange={e=>setMetric(e.target.value)}>
    <option value="area_km2">Área territorial</option><option value="population" disabled={meta.summary.population===null}>População</option>
    <option value="density" disabled={meta.summary.population===null}>Densidade demográfica</option>
    {realDemography && <option value="population_share_pct">Participação metropolitana</option>}
    {rows[0]?.growth_pct_2010_2022!=null && <option value="growth_pct_2010_2022">Crescimento 2010–2022</option>}
    {territorialAvailable && realDemography && <option value="stations_per_100k">Estações por 100 mil habitantes</option>}
  </select></label>
  const radius = <label>Raio <select aria-label="Raio" value={meters} onChange={e=>{setMeters(+e.target.value);scenario.reset()}}>
    {[500,1000,1500,2000].map(r=><option key={r} value={r}>{fmt(r)} m</option>)}</select></label>
  const options = stations.data?.features.map(item => <option key={item.properties?.id} value={item.properties?.id}>{item.properties?.name}</option>)
  return <>
    <section className={`hero ${page==='overview'?'hero-home':''}`}>
      <div className="hero-content">
        <div className="eyebrow"><span/> {page==='overview'?'INTELIGÊNCIA TERRITORIAL':label.toUpperCase()}</div>
        <h1>{page==='overview'?<>O território<br/>em <em>perspectiva.</em></>:title}</h1>
        <p>{page==='overview' && !simulation?'Uma leitura da Região Metropolitana de São Paulo a partir dos limites municipais e das fontes públicas disponíveis.':description}</p>
      </div>
      <div className="hero-meta"><span>ÁREA DE ESTUDO</span><strong>{meta.territory}</strong>
        <span>REFERÊNCIA DA MALHA</span><strong>{meta.reference}</strong>
        {meta.summary.population_year && <><span>CENSO</span><strong>{meta.summary.population_year}</strong></>}
        {meta.quality.rail?.rail_features !== undefined && <><span>RECORTE FERROVIÁRIO</span><strong>{meta.quality.rail.reference_year}</strong></>}
        {simulation && <p>Territórios e dados artificiais.</p>}</div>
    </section>
    {!!errors.length && <p className="status error" role="alert">{Array.from(new Set(errors)).join(' • ')}</p>}
    {page==='overview' && <section className="stats-wrap" aria-label="Indicadores principais">
      <Stat label={simulation?'Territórios artificiais':'Municípios com limites'} value={fmt(meta.summary.territories)}/>
      <Stat label="Área territorial" value={fmt(meta.summary.area_km2,1)} unit="km²"/>
      <Stat label={meta.summary.population_year?`População · Censo ${meta.summary.population_year}`:"População no recorte"} value={fmt(meta.summary.population)} unit={meta.summary.population===null?undefined:'hab.'}/>
      <Stat label={territorialAvailable?`Estações elegíveis · ${meta.quality.rail?.reference_year}`:"Estações mapeadas"}
        value={fmt(territorialAvailable?meta.summary.eligible_stations:meta.summary.stations)}/>
    </section>}
    <section className="sheet">
      {unavailable && <Empty>O catálogo identifica as fontes ainda necessárias para esta análise. Consulte os limites territoriais disponíveis no mapa.</Empty>}
      {hasMap && <div className="section-head"><div><span className="eyebrow dark">CARTOGRAFIA</span>
        <h2>{page==='overview'?'Atlas metropolitano':page==='lab'?'Cenário de expansão':'Mapa de análise'}</h2></div>
        <div className="controls">
          {['overview','territorial','demography'].includes(page) && <>{territorySelect}{metricSelect}</>}
          {page==='territorial' && (simulation || territorialAvailable || hasCensusSample) && <label>Escala<select value={scale} onChange={e=>setScale(e.target.value)}>
            <option value="territories">Território</option>
            {(simulation || hasCensusSample) && <><option value="tracts">{simulation?'Setor':'Amostra de setores'}</option>
              <option value="hex">{simulation?'H3':'H3 da amostra censitária'}</option></>}
            {territorialAvailable && <option value="station-hex">Estações por H3</option>}</select></label>}
          {page==='territorial' && ['hex','station-hex'].includes(scale) && <label>Resolução H3<select value={resolution} onChange={e=>setResolution(+e.target.value)}>
            {[7,8,9].map(r=><option key={r}>{r}</option>)}</select></label>}
          {(simulation || territorialAvailable) && ['mobility','accessibility','lab'].includes(page) && radius}
          {realStations && page==='mobility' && <>{territorySelect}<label>Condição<select value={stationFilter}
            onChange={e=>setStationFilter(e.target.value)}><option value="eligible">Elegíveis no recorte histórico</option>
            <option value="all">Todos os pontos catalogados</option></select></label></>}
          {(simulation || territorialAvailable) && page==='mobility' && <label className="inline"><input type="checkbox" checked={layerEnabled}
            onChange={e=>setLayerEnabled(e.target.checked)}/> Mostrar cobertura</label>}
          {(simulation || hasSampleCoverage) && page==='accessibility' && <label>Método<select value={method} onChange={e=>setMethod(e.target.value)}>
            <option value="area">Ponderação areal</option><option value="centroid">Centroide</option></select></label>}
        </div>
      </div>}
      {hasMap && <div className={page==='overview'?'atlas atlas-home':'atlas'}>
        <div>
          <MapView layers={mapLayers} metric={mapMetric} unit={metrics[mapMetric]?.[1]??unit}
            real={!simulation} selected={territory} onSelect={setTerritory}
            onPoint={page==='lab'&&canSimulate?(candidate)=>{setPoint(candidate);scenario.reset()}:undefined}/>
          <div className="map-caption"><span>{meta.territory} · EPSG:4326</span><span>Cartografia temática · {simulation?'fixture Move':meta.boundary_attribution??'IBGE / Geodata BR'}</span></div>
          {!simulation && (stations.data || lines.data) &&
            <p className="muted">Dados ferroviários © Citylines.co via Sampa 4u · ODbL 1.0 / DbCL 1.0 · recorte histórico.</p>}
          {territoryData.isPending && <p role="status" className="muted">Carregando limites territoriais…</p>}
        </div>
        {page==='overview' && <aside className="ranking"><span className="eyebrow dark">COMPARAÇÃO TERRITORIAL</span>
          <h3>{metricLabel}</h3><p>{selected ? `${selected.name} · ${fmt(selected[metric] as number,1)} ${unit}` :
            'Selecione um território na lista ou no mapa.'}</p>
          <Bars rows={ranking.slice(0,6)} value={metric} label="name" unit={unit} onSelect={setTerritory} selected={territory}/>
          <a href="#territorial" className="text-link">Explorar territórios <svg width="13" height="13" viewBox="0 0 16 16" aria-hidden="true"
            focusable="false"><path d="M4 12 12 4M6 4h6v6" fill="none" stroke="currentColor" strokeWidth="1.6"/></svg></a></aside>}
      </div>}
      {page==='overview' && <div className="note"><strong>{simulation?'Sobre a demonstração':'Cobertura da execução'}</strong>
        <p>{simulation?'Modelos e dados artificiais permitem reproduzir as análises sem consultar fontes externas.':
          realDemography ? 'A densidade usa a população censitária e a área poligonal calculada. A data da malha alternativa não foi informada pela fonte.' :
            'Os limites municipais estão disponíveis. Consulte o catálogo para conferir a cobertura das outras fontes.'}</p></div>}
      {page==='territorial' && <><h3>Indicadores territoriais</h3>
        <Table rows={scale==='station-hex'?stationHexes.data?.rows??[]:selected && scale==='territories'?[selected]:scale==='hex'?hex.data?.rows??[]:scale==='tracts'?
          tracts.data?.features.map(item=>item.properties as Row)??[]:ranking}
          columns={scale==='station-hex'?[['id','Célula H3'],['stations','Estações elegíveis']]:scale==='territories'?[[ 'name','Território'],['area_km2','Área (km²)'],['population','População'],['density','Densidade (hab./km²)'],
            ...(realDemography?[['population_share_pct','Participação (%)'],['growth_rank_2010_2022','Ranking de crescimento']] as [string,string][]:[])]:
          [['id','Código'],['area_km2','Área (km²)'],['population','População']]}/>
        {maup.data && <><h3>Sensibilidade à escala</h3>{!simulation && <p className="muted">{String(maup.data.scope)}. Comparação restrita à mesma amostra.</p>}<Table rows={maup.data.rows??[]} columns={[
          ['scale','Escala'],['units','Unidades'],['population','População conservada'],['gini','Gini da densidade'],['median','Densidade mediana']]}/></>}</>}
      {page==='mobility' && simulation && <><h3>Estações no recorte artificial</h3><Table rows={stations.data?.features.map(item=>item.properties as Row)??[]}
        columns={[['name','Estação'],['line','Linha'],['status','Operação']]}/></>}
      {page==='mobility' && realStations && <>
        <h3>Estações do recorte histórico</h3>
        <p className="muted">A condição vem dos anos e segmentos da fonte. A operação atual de cada estação permanece sem confirmação.</p>
        <Table rows={stationRows.map(row=>({...row,municipality:stationNames.get(row.territory_id)??row.territorial_match}))}
          columns={[['name','Estação'],['municipality','Município'],['modality','Modalidade'],['line','Linhas da fonte'],['status','Condição histórica']]}/>
        {territorialAvailable && <><h3>Distribuição municipal</h3><p className="muted">Zero representa ausência de registro elegível no recorte.</p>
          <Table rows={selected?[selected]:rows} columns={[['name','Município'],['stations','Estações elegíveis'],
            ['stations_km2','Estações/km²'],['stations_per_100k','Estações/100 mil hab.']]}/>
          <h3>Estações elegíveis por linha da fonte</h3>
          <p className="muted">Um complexo de integração pode aparecer em mais de uma linha.</p>
          <Table rows={stationLines} columns={[['name','Linha'],['count','Estações']]}/></>}
      </>}
      {page==='accessibility' && territorialAvailable && <>
        <div className="stats-wrap inner">
          <Stat label="Área coberta" value={fmt(coveredTerritory.data?.area_km2,2)} unit="km²"/>
          <Stat label="Cobertura territorial" value={fmt(coveredTerritory.data?.covered_area_pct,2)} unit="%"/>
          <Stat label="Área descoberta" value={fmt(coveredTerritory.data?.uncovered_km2,2)} unit="km²"/>
          <Stat label="Área em dois ou mais buffers" value={fmt(coveredTerritory.data?.overlap_km2,2)} unit="km²"/>
        </div>
        <p className="muted">Proximidade em linha reta à infraestrutura do recorte de {coveredTerritory.data?.reference??meta.quality.rail?.reference_year}.
          Tempos de viagem e caminhadas por rede permanecem indisponíveis.</p>
        <div className="controls inline-controls">{territorySelect}</div>
        <h3>Cobertura por município</h3>
        <Table rows={(coveredTerritory.data?.rows??[]).filter(row=>!territory||row.id===territory)}
          columns={[['name','Município'],['area_km2','Área (km²)'],['covered_km2','Coberta (km²)'],
            ['covered_area_pct','Cobertura (%)'],['uncovered_km2','Descoberta (km²)']]}/>
        {hasSampleCoverage ? <div className="note"><h3>Cobertura populacional · amostra censitária</h3>
          <p>{coverage.data?.scope}. Denominador restrito aos {fmt(meta.summary.sample_tracts)} setores da amostra.
            Censo {coverage.data?.population_reference??2022} e estações do recorte histórico {coverage.data?.station_reference??meta.quality.rail?.reference_year}.</p>
          <div className="stats-wrap inner">
            <Stat label="População da amostra" value={fmt(coverage.data?.population)}/>
            <Stat label="Cobertura estimada da amostra" value={fmt(coverage.data?.coverage_pct,2)} unit="%"/>
            <Stat label="Cobertura pelo outro método" value={fmt(sensitivity.data?.coverage_pct,2)} unit="%"/>
          </div>
          <p>O método areal supõe distribuição uniforme dentro de cada setor. O centroide classifica o setor inteiro.</p></div> :
          <Empty>População setorial insuficiente para estimar quantos moradores estão dentro dos buffers.</Empty>}
      </>}
      {page==='accessibility' && simulation && <>
        <div className="stats-wrap inner"><Stat label="População estimada coberta" value={fmt(coverage.data?.covered)}/>
          <Stat label="Área coberta" value={fmt(coverage.data?.area_km2,2)} unit="km²"/>
          <Stat label="Estimativa pelo outro método" value={fmt(sensitivity.data?.covered)}/>
          <Stat label="Distância na rede" value={fmt(path.data?.meters as number | null)} unit="m"/></div>
        <p className="muted">A ponderação areal supõe distribuição uniforme. A envoltória dos nós alcançáveis aproxima o alcance a pé.</p>
        <h3>Experimento de caminhada</h3>
        <div className="controls inline-controls"><label>Origem<select value={station} onChange={e=>setStation(e.target.value)}>{options}</select></label>
          <label>Destino<select value={destination} onChange={e=>setDestination(e.target.value)}>{options}</select></label>
          <label>Tempo<select value={minutes} onChange={e=>setMinutes(+e.target.value)}>{[5,10,15,20].map(v=><option key={v} value={v}>{v} min</option>)}</select></label>
          <label>Velocidade<select value={speed} onChange={e=>setSpeed(+e.target.value)}>{[3,4.5,6].map(v=><option key={v} value={v}>{fmt(v,1)} km/h</option>)}</select></label>
        </div><p role="status">{String(path.data?.state??'')} · {fmt(isochrones.data?.reachable as number)} nós alcançáveis</p></>}
      {page==='demography' && <><h3>População por período</h3>
        {history.data?.series.length ? <><Bars rows={history.data.series} label="year" value="population" unit="hab."/>
          <Table rows={history.data.series} columns={[['year','Ano'],['territories','Territórios'],['population','População'],['growth_pct','Variação (%)'],['annual_pct','Taxa anual (%)'],['growth_abs','Variação (hab.)'],['share_pct','Participação (%)'],
            ['share_change_pp','Variação da participação (p.p.)'],['kind','Tipo']] }/>
        </> : <Empty>Contagens censitárias ainda não validadas neste perfil.</Empty>}</>}
      {page==='inequality' && hasSpatial && <>
        <div className="stats-wrap inner"><Stat label={simulation?"Gini da cobertura":`Gini · ${metrics[String(inequality.data?.metric??'density')]?.[0]}`} value={fmt(inequality.data?.gini as number,3)}/>
          <Stat label={`I de Moran · ${metrics[spatialMetric]?.[0]}`} value={fmt(spatial.data?.moran_i as number,3)}/>
          <Stat label="Pseudo p-valor" value={fmt(spatial.data?.pseudo_p as number,4)}/>
          <Stat label="Correlação de Spearman" value={fmt(associations.data?.spearman as number,3)}/></div>
        <p className="muted">Os resultados exploram dependência espacial e associação entre variáveis agregadas.</p>
        <div className="controls inline-controls">{!simulation && <label>Variável espacial<select value={spatialMetric}
          onChange={e=>setSpatialMetric(e.target.value)}><option value="density">Densidade demográfica</option>
          <option value="population">População</option>
          {rows[0]?.growth_pct_2010_2022!=null && <option value="growth_pct_2010_2022">Crescimento 2010–2022</option>}
          {territorialAvailable && <><option value="covered_area_pct">Cobertura territorial</option>
            <option value="stations_per_100k">Estações por 100 mil habitantes</option></>}
          </select></label>}<label>Vizinhança<select value={weights} onChange={e=>setWeights(e.target.value)}>
          <option value="queen">Queen</option><option value="knn">4 vizinhos mais próximos</option></select></label>
          <label>Agrupamento<select value={algorithm} onChange={e=>setAlgorithm(e.target.value)}>
            <option value="kmeans">K-means</option><option value="hierarchical">Hierárquico</option></select></label>
          <label>Grupos<select value={k} onChange={e=>setK(+e.target.value)}>{[2,3,4,5,6].map(v=><option key={v}>{v}</option>)}</select></label></div>
        <h3>Indicadores locais</h3><Table rows={spatial.data?.rows??[]} columns={[['id',simulation?'Setor':'Município (código)'],['local_i','Moran local'],['q','q ajustado'],['cluster','Quadrante significativo'],['gi_z','Gi* z'],['gi_q','Gi* q']]}/>
        {spatial.data && <p className="muted">{fmt(spatial.data.observations as number)} unidades · {fmt(spatial.data.permutations as number)} permutações ·
          {fmt(spatial.data.isolates as number)} isoladas · ajuste Benjamini–Hochberg</p>}
        <h3>Perfis territoriais · Silhouette {fmt(cluster.data?.silhouette as number,3)}</h3>
        {cluster.data && <p className="muted">Estabilidade por subamostragem · ARI mediano {fmt(cluster.data.stability_ari_median as number,3)} ·
          {fmt(cluster.data.stability_repeats as number)} repetições.</p>}
        {!simulation && associations.data && <p className="muted">Regressão exploratória da cobertura territorial sobre densidade ·
          R² {fmt(associations.data.r_squared as number,3)} · Breusch–Pagan p={fmt(associations.data.breusch_pagan_p as number,4)}.</p>}
        <Table rows={cluster.data?.rows??[]} columns={[['id',simulation?'Setor':'Município (código)'],['cluster','Grupo exploratório']]}/></>}
      {page==='networks' && simulation && <><div className="stats-wrap inner"><Stat label="Nós" value={fmt(network.data?.nodes as number)}/>
        <Stat label="Arestas" value={fmt(network.data?.edges as number)}/><Stat label="Maior componente" value={fmt(network.data?.baseline_largest_component as number)}/>
        <Stat label="Componente após experimento" value={fmt(network.data?.experimental_largest_component as number)}/></div>
        <h3>Centralidade no grafo sintético</h3><Table rows={network.data?.rows??[]} columns={[
          ['id','Estação'],['degree','Grau'],['betweenness','Intermediação'],['closeness','Proximidade']]}/></>}
      {page==='lab' && canSimulate && <div className="note"><h3>Candidato hipotético</h3>
        <p>{simulation?'Selecione um ponto dentro da malha artificial. A comparação usa ponderação por área.':
          'Selecione um ponto na RMSP para maximizar área coberta em km². A referência é o recorte histórico da infraestrutura.'}</p>
        <div className="controls inline-controls"><label>Longitude<input aria-label="Longitude" type="number" step="any" value={point?.lon??''}
          onChange={e=>{setPoint({lon:+e.target.value,lat:point?.lat??0});scenario.reset()}}/></label>
          <label>Latitude<input aria-label="Latitude" type="number" step="any" value={point?.lat??''}
          onChange={e=>{setPoint({lon:point?.lon??0,lat:+e.target.value});scenario.reset()}}/></label>
          <button className="action" disabled={!point||candidates.length>=4} onClick={()=>{
            if (point) {setCandidates([...candidates,point]);setPoint(undefined);scenario.reset()}
          }}>Guardar ponto</button>
          <label>Instalações<select value={selectCount} onChange={e=>{setSelectCount(+e.target.value);scenario.reset()}}>
            <option value={0}>Todos os pontos</option>
            {allCandidates.map((_,index)=><option key={index} value={index+1}>{index+1} pela cobertura</option>)}
          </select></label>
          <button className="action" disabled={!allCandidates.length||scenario.isPending||selectCount>allCandidates.length}
            onClick={()=>scenario.mutate()}>Simular cobertura</button></div>
        {candidates.length>0 && <p>{candidates.length} pontos guardados <button onClick={()=>{
          setCandidates([]);setSelectCount(0);scenario.reset()
        }}>Limpar candidatos</button></p>}
        {scenario.error && <p role="alert">{scenario.error.message}</p>}
        {scenario.data && <div className="stats-wrap inner" role="status"><Stat label="Linha de base" value={fmt(scenario.data.baseline,2)} unit={scenario.data.unit}/>
          <Stat label="Cenário hipotético" value={fmt(scenario.data.expanded,2)} unit={scenario.data.unit}/><Stat label="Ganho estimado" value={fmt(scenario.data.gain,2)} unit={scenario.data.unit}/></div>}
        {!!scenario.data?.chosen.length && <Table rows={scenario.data.chosen} columns={[
          ['candidate','Candidato selecionado'],['marginal_gain','Ganho marginal estimado']]}/>}</div>}
      {page==='catalog' && <div className="catalog">{sources.data?.map(row=><article key={String(row.id)} className="source">
        <div className="source-top"><span className="eyebrow dark">{row.id}</span><span className="state">{row.state}</span></div>
        <h3>{row.name}</h3><p>{row.institution}</p>
        <dl>{([['reference','Referência'],['license','Licença'],['version','Versão'],['format','Formato'],['bytes','Tamanho em bytes'],
          ['records','Registros brutos'],['provenance','Cadeia de origem'],['scope','Cobertura'],['acquired_at','Aquisição'],['sha256','SHA-256'],['detail','Observação']] as const)
          .filter(([key])=>row[key]).map(([key,label])=><div key={key}><dt>{label}</dt><dd>{row[key]}</dd></div>)}</dl>
        {row.url && <a className="text-link" href={String(row.url)} target="_blank" rel="noreferrer">Abrir fonte ↗</a>}</article>)}</div>}
      {page==='reports' && <div className="report"><h2>Exportações da execução</h2><p>{meta.territory} · {meta.reference} · {meta.mode}</p>
        <div className="exports">{(['html','csv','geojson','geoparquet'] as const).map(format=><a className="action"
          href={`${base}exports/${format}`} key={format} download>{format==='html'?'Relatório HTML':format.toUpperCase()} ↓</a>)}</div>
        {territorialAvailable && <p className="muted">Cov. territorial em 1.000 m · {fmt(coveredTerritory.data?.covered_area_pct,2)}% ·
          Citylines.co / Sampa 4u; ODbL 1.0 / DbCL 1.0.</p>}
        <h3>Qualidade geométrica</h3><Table rows={[{records:meta.quality.records,repaired:meta.quality.repaired,overlap_area_km2:meta.quality.overlap_area_km2,crs:meta.quality.crs}]} columns={[['records','Geometrias'],['repaired','Reparadas'],['overlap_area_km2','Sobreposição (km²)'],['crs','CRS métrico']]}/>
        <p className="muted">ID da execução {meta.run_id}</p></div>}
    </section>
  </>
}

createRoot(document.getElementById('root')!).render(<QueryClientProvider client={query}><App/></QueryClientProvider>)
