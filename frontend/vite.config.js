import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

const backend = process.env.WEBLOG_BACKEND || 'http://127.0.0.1:8017'

export default defineConfig(({ command, mode }) => ({
  base: mode === 'pages' ? './' : command === 'build' ? '/static/site/' : '/',
  build: { outDir: mode === 'pages' ? 'dist-pages' : 'dist' },
  plugins: [react()],
  server: {
    proxy: Object.fromEntries(
      ['/api/', '/admin/', '/static/admin/', '/static/newsroom/'].map(path => [
        path,
        { target: backend, changeOrigin: false },
      ]),
    ),
  },
}))
