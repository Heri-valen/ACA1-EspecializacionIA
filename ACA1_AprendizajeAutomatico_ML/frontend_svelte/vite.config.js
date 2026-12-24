import { defineConfig } from 'vite'
import { svelte } from '@sveltejs/vite-plugin-svelte'
import tailwindcss from '@tailwindcss/vite'

// La interfaz se comunica con la API de inferencia (backend_api/app_api.py).
// En desarrollo se usa el proxy de Vite; en producción la API sirve dist/.
const API = 'http://127.0.0.1:8000'

export default defineConfig({
  plugins: [tailwindcss(), svelte()],
  base: './',
  build: {
    outDir: 'dist',
    emptyOutDir: true,
    assetsDir: 'assets'
  },
  server: {
    port: 5173,
    proxy: {
      '/api': API,
      '/figuras': API,
      '/capturas': API
    }
  }
})
