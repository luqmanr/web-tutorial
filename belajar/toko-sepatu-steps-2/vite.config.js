import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      // '@' = folder src → import ProductCard from '@/components/ProductCard.vue'
      '@': fileURLToPath(new URL('./src', import.meta.url)),
    },
  },
})
