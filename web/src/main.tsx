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
const query = new QueryClient({defaultOptions:{queries:{staleTime:60_000,retry:false}}})
type Resource = {rows?: Row[]; layer?: FeatureCollection; [key: string]: unknown}
type Coverage = Resource & {covered:number; outside:number; population:number; coverage_pct:number | null; area_km2:number}
type History = {rows: Row[];series:Row[]}
type Candidate = {lon:number;lat:number}
type ScenarioResult = {baseline:number;expanded:number;gain:number;chosen:Row[];result:Coverage}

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
  const [metric,setMetric] = useState(meta.summary.population===null?'area_km2':'density')
  const [territory,setTerritory] = useState('')
  const [scale,setScale] = useState('territories')
  const [meters,setMeters] = useState(1000)
  const [method,setMethod] = useState('area')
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
  const stations = useData<FeatureCollection>('layers/stations',simulation && ['overview','mobility','accessibility','networks','lab'].includes(page))
  const lines = useData<FeatureCollection>('layers/lines',simulation && ['overview','mobility','networks'].includes(page))
  const tracts = useData<FeatureCollection>('layers/tracts',simulation && (page==='inequality' || page==='territorial' && scale==='tracts'))
  const hex = useData<Resource>(`h3?resolution=${resolution}`,simulation && page==='territorial' && scale==='hex')
  const maup = useData<Resource>(`maup?resolution=${resolution}`,simulation && page==='territorial' && scale==='hex')
  const coverage = useData<Coverage>(`coverage?meters=${meters}&method=${method}`,
    simulation && ['overview','mobility','accessibility','lab'].includes(page))
  const sensitivity = useData<Coverage>(`coverage?meters=${meters}&method=${method==='area'?'centroid':'area'}`,
    simulation && page==='accessibility')
  const history = useData<History>(`population${territory?`?code=${territory}`:''}`,page==='demography')
  const isochrones = useData<Resource>(`isochrones?station=${station}&minutes=${minutes}&speed=${speed}`,simulation && page==='accessibility')
  const path = useData<Resource>(`accessibility?origin=${station}&destination=${destination}`,simulation && page==='accessibility')
  const spatial = useData<Resource>(`spatial-statistics?weights=${weights}`,simulation && page==='inequality')
  const inequality = useData<Resource>('inequality',simulation && page==='inequality')
  const cluster = useData<Resource>(`clustering?k=${k}&algorithm=${algorithm}`,simulation && page==='inequality')
  const associations = useData<Resource>('association',simulation && page==='inequality')
  const network = useData<Resource>('networks',simulation && page==='networks')
  const sources = useData<Row[]>('sources',page==='catalog')
  const scenario = useMutation({mutationFn: () => api<ScenarioResult>('scenarios',{
    method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({meters,points:allCandidates,select_count:selectCount||null})})})
  const rows = indicators.data?.rows ?? []
  const selected = rows.find(row => row.id===territory)
  const metricLabel = metric==='area_km2'?'Área territorial':metric==='population'?'População':'Densidade demográfica'
  const unit = metric==='density'?'hab./km²':metric==='area_km2'?'km²':'hab.'
  const ranking = [...rows].sort((a,b) => Number(b[metric] ?? -1)-Number(a[metric] ?? -1))
  const mapLayers: Layer[] = []
  const territorialLayer = page==='territorial' && scale==='tracts' ? tracts.data :
    page==='territorial' && scale==='hex' ? hex.data?.layer : territoryData.data
  if (territorialLayer) mapLayers.push({id:page==='territorial'?scale:'territories',name:metricLabel,data:territorialLayer})
  if (page==='inequality' && tracts.data && spatial.data?.rows) {
    const values = new Map(spatial.data.rows.map(row=>[row.id,row.cluster]))
    const colors: Record<string,string> = {HH:'#c66b4e',LL:'#326c80',HL:'#cbf360',LH:'#c9a6bc'}
    mapLayers.push({id:'lisa',name:'LISA · clusters significativos',data:{type:'FeatureCollection',
      features:tracts.data.features.flatMap(item=>{
        const cluster = String(values.get(item.properties?.id))
        return colors[cluster] ? [{...item,properties:{...item.properties,name:`${item.properties?.id} · ${cluster}`,color:colors[cluster]}}] : []
      })}})
  }
  if (stations.data) mapLayers.push({id:'stations',name:'Estações simuladas',data:stations.data})
  if (lines.data) mapLayers.push({id:'lines',name:'Ligações simuladas',data:lines.data})
  if (layerEnabled && coverage.data?.layer && ['mobility','accessibility','lab'].includes(page))
    mapLayers.push({id:'coverage',name:`Buffer de ${meters} m`,data:coverage.data.layer})
  if (isochrones.data?.layer) mapLayers.push({id:'isochrone',name:'Envoltória de alcance',data:isochrones.data.layer})
  if (path.data?.layer?.features.length) mapLayers.push({id:'route',name:'Caminho estimado',data:path.data.layer})
  if (scenario.data?.result.layer) mapLayers.push({id:'scenario',name:'Cobertura hipotética',data:scenario.data.result.layer})
  if (allCandidates.length && page==='lab') mapLayers.push({id:'point',name:'Pontos candidatos',data:{type:'FeatureCollection',
    features:allCandidates.map((item,index)=>({type:'Feature',geometry:{type:'Point',coordinates:[item.lon,item.lat]},
      properties:{name:`Candidato ${index+1}`}}))}})
  const unavailable = !simulation && ['mobility','accessibility','inequality','networks','lab'].includes(page)
  const errors = [territoryData,indicators,stations,lines,tracts,hex,maup,coverage,sensitivity,history,isochrones,path,
    spatial,inequality,cluster,associations,network,sources].flatMap(result => result.error ? [result.error.message] : [])
  const territorySelect = <label>Território<select aria-label="Território" value={territory} onChange={e=>setTerritory(e.target.value)}>
    <option value="">Todo o recorte</option>{rows.map(row=><option key={String(row.id)} value={String(row.id)}>{row.name}</option>)}</select></label>
  const metricSelect = <label>Indicador<select aria-label="Indicador" value={metric} onChange={e=>setMetric(e.target.value)}>
    <option value="area_km2">Área territorial</option><option value="population" disabled={meta.summary.population===null}>População</option>
    <option value="density" disabled={meta.summary.population===null}>Densidade demográfica</option></select></label>
  const radius = <label>Raio <select aria-label="Raio" value={meters} onChange={e=>setMeters(+e.target.value)}>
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
        <span>REFERÊNCIA</span><strong>{meta.reference}</strong>
        {simulation && <p>Territórios e dados artificiais.</p>}</div>
    </section>
    {!!errors.length && <p className="status error" role="alert">{Array.from(new Set(errors)).join(' • ')}</p>}
    {page==='overview' && <section className="stats-wrap" aria-label="Indicadores principais">
      <Stat label={simulation?'Territórios artificiais':'Municípios com limites'} value={fmt(meta.summary.territories)}/>
      <Stat label="Área territorial" value={fmt(meta.summary.area_km2,1)} unit="km²"/>
      <Stat label="População no recorte" value={fmt(meta.summary.population)} unit={meta.summary.population===null?undefined:'hab.'}/>
      <Stat label="Estações mapeadas" value={fmt(meta.summary.stations)}/>
    </section>}
    <section className="sheet">
      {unavailable && <Empty>O catálogo identifica as fontes ainda necessárias para esta análise. Consulte os limites territoriais disponíveis no mapa.</Empty>}
      {hasMap && <div className="section-head"><div><span className="eyebrow dark">CARTOGRAFIA</span>
        <h2>{page==='overview'?'Atlas metropolitano':page==='lab'?'Cenário de expansão':'Mapa de análise'}</h2></div>
        <div className="controls">
          {['overview','territorial','demography'].includes(page) && <>{territorySelect}{metricSelect}</>}
          {page==='territorial' && simulation && <label>Escala<select value={scale} onChange={e=>setScale(e.target.value)}>
            <option value="territories">Território</option><option value="tracts">Setor</option><option value="hex">H3</option></select></label>}
          {page==='territorial' && scale==='hex' && <label>Resolução H3<select value={resolution} onChange={e=>setResolution(+e.target.value)}>
            {[7,8,9].map(r=><option key={r}>{r}</option>)}</select></label>}
          {simulation && ['mobility','accessibility','lab'].includes(page) && radius}
          {simulation && page==='mobility' && <label className="inline"><input type="checkbox" checked={layerEnabled}
            onChange={e=>setLayerEnabled(e.target.checked)}/> Mostrar cobertura</label>}
          {simulation && page==='accessibility' && <label>Método<select value={method} onChange={e=>setMethod(e.target.value)}>
            <option value="area">Ponderação areal</option><option value="centroid">Centroide</option></select></label>}
        </div>
      </div>}
      {hasMap && <div className={page==='overview'?'atlas atlas-home':'atlas'}>
        <div>
          <MapView layers={mapLayers} metric={metric} selected={territory} onSelect={setTerritory}
            onPoint={page==='lab'&&simulation?(candidate)=>{setPoint(candidate);scenario.reset()}:undefined}/>
          <div className="map-caption"><span>{meta.territory} · EPSG:4326</span><span>Cartografia temática · {simulation?'fixture Move':'IBGE / Geodata BR'}</span></div>
          {territoryData.isPending && <p role="status" className="muted">Carregando limites territoriais…</p>}
        </div>
        {page==='overview' && <aside className="ranking"><span className="eyebrow dark">COMPARAÇÃO TERRITORIAL</span>
          <h3>{metricLabel}</h3><p>{selected ? `${selected.name} · ${fmt(selected[metric] as number,1)} ${unit}` :
            'Selecione um território na lista ou no mapa.'}</p>
          <Bars rows={ranking.slice(0,6)} value={metric} label="name" unit={unit} onSelect={setTerritory} selected={territory}/>
          <a href="#territorial" className="text-link">Explorar territórios <span>↗</span></a></aside>}
      </div>}
      {page==='overview' && <div className="note"><strong>{simulation?'Sobre a demonstração':'Cobertura da execução'}</strong>
        <p>{simulation?'Modelos e dados artificiais permitem reproduzir as análises sem consultar fontes externas.':
          'Os polígonos cobrem 39 municípios. População e estações permanecem sem indicador enquanto as respectivas fontes estiverem indisponíveis.'}</p></div>}
      {page==='territorial' && <><h3>Indicadores territoriais</h3>
        <Table rows={selected && scale==='territories'?[selected]:scale==='hex'?hex.data?.rows??[]:scale==='tracts'?
          tracts.data?.features.map(item=>item.properties as Row)??[]:ranking}
          columns={scale==='territories'?[['name','Território'],['area_km2','Área (km²)'],['population','População'],['density','Densidade']]:
          [['id','Código'],['area_km2','Área (km²)'],['population','População']]}/>
        {maup.data && <><h3>Sensibilidade à escala</h3><Table rows={maup.data.rows??[]} columns={[
          ['scale','Escala'],['units','Unidades'],['population','População conservada'],['gini','Gini da densidade'],['median','Densidade mediana']]}/></>}</>}
      {page==='mobility' && simulation && <><h3>Estações no recorte artificial</h3><Table rows={stations.data?.features.map(item=>item.properties as Row)??[]}
        columns={[['name','Estação'],['line','Linha'],['status','Operação']]}/></>}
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
          <Table rows={history.data.series} columns={[['year','Ano'],['territories','Territórios'],['population','População'],['growth_pct','Variação (%)'],['annual_pct','Taxa anual (%)']]}/>
        </> : <Empty>Contagens censitárias ainda não validadas neste perfil.</Empty>}</>}
      {page==='inequality' && simulation && <>
        <div className="stats-wrap inner"><Stat label="Gini da cobertura" value={fmt(inequality.data?.gini as number,3)}/>
          <Stat label="I de Moran · densidade" value={fmt(spatial.data?.moran_i as number,3)}/>
          <Stat label="Pseudo p-valor" value={fmt(spatial.data?.pseudo_p as number,4)}/>
          <Stat label="Correlação de Spearman" value={fmt(associations.data?.spearman as number,3)}/></div>
        <p className="muted">Os resultados exploram dependência espacial e associação entre variáveis agregadas.</p>
        <div className="controls inline-controls"><label>Vizinhança<select value={weights} onChange={e=>setWeights(e.target.value)}>
          <option value="queen">Queen</option><option value="knn">4 vizinhos mais próximos</option></select></label>
          <label>Agrupamento<select value={algorithm} onChange={e=>setAlgorithm(e.target.value)}>
            <option value="kmeans">K-means</option><option value="hierarchical">Hierárquico</option></select></label>
          <label>Grupos<select value={k} onChange={e=>setK(+e.target.value)}>{[2,3,4,5,6].map(v=><option key={v}>{v}</option>)}</select></label></div>
        <h3>Indicadores locais</h3><Table rows={spatial.data?.rows??[]} columns={[['id','Setor'],['local_i','Moran local'],['q','q ajustado'],['cluster','Quadrante significativo'],['gi_z','Gi* z'],['gi_q','Gi* q']]}/>
        <h3>Perfis territoriais · Silhouette {fmt(cluster.data?.silhouette as number,3)}</h3>
        <Table rows={cluster.data?.rows??[]} columns={[['id','Setor'],['cluster','Grupo exploratório']]}/></>}
      {page==='networks' && simulation && <><div className="stats-wrap inner"><Stat label="Nós" value={fmt(network.data?.nodes as number)}/>
        <Stat label="Arestas" value={fmt(network.data?.edges as number)}/><Stat label="Maior componente" value={fmt(network.data?.baseline_largest_component as number)}/>
        <Stat label="Componente após experimento" value={fmt(network.data?.experimental_largest_component as number)}/></div>
        <h3>Centralidade no grafo sintético</h3><Table rows={network.data?.rows??[]} columns={[
          ['id','Estação'],['degree','Grau'],['betweenness','Intermediação'],['closeness','Proximidade']]}/></>}
      {page==='lab' && simulation && <div className="note"><h3>Candidato hipotético</h3><p>Selecione um ponto dentro da malha artificial. A comparação usa ponderação por área.</p>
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
        {scenario.data && <div className="stats-wrap inner" role="status"><Stat label="Linha de base" value={fmt(scenario.data.baseline)}/>
          <Stat label="Cenário hipotético" value={fmt(scenario.data.expanded)}/><Stat label="Ganho estimado" value={fmt(scenario.data.gain)}/></div>}
        {!!scenario.data?.chosen.length && <Table rows={scenario.data.chosen} columns={[
          ['candidate','Candidato selecionado'],['marginal_gain','Ganho marginal estimado']]}/>}</div>}
      {page==='catalog' && <div className="catalog">{sources.data?.map(row=><article key={String(row.id)} className="source">
        <div className="source-top"><span className="eyebrow dark">{row.id}</span><span className="state">{row.state}</span></div>
        <h3>{row.name}</h3><p>{row.institution}</p>
        <dl>{([['reference','Referência'],['license','Licença'],['version','Versão'],['format','Formato'],['bytes','Tamanho em bytes'],
          ['records','Registros brutos'],['scope','Cobertura'],['acquired_at','Aquisição'],['sha256','SHA-256'],['detail','Observação']] as const)
          .filter(([key])=>row[key]).map(([key,label])=><div key={key}><dt>{label}</dt><dd>{row[key]}</dd></div>)}</dl>
        {row.url && <a className="text-link" href={String(row.url)} target="_blank" rel="noreferrer">Abrir fonte ↗</a>}</article>)}</div>}
      {page==='reports' && <div className="report"><h2>Exportações da execução</h2><p>{meta.territory} · {meta.reference} · {meta.mode}</p>
        <div className="exports">{(['html','csv','geojson','geoparquet'] as const).map(format=><a className="action"
          href={`${base}exports/${format}`} key={format} download>{format==='html'?'Relatório HTML':format.toUpperCase()} ↓</a>)}</div>
        <h3>Qualidade geométrica</h3><Table rows={[meta.quality]} columns={[['records','Geometrias'],['repaired','Reparadas'],['overlap_area_km2','Sobreposição (km²)'],['crs','CRS métrico']]}/>
        <p className="muted">ID da execução {meta.run_id}</p></div>}
    </section>
  </>
}

createRoot(document.getElementById('root')!).render(<QueryClientProvider client={query}><App/></QueryClientProvider>)
