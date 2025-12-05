import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import vueDevTools from 'vite-plugin-vue-devtools'

// https://vite.dev/config/
export default defineConfig({
  plugins: [
    vue(),
    vueDevTools(),
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    },
  },
  server: {
    proxy: {
      // 將前端 /api 路徑的請求轉發到 Flask 後端
      '/api': {
        target: 'http://127.0.0.1:5000', // 你的 Flask 後端地址
        changeOrigin: true,
        rewrite: path => path.replace(/^\/api/, '') // 去掉 /api 前綴
      }
    }
  }
})
