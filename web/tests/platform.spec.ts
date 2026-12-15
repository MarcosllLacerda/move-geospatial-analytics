import { expect, test } from '@playwright/test'
import { mkdir } from 'node:fs/promises'
import { resolve } from 'node:path'

const pages = [
  ['overview','O território em perspectiva.','01-overview'],
  ['territorial','Inteligência territorial','02-territorial-intelligence'],
  ['mobility','Mobilidade urbana','03-urban-mobility'],
  ['accessibility','Acessibilidade','04-accessibility'],
  ['demography','Inteligência demográfica','05-demographic-intelligence'],
  ['inequality','Desigualdade espacial','06-spatial-inequality'],
  ['networks','Análise de redes','07-network-analysis'],
  ['lab','Laboratório geoespacial','08-geospatial-laboratory'],
  ['catalog','Catálogo de dados','09-data-catalog'],
  ['reports','Relatórios analíticos','10-reports'],
]
const captures = process.env.MOVE_CAPTURES === '1'
const shotDir = resolve('../docs/screenshots')
test('desktop • todos os módulos e interações', async ({page}) => {
  const runtimeErrors: string[] = []
  page.on('pageerror', error => runtimeErrors.push(error.message))
  page.on('console', message => {
    if (message.type()==='error') runtimeErrors.push(message.text())
  })
  await page.goto('/')
  if (captures) await mkdir(shotDir,{recursive:true})
  for (const [route,title,filename] of pages) {
    await page.locator(`nav a[href="#${route}"]`).click()
    await expect(page.getByRole('heading',{name:title,exact:true})).toBeVisible()
    await expect(page.getByText('DEMO',{exact:true}).first()).toBeVisible()
    if (!['catalog','reports'].includes(route)) {
      await expect(page.locator('.map-canvas')).toHaveAttribute('data-rendered-features', /^[1-9]\d*$/)
      await expect(page.locator('.map-legend input[type=checkbox]').first()).toBeVisible()
    }
    if (route==='overview') {
      await page.getByLabel('Indicador',{exact:true}).selectOption('area_km2')
      await page.getByRole('button',{name:/Setor editorial Alameda/}).click()
      await expect(page.getByLabel('Território')).toHaveValue('D01')
      await page.getByLabel('Opacidade do mapa').fill('54')
    }
    if (route==='territorial') {
      await page.getByRole('combobox',{name:/^Escala/}).selectOption('hex')
      await expect(page.getByText('Sensibilidade à escala')).toBeVisible()
      await page.getByLabel('Resolução H3').selectOption('9')
      await expect(page.getByText('Sensibilidade à escala')).toBeVisible()
    }
    if (route==='mobility') {
      await expect(page.getByText('Estação experimental 1',{exact:true})).toBeVisible()
      await page.getByLabel('Mostrar cobertura').uncheck()
      await expect(page.locator('.map-legend').getByText(/Buffer/)).toHaveCount(0)
    }
    if (route==='accessibility') {
      await page.getByLabel('Raio',{exact:true}).selectOption('2000')
      await expect(page.locator('.map-legend').getByText('Buffer de 2000 m')).toBeVisible()
      await page.getByLabel('Método').selectOption('centroid')
      await page.getByLabel('Destino').selectOption('E4')
      await expect(page.getByText('Sem caminho na rede',{exact:false})).toBeVisible()
    }
    if (route==='demography') {
      await expect(page.getByRole('table').getByText('2022',{exact:true})).toBeVisible()
      await page.getByLabel('Território').selectOption('D02')
      await expect(page.getByRole('table').getByText('2022',{exact:true})).toBeVisible()
    }
    if (route==='inequality') {
      await page.getByLabel('Vizinhança').selectOption('knn')
      await page.getByLabel('Agrupamento').selectOption('hierarchical')
      await expect(page.getByRole('heading',{name:/Perfis territoriais/})).toBeVisible()
    }
    if (route==='networks') await expect(page.getByRole('table').getByText('E1',{exact:true})).toBeVisible()
    if (route==='lab') {
      await page.getByLabel('Longitude').fill('-44.99515180711203')
      await page.getByLabel('Latitude').fill('-22.12352902632042')
      await page.getByRole('button',{name:'Simular cobertura'}).click()
      await expect(page.getByText('Ganho estimado',{exact:true})).toBeVisible()
    }
    if (route==='catalog') await expect(page.getByText('DEMO-01',{exact:true})).toBeVisible()
    if (route==='reports') {
      const downloadEvent=page.waitForEvent('download')
      await page.getByRole('link',{name:'CSV ↓',exact:true}).click()
      expect((await downloadEvent).suggestedFilename()).toBe('move-indicadores.csv')
    }
    if (captures) {
      await page.evaluate(() => document.fonts.ready.then(() => true))
      await page.waitForTimeout(550)
      await page.screenshot({path:resolve(shotDir,`${filename}.png`),fullPage:true,animations:'disabled'})
    }
  }
  expect(runtimeErrors).toEqual([])
})

for (const width of [390,768,1920]) {
  test(`layout de ${width} px`, async ({page}) => {
    await page.setViewportSize({width,height:900})
    await page.goto('/')
    await expect(page.getByRole('heading',{name:'O território em perspectiva.'})).toBeVisible()
    await expect(page.locator('.map-canvas')).toHaveAttribute('data-rendered-features', /^[1-9]\d*$/)
    const documentWidth = await page.evaluate(() => document.documentElement.scrollWidth)
    expect(documentWidth).toBeLessThanOrEqual(width)
    if (captures && width===390) {
      await page.waitForTimeout(600)
      await page.screenshot({path:resolve(shotDir,'01-overview-mobile.png'),fullPage:true})
    }
  })
}

test('falha e tentativa de carregar novamente', async ({page}) => {
  await page.route('**/api/v1/metadata', route=>route.fulfill({status:503,json:{detail:'Perfil temporariamente indisponível.'}}))
  await page.goto('/')
  await expect(page.getByRole('alert')).toContainText('Perfil temporariamente indisponível.')
  await page.unroute('**/api/v1/metadata')
  await page.getByRole('button',{name:'Tentar novamente'}).click()
  await expect(page.getByRole('heading',{name:'O território em perspectiva.'})).toBeVisible()
})
