// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  devtools: { enabled: true },
  
  // Development server configuration
  devServer: {
    port: parseInt(process.env.PORT || '3000'),
    host: '0.0.0.0'
  },
  
  modules: [
    '@nuxt/ui',
    '@pinia/nuxt',
    '@nuxtjs/tailwindcss'
  ],

  css: [
    '~/assets/css/main.css'
  ],

  ui: {
    global: true,
    icons: ['heroicons', 'simple-icons']
  },

  colorMode: {
    preference: 'dark'
  },

  ssr: false, // For better client-side WebSocket handling

  // Runtime configuration for environment variables
  runtimeConfig: {
    public: {
      apiBaseUrl: process.env.NUXT_PUBLIC_API_BASE_URL || 'http://localhost:8000',
      websocketUrl: process.env.NUXT_PUBLIC_WEBSOCKET_URL || 'ws://localhost:8000/ws',
      showModelEndpoints: process.env.NUXT_PUBLIC_SHOW_MODEL_ENDPOINTS === 'true' || false,
      debugMode: process.env.NUXT_PUBLIC_DEBUG_MODE === 'true' || false
    }
  },

  app: {
    head: {
      title: 'Gemini Live Chat',
      meta: [
        { charset: 'utf-8' },
        { name: 'viewport', content: 'width=device-width, initial-scale=1' },
        { name: 'description', content: 'Real-time AI conversation with Gemini Live API' }
      ]
    }
  }
})
