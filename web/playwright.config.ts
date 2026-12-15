import { defineConfig } from '@playwright/test'

const executablePath = process.env.MOVE_CHROMIUM
const baseURL = process.env.PLAYWRIGHT_BASE_URL ?? 'http://127.0.0.1:8765'
export default defineConfig({
  testDir: './tests',
  timeout: 40_000,
  workers: 1,
  use: {baseURL, viewport:{width:1440,height:1000},
    launchOptions:{executablePath,args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']}},
})
