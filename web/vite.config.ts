import { defineConfig } from 'vite'

export default defineConfig({
  worker: {format:'es'},
  server: { host: '127.0.0.1', port: 5173, strictPort: true,
    proxy: { '/api': process.env.MOVE_API_TARGET ?? 'http://127.0.0.1:8765' } },
})
