import { useQuery } from '@tanstack/react-query'

export const base = '/api/v1/'
export type Row = Record<string, string | number | boolean | null>
export type Metadata = {
  mode: 'DEMO' | 'REAL PARTIAL' | 'REAL'
  territory: string
  reference: string
  run_id: string
  layers: string[]
  boundary_attribution?:string
  capabilities?: {municipal_demography:boolean;municipal_density:boolean;stations:boolean;
    territorial_coverage:boolean;population_coverage:boolean;census_sample?:boolean;network_accessibility:boolean}
  summary: { territories: number; area_km2: number; population: number | null;
    populated_territories: number; stations: number | null; lines: number | null
    population_year?:number; eligible_stations?:number | null; sample_tracts?:number | null }
  quality: {records: number; repaired: number; overlap_area_km2: number; crs: string;
    rail?: {reference_year:number;rail_features?:number;complex_duplicates?:number;matched?:number;unmatched?:number}}
}
export async function api<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(base + path, init)
  if (!response.ok) {
    const data: { detail?: unknown } = await response.json().catch(() => ({}))
    throw Error(typeof data.detail === 'string' ? data.detail : `Resposta HTTP ${response.status}`)
  }
  return response.json() as Promise<T>
}
export function useData<T>(path: string, enabled = true) {
  return useQuery({queryKey: [path], queryFn: () => api<T>(path), enabled})
}
export function fmt(value: string | number | null | undefined, digits = 0): string {
  if (value === null || value === undefined) return '—'
  if (typeof value === 'number') return new Intl.NumberFormat('pt-BR', {maximumFractionDigits: digits}).format(value)
  return value
}
