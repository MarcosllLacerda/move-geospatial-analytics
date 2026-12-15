import { useEffect, useRef, useState } from 'react'
import * as maplibregl from 'maplibre-gl'
import type { GeoJSONSource, Map as MapLibre, StyleSpecification } from 'maplibre-gl'
import type { FeatureCollection, Position } from 'geojson'
import 'maplibre-gl/dist/maplibre-gl.css'
import workerUrl from 'maplibre-gl/dist/maplibre-gl-worker.mjs?worker&url'

maplibregl.setWorkerUrl(workerUrl)

export type Layer = { id: string; name: string; data: FeatureCollection; enabled?: boolean }
const empty: FeatureCollection = { type: 'FeatureCollection', features: [] }
const localStyle: StyleSpecification = {version:8, sources:{}, layers:[
  {id:'background', type:'background', paint:{'background-color':'#19231e'}},
]}
const colors = ['#39564a', '#588178', '#87ad88', '#c4dd91', '#d7ecac']
const overlays = ['#cbf360', '#68aeb9', '#f5d2a4', '#e59278', '#cae095', '#bcb2f0', '#ddebc1', '#e3e0d6']

function coordinates(value: unknown, bounds: maplibregl.LngLatBounds) {
  if (!Array.isArray(value)) return
  if (typeof value[0] === 'number' && typeof value[1] === 'number') {
    const point = value as Position
    bounds.extend([point[0], point[1]])
  } else for (const item of value) coordinates(item, bounds)
}

export function MapView({layers, metric, unit, real, selected, onSelect, onPoint, frame = 'territories'}: {
  layers: Layer[]; metric: string; unit:string; real:boolean; selected?: string; onSelect?: (code: string) => void
  onPoint?: (point: {lon: number; lat: number}) => void; frame?: string
}) {
  const target = useRef<HTMLDivElement>(null)
  const mapRef = useRef<MapLibre | null>(null)
  const callbacks = useRef({onSelect, onPoint, metric, unit})
  callbacks.current = {onSelect, onPoint, metric, unit}
  const [ready, setReady] = useState(false)
  const [unavailable, setUnavailable] = useState(false)
  const [hidden, setHidden] = useState<string[]>([])
  const [opacity, setOpacity] = useState(80)
  const extent = useRef('')
  const scales: Record<string,number[]> = {
    population: real ? [0,50_000,150_000,500_000,1_000_000] : [0,2500,5000,10000,20000],
    density: [0,500,1000,2500,5000],
    stations: [0,1,2,5,10],
    stations_per_100k: [0,1,3,6,12],
    population_share_pct: [0,1,3,10,30],
    growth_pct_2010_2022: [-15,0,10,20,40],
    covered_area_pct: [0,2,5,15,35],
  }
  const stops = scales[metric] ?? [0,15,50,150,500]


  useEffect(() => {
    if (!target.current) return
    let map: MapLibre
    try {
      map = new maplibregl.Map({container: target.current, style: localStyle,
        center: [-46.45, -23.55], zoom: 8, attributionControl: false, maxZoom: 17, cooperativeGestures: true})
    } catch {
      setUnavailable(true)
      return
    }
    mapRef.current = map
    map.on('idle', () => {
      if (target.current && map.getLayer('fill-0')) {
        const features = map.queryRenderedFeatures({layers:['fill-0']}).length
        target.current.dataset.renderedFeatures = String(features)
      }
    })
    map.addControl(new maplibregl.NavigationControl({showCompass: false}), 'top-right')
    map.addControl(new maplibregl.ScaleControl({unit: 'metric'}), 'bottom-left')
    map.getCanvas().setAttribute('aria-label', 'Mapa interativo. Use os controles para mover e ampliar.')
    map.on('load', () => {
      for (let i=0; i<8; i++) {
        const id = `source-${i}`
        map.addSource(id, {type:'geojson', data:empty})
        map.addLayer({id:`fill-${i}`, type:'fill', source:id, filter:['==',['geometry-type'],'Polygon'],
          paint:{'fill-color': i ? ['coalesce',['get','color'],overlays[i]] : overlays[i], 'fill-opacity':i ? 0.24 : 0.8}})
        map.addLayer({id:`line-${i}`, type:'line', source:id,
          filter:['in',['geometry-type'],['literal',['Polygon','LineString']]],
          paint:{'line-color':i ? overlays[i] : '#9ab29d', 'line-opacity':0.85,'line-width': i ? 2 : 0.8}})
        map.addLayer({id:`point-${i}`, type:'circle', source:id, filter:['==',['geometry-type'],'Point'],
          paint:{'circle-radius': 5, 'circle-color':['case',['==',['get','eligible'],false],'#c66b4e',overlays[i]],'circle-stroke-color':'#111412','circle-stroke-width':2}})
      }
      map.addLayer({id:'selection',type:'line',source:'source-0',
        filter:['==',['get','id'],''],paint:{'line-width':2.7,'line-color':'#ddfa9c'}})
      setReady(true)
    })
    let popup: maplibregl.Popup | undefined
    map.on('mousemove', event => {
      if (!map.getLayer('fill-0')) return
      const item = map.queryRenderedFeatures(event.point).find(candidate => candidate.properties?.name)
      map.getCanvas().style.cursor = item ? 'pointer' : ''
      popup?.remove()
      if (item?.properties.name) {
        const text = document.createElement('span')
        const value = item.properties[callbacks.current.metric]
        const detail = item.properties.status ?? (typeof value==='number'
          ? `${new Intl.NumberFormat('pt-BR',{maximumFractionDigits:2}).format(value)} ${callbacks.current.unit}` : '')
        text.textContent = detail ? `${item.properties.name} · ${detail}` : item.properties.name
        popup = new maplibregl.Popup({closeButton:false, closeOnClick:false, className:'map-tip'})
          .setLngLat(event.lngLat).setDOMContent(text).addTo(map)
      }
    })
    map.on('click', event => {
      if (callbacks.current.onPoint) {
        callbacks.current.onPoint({lon:event.lngLat.lng,lat:event.lngLat.lat})
        return
      }
      if (!map.getLayer('fill-0')) return
      const item = map.queryRenderedFeatures(event.point, {layers:['fill-0']})[0]
      if (item?.properties.id) callbacks.current.onSelect?.(String(item.properties.id))
    })
    return () => { popup?.remove(); map.remove(); mapRef.current = null; extent.current = '' }
  }, [])
  useEffect(() => {
    const map = mapRef.current
    if (!map || !ready) return
    for (let i=0;i<8;i++) {
      const layer = layers[i]
      const source = map.getSource<GeoJSONSource>(`source-${i}`)
      if (!source) continue
      source.setData(layer && !hidden.includes(layer.id) ? layer.data : empty)
    }
    map.setPaintProperty('fill-0','fill-opacity', opacity/100)
    if (layers[0]?.id === 'territories' || layers[0]?.id === 'tracts' || layers[0]?.id === 'hex' || layers[0]?.id === 'station-hex') {
      map.setPaintProperty('fill-0','fill-color',
        ['case',['==',['get',metric],null],'#46504b',
          ['interpolate',['linear'],['to-number',['get',metric]],
            stops[0],colors[0],stops[1],colors[1],stops[2],colors[2],stops[3],colors[3],stops[4],colors[4]]])
    }
    map.setFilter('selection',['==',['get','id'], selected ?? ''])
    const frameLayer = layers.find(layer => layer.id === frame) ?? layers[0]
    if (frameLayer && frameLayer.data.features.length && extent.current !== frameLayer.id) {
      const bounds = new maplibregl.LngLatBounds()
      for (const {geometry} of frameLayer.data.features) if (geometry && 'coordinates' in geometry) coordinates(geometry.coordinates,bounds)
      if (!bounds.isEmpty()) map.fitBounds(bounds,{padding:42,duration:0,maxZoom:14})
      extent.current = frameLayer.id
    }
  }, [layers, metric, selected, ready, hidden, opacity, frame, stops.join(',')])
  return <div className="map-frame">
    <div ref={target} className="map-canvas" aria-label="Cartografia de análise"/>
    {unavailable && <p className="map-empty">Cartografia indisponível neste navegador. Use a tabela de territórios.</p>}
    <div className="map-legend">
      {layers.map((layer,index) => <label key={layer.id}>
        <input type="checkbox" checked={!hidden.includes(layer.id)} onChange={() =>
          setHidden(current => current.includes(layer.id) ? current.filter(id => id!==layer.id) : [...current,layer.id])}/>
        <span className="legend-dot" style={{background:overlays[index]}}/>{layer.name}
      </label>)}
      {layers.length>0 && <div className="value-scale" aria-label={`Escala de valores em ${unit}`}>
        <div className="value-key">{colors.map((color,index)=><span key={color}>
          <i style={{background:color}}/>{new Intl.NumberFormat('pt-BR',{notation:'compact'}).format(stops[index])}
          {index===colors.length-1?'+':''}</span>)}</div>
        <span>{unit} · cinza: sem dados</span>
      </div>}
      <label className="map-opacity">Opacidade <input aria-label="Opacidade do mapa" type="range" min="20" max="100" value={opacity}
        onChange={event => setOpacity(+event.target.value)}/></label>
    </div>
  </div>
}
