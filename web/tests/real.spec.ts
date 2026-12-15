import { mkdir } from 'node:fs/promises'
import { resolve } from 'node:path'
import { expect, test } from '@playwright/test'

const realUrl = process.env.MOVE_REAL_URL
const captures = process.env.MOVE_CAPTURES === '1'
const directory = resolve('../docs/screenshots')
const screens = [
  ['overview', 'overview'],
  ['territorial', 'territorial'],
  ['mobility', 'mobility'],
  ['accessibility', 'accessibility'],
  ['demography', 'demography'],
  ['inequality', 'spatial-statistics'],
  ['networks', 'networks'],
  ['lab', 'lab'],
  ['catalog', 'catalog'],
  ['reports', 'reports'],
]

test.skip(!realUrl, 'Perfil REAL PARTIAL adquirido localmente e MOVE_REAL_URL são opcionais.')

test('perfil real: censo, estações, amostra e modos de análise', async ({page}) => {
  test.setTimeout(90_000)
  const errors: string[] = []
  page.on('pageerror', error=>errors.push(error.message))
  page.on('console', message=>{ if (message.type()==='error') errors.push(message.text()) })
  await page.goto(realUrl!)
  if (captures) await mkdir(directory,{recursive:true})
  for (const [module,filename] of screens) {
    await page.locator(`nav a[href="#${module}"]`).click()
    await expect(page.locator('.mode')).toHaveText('REAL PARTIAL')
    if (!['catalog','reports'].includes(module)) {
      await expect(page.locator('.map-canvas')).toHaveAttribute('data-rendered-features', /^[1-9]\d*$/)
    }
    if (module==='overview') {
      await expect(page.getByRole('region',{name:'Indicadores principais'})).toContainText('20.731.920')
      await expect(page.getByRole('link',{name:'Explorar territórios'}).locator('svg')).toBeVisible()
      await page.getByLabel('Indicador',{exact:true}).selectOption('population')
      await page.getByLabel('Território',{exact:true}).selectOption('3550308')
      await expect(page.locator('.ranking')).toContainText('11.451.999')
    }
    if (module==='territorial') {
      await page.getByRole('combobox',{name:/^Escala/}).selectOption('station-hex')
      await expect(page.getByRole('columnheader',{name:'Célula H3'})).toBeVisible()
      await expect(page.locator('.table-scroll tbody tr').first()).toBeVisible()
      await page.getByRole('combobox',{name:/^Escala/}).selectOption('hex')
      await expect(page.getByText('Sensibilidade à escala')).toBeVisible()
    }
    if (module==='mobility') {
      await expect(page.getByRole('heading',{name:'Estações do recorte histórico'})).toBeVisible()
      await expect(page.getByRole('cell',{name:'Engenheiro Goulart',exact:true})).toBeVisible()
      await page.getByRole('combobox',{name:/Condição/}).selectOption('all')
      await expect(page.getByRole('table').first().locator('tbody tr')).toHaveCount(201)
    }
    if (module==='accessibility') {
      await expect(page.getByRole('heading',{name:'Cobertura populacional · amostra censitária'})).toBeVisible()
      await expect(page.getByText('95.326',{exact:true})).toBeVisible()
      await expect(page.getByText('17,6 %',{exact:true})).toBeVisible()
      await page.getByLabel('Raio',{exact:true}).selectOption('2000')
      await expect(page.locator('.map-legend').getByText('Buffer de 2000 m')).toBeVisible()
      await expect(page.getByText('71,43 %',{exact:true})).toBeVisible()
      await page.getByRole('combobox',{name:/Método/}).selectOption('centroid')
      await expect(page.getByText('70,67 %',{exact:true})).toBeVisible()
      await expect(page.getByText('Cobertura pelo outro método',{exact:true})).toBeVisible()
    }
    if (module==='demography') {
      await expect(page.getByRole('cell',{name:'2022',exact:true})).toBeVisible()
      await page.getByLabel('Território',{exact:true}).selectOption('3550308')
      await expect(page.getByRole('cell',{name:'11.451.999',exact:true})).toBeVisible()
    }
    if (module==='inequality') {
      await expect(page.getByText('39 unidades',{exact:false})).toBeVisible()
      await page.getByRole('combobox',{name:/Variável espacial/}).selectOption('covered_area_pct')
      await page.getByRole('combobox',{name:/Vizinhança/}).selectOption('knn')
      await expect(page.getByText('I de Moran · Cobertura territorial',{exact:true})).toBeVisible()
    }
    if (module==='networks') await expect(page.getByText('Análise indisponível neste perfil',{exact:true})).toBeVisible()
    if (module==='lab') {
      await page.getByLabel('Longitude').fill('-46.65798')
      await page.getByLabel('Latitude').fill('-23.5856')
      await page.getByRole('button',{name:'Simular cobertura'}).click()
      const result = page.getByRole('status').filter({hasText:'Ganho estimado'})
      await expect(result).toContainText('km²')
      await page.getByLabel('Raio',{exact:true}).selectOption('500')
      await expect(result).toHaveCount(0)
      await page.getByRole('button',{name:'Simular cobertura'}).click()
      await expect(result).toContainText('127,79')
    }
    if (module==='catalog') await expect(page.getByText('MOVE-02-SAMPLE',{exact:true})).toBeVisible()
    if (module==='reports') {
      const waiting = page.waitForEvent('download')
      await page.getByRole('link',{name:'GEOJSON ↓'}).click()
      expect((await waiting).suggestedFilename()).toBe('move-territorios.geojson')
    }
    if (captures && module!=='networks') {
      await page.evaluate(() => document.fonts.ready.then(() => true))
      await page.screenshot({path:resolve(directory,`real-partial-${filename}.png`),fullPage:true,animations:'disabled'})
    }
  }
  expect(errors).toEqual([])
})

test('perfil real a 390 px', async ({page}) => {
  await page.setViewportSize({width:390,height:900})
  await page.goto(realUrl!)
  await expect(page.locator('.mode')).toHaveText('REAL PARTIAL')
  for (const [module,filename] of screens) {
    await page.locator(`nav a[href="#${module}"]`).click()
    await expect(page.locator(`nav a[href="#${module}"]`)).toHaveAttribute('aria-current','page')
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(390)
    if (captures) {
      if (module==='catalog') {
        await expect(page.getByText('MOVE-02-SAMPLE',{exact:true})).toBeVisible()
      } else if (module!=='reports') {
        await expect(page.locator('.map-canvas')).toHaveAttribute('data-rendered-features', /^[1-9]\d*$/)
      }
      await page.screenshot({path:resolve(directory,`mobile-${filename}.png`),fullPage:true,animations:'disabled'})
    }
  }
  await page.locator('nav a[href="#overview"]').click()
  await expect(page.locator('.map-canvas')).toHaveAttribute('data-rendered-features', /^[1-9]\d*$/)
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(390)
  if (captures) await page.screenshot({path:resolve(directory,'real-partial-mobile.png'),fullPage:true})
})
