import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import ui from '@nuxt/ui/vite'

export default defineConfig({
  plugins: [vue(), ui({ dts: true, autoImport: { dts: 'src/auto-imports.d.ts' }, components: { dts: 'src/components.d.ts' } })],
  server: { proxy: { '/api': { target: process.env.VITE_BACKEND_PROXY || 'http://backend:8000', changeOrigin: true } } }
})
