<template>
  <div class="min-h-screen bg-gradient-to-br" :class="colors.background">
    <!-- Global Navigation Header - Always Visible -->
    <header class="relative z-50 backdrop-blur-sm border-b p-4" :class="[colors.surface, colors.border]">
      <div class="flex justify-between items-center max-w-7xl mx-auto">
        <div class="flex items-center space-x-3">
          <div class="w-10 h-10 rounded-xl bg-gradient-to-br flex items-center justify-center flex-shrink-0" :class="colors.primary">
            <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
            </svg>
          </div>
          <div>
            <h1 class="text-xl font-bold" :class="colors.headerText">
              Gemini Live {{ currentView === 'scanner' ? 'Scanner' : 'Chat' }}
            </h1>
            <p class="text-sm" :class="colors.textSecondary">
              {{ currentView === 'scanner' ? 'Product detection with offers' : 'Real-time AI conversation' }}
            </p>
          </div>
        </div>
        
        <div class="flex items-center space-x-4">
          <!-- View Toggle Tabs - Always Visible -->
          <div class="flex backdrop-blur-sm rounded-lg p-1 border" :class="[colors.surface, colors.border]">
            <button
              @click="switchToChat"
              class="flex items-center space-x-2 px-4 py-2 text-sm rounded-md font-medium transition-all"
              :class="[
                currentView === 'chat' 
                  ? 'bg-blue-600 text-white shadow-sm' 
                  : colors.text + ' hover:bg-opacity-10 hover:bg-blue-500'
              ]"
            >
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
              </svg>
              <span>Chat</span>
            </button>
            
            <button
              @click="switchToScanner"
              class="flex items-center space-x-2 px-4 py-2 text-sm rounded-md font-medium transition-all"
              :class="[
                currentView === 'scanner' 
                  ? 'bg-orange-500 text-white shadow-sm' 
                  : colors.text + ' hover:bg-opacity-10 hover:bg-orange-500'
              ]"
            >
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 3v2m6-2v2M9 19v2m6-2v2M5 9H3m2 6H3m18-6h-2m2 6h-2M7 19h10a2 2 0 002-2V7a2 2 0 00-2-2H7a2 2 0 00-2 2v10a2 2 0 002 2zM9 9h6v6H9V9z" />
              </svg>
              <span>Scanner</span>
            </button>
          </div>
          
          <!-- Theme Selector -->
          <div class="relative">
            <div class="relative">
              <button 
                @click="showThemes = !showThemes"
                class="flex items-center space-x-2 px-3 py-2 text-sm rounded-lg border focus:border-purple-500 focus:outline-none transition-colors backdrop-blur-sm"
                :class="[colors.surface, colors.border, 'hover:' + colors.border.replace('border-', 'border-')]"
              >
                <div 
                  class="w-3 h-3 rounded-full bg-gradient-to-r flex-shrink-0"
                  :class="themes[currentTheme]?.colors.primary"
                ></div>
                <span :class="colors.textSecondary">{{ themes[currentTheme]?.name || 'Theme' }}</span>
                <svg 
                  class="w-4 h-4 transition-transform duration-200" 
                  :class="[colors.textMuted, { 'rotate-180': showThemes }]"
                  fill="none" stroke="currentColor" viewBox="0 0 24 24"
                >
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
                </svg>
              </button>
              
              <!-- Dropdown -->
              <div 
                v-show="showThemes"
                class="absolute right-0 mt-2 w-48 rounded-lg border backdrop-blur-sm shadow-xl z-50 max-h-60 overflow-y-auto"
                :class="[colors.surface, colors.border]"
              >
                <div class="p-2">
                  <button
                    v-for="theme in availableThemes"
                    :key="theme.key"
                    @click="selectTheme(theme.key)"
                    class="w-full flex items-center space-x-3 px-3 py-2 rounded-lg text-left transition-colors"
                    :class="[
                      currentTheme === theme.key ? 'bg-purple-600/20' : '',
                      'hover:' + colors.surfaceHover.replace('bg-', 'bg-')
                    ]"
                  >
                    <div 
                      class="w-4 h-4 rounded-full bg-gradient-to-r flex-shrink-0"
                      :class="theme.preview"
                    ></div>
                    <span class="text-sm" :class="colors.text">{{ theme.name }}</span>
                    <svg v-if="currentTheme === theme.key" class="w-4 h-4 text-purple-400 ml-auto" fill="currentColor" viewBox="0 0 20 20">
                      <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd" />
                    </svg>
                  </button>
                </div>
              </div>
            </div>
          </div>
          
          <ConnectionStatus :status="connectionStatus" :is-connected="isConnected" />
        </div>
      </div>
    </header>

    <!-- Scanner Mode - Full Screen Below Header -->
    <ProductScanner 
      v-if="currentView === 'scanner'"
      :is-connected="isConnected"
      :detected-products="detectedProducts"
      :actual-model="actualModel"
      :selected-model="selectedModel"
      :models="models"
      :detection-logs="detectionLogs"
      :is-waiting-for-response="isWaitingForResponse"
      @video-frame="sendVideoFrame"
      @connect-scanner="connectScanner"
      @disconnect-scanner="disconnect"
      @update:model="selectedModel = $event"
      @update:detection-interval="updateDetectionInterval"
      class="h-[calc(100vh-80px)]"
    />
    
    <!-- Chat Mode - Original Layout Below Header -->
    <div v-else class="h-[calc(100vh-80px)] relative">
      <!-- Background pattern -->
      <div class="absolute inset-0 opacity-20">
        <div class="absolute inset-0" style="background-image: url(&quot;data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%239C92AC' fill-opacity='0.05'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E&quot;)"></div>
      </div>
      
      <div class="relative z-10 max-w-7xl mx-auto p-4 sm:p-6 h-full">
        <!-- Chat Content -->
        <div class="relative">
        <!-- Model Switch Notification -->
        <div v-if="modelSwitchNotification" class="absolute top-0 left-1/2 transform -translate-x-1/2 z-30 mt-4">
          <div class="bg-blue-600 text-white px-6 py-3 rounded-lg shadow-lg border border-blue-500 max-w-md">
            <div class="flex items-center space-x-3">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <div>
                <div class="font-medium text-sm">Model Auto-Switched</div>
                <div class="text-xs opacity-90">{{ modelSwitchNotification.reason }}</div>
              </div>
              <button @click="modelSwitchNotification = null" class="text-white/70 hover:text-white">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
                </svg>
              </button>
            </div>
          </div>
        </div>

        <!-- Video Panel - Only show in chat mode -->
        <div v-if="features.enableVideo && isConnected && currentView === 'chat'" 
             class="absolute top-0 right-0 z-20 w-80 max-w-[90vw] m-2 sm:m-4">
          <VideoPanel 
            @video-frame="sendVideoFrame"
          />
        </div>
        
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-4 sm:gap-6">
          <!-- Left Panel - Controls -->
          <div class="lg:col-span-1 space-y-4 sm:space-y-6">
            <!-- Model Selection -->
            <ControlPanel 
              :models="models"
              :voices="voices"
              :selected-model="selectedModel"
              :actual-model="actualModel"
              :selected-voice="selectedVoice"
              :features="features"
              :show-audio-features="showAudioUI"
              @update:model="selectedModel = $event"
              @update:voice="selectedVoice = $event"
              @update:features="features = $event"
              @connect="connect"
              @disconnect="disconnect"
              :is-connected="isConnected"
              :is-connecting="isConnecting"
            />
            
            <!-- Audio Visualizer - Only show in audio mode -->
            <AudioVisualizer 
              v-if="showAudioUI"
              :is-recording="isRecording"
              :is-playing="isPlaying"
              :audio-level="audioLevel"
            />
            
            <!-- Text Mode Info -->
            <div v-if="!showAudioUI" class="backdrop-blur-sm rounded-xl border p-4" :class="[colors.surface, colors.border]">
              <div class="flex items-center space-x-3">
                <svg class="w-6 h-6 text-blue-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                </svg>
                <div>
                  <h3 class="font-medium" :class="colors.headerText">Text Mode Active</h3>
                  <p class="text-sm" :class="colors.textMuted">Audio input/output disabled</p>
                </div>
              </div>
            </div>
          </div>

          <!-- Right Panel - Chat -->
          <div class="lg:col-span-2">
            <ChatPanel
              :messages="messages"
              :input-transcription="inputTranscription"
              :output-transcription="outputTranscription"
              :is-recording="isRecording"
              :is-connected="isConnected"
              :is-muted="isMuted"
              :show-audio-controls="showAudioUI"
              @toggle-recording="toggleRecording"
              @toggle-mute="toggleMute"
              @send-text="sendText"
            />
          </div>
        </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import ConnectionStatus from './components/ConnectionStatus.vue'
import ControlPanel from './components/ControlPanel.vue'
import AudioVisualizer from './components/ModernAudioVisualizer.vue'
import ChatPanel from './components/ChatPanel.vue'
import VideoPanel from './components/VideoPanel.vue'
import ProductScanner from './components/ProductScanner.vue'
import { useSimplePCMAudio } from './composables/useSimplePCMAudio'
import { useTheme } from './composables/useTheme'

// State
const isConnected = ref(false)
const isConnecting = ref(false)
const isRecording = ref(false)
const isPlaying = ref(false)
const isMuted = ref(false)
const audioLevel = ref(0)
const messages = ref([])
const inputTranscription = ref('')
const outputTranscription = ref('')

// Configuration
const selectedModel = ref('gemini-live-2.5-flash-preview-native-audio')
const actualModel = ref('gemini-live-2.5-flash-preview-native-audio') // The model actually being used
const selectedVoice = ref('Aoede')
const features = ref({
  enableVAD: true,
  enableInterruption: true,
  inputTranscription: true,
  outputTranscription: true,
  enableVideo: false,
  outputMode: 'audio'
})

// View State
const currentView = ref('chat') // 'chat' or 'scanner'

// Product Detection State
const detectedProducts = ref([])
const detectionLogs = ref([])
const isWaitingForResponse = ref(false)

// Streaming JSON Buffer System
const jsonBuffer = ref('')
const bufferTimeout = ref(null)
const currentRequestId = ref(null)
const pendingRequests = ref(new Map())
const isBuffering = ref(false)

// Model switching state
const modelSwitchNotification = ref(null)

// Available options
const models = ref({})
const voices = ref({})

// WebSocket
const ws = ref(null)

// Audio handler
const audio = useSimplePCMAudio()

// Theme
const { colors, currentTheme, availableThemes, setTheme, themes } = useTheme()
const showThemes = ref(false)

// Theme dropdown functions
const selectTheme = (themeKey) => {
  setTheme(themeKey)
  showThemes.value = false
}

// View switching functions
const switchToChat = () => {
  console.log('Switching to chat mode')
  currentView.value = 'chat'
  
  // Reset to chat mode defaults
  features.value.outputMode = 'audio'
  features.value.enableVideo = false
  
  // Enhanced cleanup for streaming buffer system
  detectedProducts.value = []
  jsonBuffer.value = ''
  isBuffering.value = false
  if (bufferTimeout.value) {
    clearTimeout(bufferTimeout.value)
    bufferTimeout.value = null
  }
  currentRequestId.value = null
  pendingRequests.value.clear()
  isWaitingForResponse.value = false
  
  // Don't auto-reconnect - let user manually connect if needed
  if (isConnected.value) {
    disconnect()
  }
}

const switchToScanner = () => {
  console.log('Switching to scanner mode')
  currentView.value = 'scanner'
  
  // Clear detected products and JSON buffer
  detectedProducts.value = []
  clearJsonBuffer()
  
  // Don't auto-connect - let user manually connect with their chosen model
}

// Scanner functions
const connectScanner = () => {
  console.log('connectScanner called, current connection status:', isConnected.value)
  
  // Clear detected products and JSON buffer
  detectedProducts.value = []
  clearJsonBuffer()
  
  // Configure for scanner mode
  features.value.enableVideo = true
  features.value.outputMode = 'text' // Product detection works better with text output
  
  console.log('Scanner configuration set:', {
    enableVideo: features.value.enableVideo,
    outputMode: features.value.outputMode
  })
  
  // Connect or reconnect
  if (isConnected.value) {
    console.log('Already connected, reconnecting...')
    disconnect()
    setTimeout(() => {
      connect()
    }, 1000)
  } else {
    console.log('Not connected, connecting...')
    connect()
  }
}

// Connection status
const connectionStatus = computed(() => {
  if (isConnecting.value) return 'connecting'
  if (isConnected.value) return 'connected'
  return 'disconnected'
})

// Audio UI visibility - hide audio controls in text mode
const showAudioUI = computed(() => {
  return features.value.outputMode === 'audio'
})

// Auto-dismiss model switch notification after 5 seconds
const dismissModelSwitchNotification = () => {
  setTimeout(() => {
    modelSwitchNotification.value = null
  }, 5000)
}

// Sync actualModel when selectedModel changes (if not connected)
watch(selectedModel, (newModel) => {
  if (!isConnected.value) {
    actualModel.value = newModel
  }
})

// Configuration from Nuxt runtime config
const config = useRuntimeConfig()

// Load models and voices
onMounted(async () => {
  try {
    const response = await fetch(`${config.public.apiBaseUrl}/api/models`)
    const data = await response.json()
    models.value = data.models
    voices.value = data.voices
    
    // Initialize actualModel to match selectedModel
    actualModel.value = selectedModel.value
  } catch (error) {
    console.error('Failed to load models:', error)
  }
})

// Connect to WebSocket
const connect = async () => {
  try {
    isConnecting.value = true
    
    // Connect to backend using configurable URL
    ws.value = new WebSocket(config.public.websocketUrl)
    
    ws.value.onopen = () => {
      console.log('WebSocket connected')
      
      // Send configuration
      ws.value.send(JSON.stringify({
        model: selectedModel.value,
        voice: selectedVoice.value,
        productDetectionMode: currentView.value === 'scanner',
        ...features.value
      }))
    }
    
    ws.value.onmessage = async (event) => {
      if (event.data instanceof Blob) {
        // Audio data
        isPlaying.value = true
        await audio.playAudio(event.data)
        isPlaying.value = false
      } else {
        // JSON message
        try {
          const data = JSON.parse(event.data)
          handleMessage(data)
        } catch (e) {
          console.error('Failed to parse message:', e)
        }
      }
    }
    
    ws.value.onclose = () => {
      isConnected.value = false
      isConnecting.value = false
      addMessage('system', 'Disconnected from server')
    }
    
    ws.value.onerror = (error) => {
      console.error('WebSocket error:', error)
      isConnecting.value = false
      addMessage('error', 'Connection failed')
    }
    
  } catch (error) {
    console.error('Connection error:', error)
    isConnecting.value = false
    addMessage('error', error.message)
  }
}

// Clear JSON buffer and timeout
const clearJsonBuffer = () => {
  jsonBuffer.value = ''
  if (bufferTimeout.value) {
    clearTimeout(bufferTimeout.value)
    bufferTimeout.value = null
  }
}

// Check if text contains JSON array indicators
const containsJsonIndicators = (text) => {
  const indicators = ['object_name', 'bounding_box', '[', ']', '{', '}']
  return indicators.some(indicator => text.includes(indicator))
}

// Try to parse accumulated JSON from buffer
const tryParseBufferedJson = () => {
  if (!jsonBuffer.value.trim()) return null
  
  const cleaned = cleanJsonText(jsonBuffer.value)
  if (!cleaned) return null
  
  // Handle explicit empty array case
  if (cleaned.trim() === '[]') {
    console.log('🧹 Found empty array [], clearing detections')
    return []
  }
  
  // Debug: Log what we're trying to parse
  console.log('🔍 Trying to parse cleaned JSON:', cleaned)
  
  try {
    const parsed = JSON.parse(cleaned)
    if (Array.isArray(parsed)) {
      console.log('🎯 Successfully parsed buffered JSON:', parsed)
      return parsed
    }
  } catch (e) {
    console.log('🔥 JSON parse failed for buffer:', e.message)
    console.log('🔥 Buffer content:', jsonBuffer.value)
  }
  return null
}

// Clean JSON text by removing markdown and prefixes
const cleanJsonText = (text) => {
  let cleaned = text.trim()
  
  // Remove conversational text that model adds
  cleaned = cleaned.replace(/^I detected.*?(?=\[|```)/is, '')
  cleaned = cleaned.replace(/^Here's.*?(?=\[|```)/is, '')
  cleaned = cleaned.replace(/^Looking at.*?(?=\[|```)/is, '')
  
  // Remove any markdown code blocks (```json, ```, etc.)
  cleaned = cleaned.replace(/^```(?:json)?\s*\n?/i, '').replace(/\n?```\s*$/i, '')
  
  // Remove common prefixes LLMs might add
  cleaned = cleaned.replace(/^(?:here's the json|json response|response):\s*/i, '')
  cleaned = cleaned.replace(/^(?:result|output|answer):\s*/i, '')
  
  // Handle the specific backend format: "json\n[]"
  cleaned = cleaned.replace(/^json\s*\n?/i, '')
  
  // Find JSON array - look for [ ... ] pattern
  const jsonMatch = cleaned.match(/\[[\s\S]*\]/)
  if (jsonMatch) {
    return jsonMatch[0].trim()
  }
  
  // If no array found, try the whole cleaned string
  if (cleaned.includes('[') && cleaned.includes(']')) {
    // Try to find a complete JSON structure
    const startIndex = cleaned.indexOf('[')
    const endIndex = cleaned.lastIndexOf(']')
    if (startIndex !== -1 && endIndex !== -1 && endIndex > startIndex) {
      return cleaned.substring(startIndex, endIndex + 1)
    }
  }
  
  return null
}

// Robust JSON extraction function (legacy support)
const extractJSON = (text) => {
  return cleanJsonText(text)
}

// Process streaming JSON fragments for product detection
const processStreamingJson = (fragment) => {
  console.log('🔍 Processing fragment:', fragment)
  
  // Check if this fragment contains JSON-like content
  if (!containsJsonIndicators(fragment)) {
    console.log('🚫 Fragment has no JSON indicators, skipping')
    return false
  }
  
  // Add fragment to buffer
  jsonBuffer.value += fragment
  console.log('📦 Buffer updated, length:', jsonBuffer.value.length)
  console.log('📦 Current buffer:', jsonBuffer.value)
  
  // Try to parse the current buffer
  const parsed = tryParseBufferedJson()
  if (parsed) {
    // Successfully parsed complete JSON
    console.log('✅ Found complete JSON in buffer!')
    processDetectedProducts(parsed)
    clearJsonBuffer()
    return true
  }
  
  // Set a timeout to clear buffer if no complete JSON is found
  // This prevents indefinite accumulation of invalid fragments
  if (bufferTimeout.value) {
    clearTimeout(bufferTimeout.value)
  }
  
  bufferTimeout.value = setTimeout(() => {
    console.log('⏰ Buffer timeout - clearing incomplete JSON')
    console.log('⏰ Incomplete buffer was:', jsonBuffer.value)
    clearJsonBuffer()
  }, 5000) // Clear buffer after 5 seconds of inactivity
  
  return false
}

// Process validated detected products
const processDetectedProducts = (parsedProducts) => {
  const validProducts = parsedProducts.filter(item => 
    item && 
    typeof item === 'object' && 
    item.object_name && 
    Array.isArray(item.bounding_box) && 
    item.bounding_box.length === 4
  ).map(product => ({
    ...product,
    id: `${product.object_name}_${Math.random()}`
  }))
  
  // Always update detectedProducts - either with valid products or empty array
  detectedProducts.value = validProducts
  console.log('📦 detectedProducts.value updated:', detectedProducts.value)

  if (validProducts.length > 0) {
    console.log('🎯 SUCCESS! Detected products:', validProducts)
    validProducts.forEach(product => {
      console.log(`🔖 "${product.object_name}" at [${product.bounding_box}]`)
    })
    
    const timestamp = new Date().toLocaleTimeString()
    const logEntry = `${timestamp}: ✅ Detected ${validProducts.length} products`
    detectionLogs.value.push(logEntry)
    
    if (detectionLogs.value.length > 20) {
      detectionLogs.value = detectionLogs.value.slice(-20)
    }
  } else {
    console.log('🧹 No products detected - clearing previous detections')
    const timestamp = new Date().toLocaleTimeString()
    const logEntry = `${timestamp}: 🧹 No products found - cleared detections`
    detectionLogs.value.push(logEntry)
    
    if (detectionLogs.value.length > 20) {
      detectionLogs.value = detectionLogs.value.slice(-20)
    }
  }
}

// Fragment detection and processing for streaming JSON
const detectJsonFragment = (text) => {
  // Count brackets to determine if JSON is complete
  const openBrackets = (text.match(/\[/g) || []).length
  const closeBrackets = (text.match(/\]/g) || []).length
  const openBraces = (text.match(/\{/g) || []).length
  const closeBraces = (text.match(/\}/g) || []).length
  
  const indicators = {
    hasJsonStart: /^\s*[\[{]/.test(text) || text.includes('[') || text.includes('{'),
    hasJsonEnd: /[\]\}]\s*$/.test(text) || text.includes(']') || text.includes('}'),
    hasJsonContent: /(?:object_name|bounding_box|[:\[\]{},"])/.test(text),
    hasMarkdown: /```(?:json)?/.test(text),
    isError: /(?:error|failed|cannot|unable|privacy|refuse)/i.test(text),
    isBalanced: openBrackets === closeBrackets && openBraces === closeBraces,
    isCompleteArray: openBrackets > 0 && openBrackets === closeBrackets && openBraces === closeBraces
  }
  return indicators
}

const processJsonFragment = (fragment) => {
  if (!fragment || fragment.trim() === '') return false
  
  const fragmentInfo = detectJsonFragment(fragment)
  console.log('🔍 Processing fragment:', fragment.substring(0, 100) + (fragment.length > 100 ? '...' : ''))
  
  // Skip obvious error responses unless we're already buffering
  if (fragmentInfo.isError && !isBuffering.value) {
    console.log('❌ Skipping error fragment')
    return false
  }
  
  // Start buffering on JSON indicators or if already buffering
  if (fragmentInfo.hasJsonContent || isBuffering.value || fragmentInfo.hasJsonStart) {
    if (!isBuffering.value) {
      console.log('🚀 Starting JSON fragment buffering')
      jsonBuffer.value = ''
      isBuffering.value = true
    }
    
    // Add fragment to buffer
    jsonBuffer.value += fragment
    console.log(`📦 Buffer updated: ${jsonBuffer.value.length} chars`)
    
    // Try parsing if we have balanced JSON structure
    const bufferInfo = detectJsonFragment(jsonBuffer.value)
    if (bufferInfo.isCompleteArray || (fragmentInfo.hasJsonEnd && bufferInfo.isBalanced)) {
      console.log('🎯 Attempting to parse accumulated buffer (balanced JSON detected)')
      const parsed = tryParseBufferedJson()
      if (parsed !== null) { // Allow empty arrays (parsed = [])
        console.log('🎯 SUCCESS! Processing parsed products:', parsed)
        processDetectedProducts(parsed)
        jsonBuffer.value = ''
        isBuffering.value = false
        return true
      }
    }
    
    // Reset buffer timeout for active accumulation
    if (bufferTimeout.value) {
      clearTimeout(bufferTimeout.value)
    }
    
    bufferTimeout.value = setTimeout(() => {
      console.log('⏰ Fragment buffer timeout - clearing incomplete JSON')
      console.log('📝 Incomplete buffer was:', jsonBuffer.value.substring(0, 200) + '...')
      jsonBuffer.value = ''
      isBuffering.value = false
    }, 4000) // Shorter timeout for active buffering
    
    return false
  }
  
  return false
}

// Handle incoming messages
const handleMessage = (data) => {
  switch (data.type) {
    case 'connected':
      isConnected.value = true
      isConnecting.value = false
      
      // Handle model switching notification
      if (data.modelSwitched) {
        // Only update actualModel if there was a switch
        actualModel.value = data.model
        modelSwitchNotification.value = {
          from: data.modelSwitched.from,
          to: data.modelSwitched.to,
          reason: data.modelSwitched.reason
        }
        dismissModelSwitchNotification()
        addMessage('system', `Model switched: ${data.modelSwitched.reason}`)
      } else {
        // No switch occurred - actualModel should match selectedModel
        actualModel.value = selectedModel.value
        modelSwitchNotification.value = null
      }
      
      addMessage('system', `Connected to ${data.model} with voice ${data.voice}`)
      
      // Auto-start recording if VAD is enabled AND audio mode is active
      if (features.value.enableVAD && showAudioUI.value) {
        startRecording()
      }
      break
      
    case 'inputTranscription':
      inputTranscription.value = data.text
      // Only add as message when complete sentence
      if (data.text && data.text.trim().length > 0) {
        // Update or add user message
        const lastUserMsg = messages.value.filter(m => m.type === 'user').pop()
        if (lastUserMsg && !lastUserMsg.finalized) {
          lastUserMsg.content = data.text
        } else {
          addMessage('user', data.text, false)
        }
      }
      break
      
    case 'outputTranscription':
      outputTranscription.value = data.text
      if (data.text && data.text.trim().length > 0) {
        // Check if this is a "no products detected" response in scanner mode
        if (currentView.value === 'scanner' && (
          data.text.trim() === '[]' ||
          data.text.includes('[]') || 
          data.text.includes('json\n[]') ||
          data.text.includes('```json\n[]') ||
          data.text.toLowerCase().includes('no products') ||
          data.text.toLowerCase().includes('no items') ||
          data.text.toLowerCase().includes('nothing detected') ||
          data.text.toLowerCase().includes('no commercial products') ||
          data.text.toLowerCase().includes('empty array') ||
          data.text.toLowerCase().includes('none detected') ||
          data.text.toLowerCase().includes('no matches') ||
          data.text.toLowerCase().includes("didn't detect any") ||
          data.text.toLowerCase().includes("did not detect any") ||
          data.text.toLowerCase().includes("couldn't find any") ||
          data.text.toLowerCase().includes("could not find any")
        )) {
          console.log('🧹 Detected "no products" response, FORCE clearing detections')
          detectedProducts.value = []
          isWaitingForResponse.value = false
          
          // Force clear any lingering buffer data
          jsonBuffer.value = ''
          isBuffering.value = false
          if (bufferTimeout.value) {
            clearTimeout(bufferTimeout.value)
            bufferTimeout.value = null
          }
          
          const timestamp = new Date().toLocaleTimeString()
          const logEntry = `${timestamp}: 🧹 FORCE CLEAR: No products found`
          detectionLogs.value.push(logEntry)
          
          if (detectionLogs.value.length > 20) {
            detectionLogs.value = detectionLogs.value.slice(-20)
          }
        }
        
        // Find the last assistant message
        const lastAssistantMsg = messages.value.filter(m => m.type === 'assistant').pop()
        
        // If we have an unfinalized message, append to it
        if (lastAssistantMsg && !lastAssistantMsg.finalized) {
          // Append the new text with a space
          lastAssistantMsg.content = lastAssistantMsg.content + ' ' + data.text
        } else {
          // Create a new message only if there's no unfinalized message
          addMessage('assistant', data.text, false)
        }
      }
      break
      
    case 'turnComplete':
      // Finalize the last assistant message when turn is complete
      const lastMsg = messages.value.filter(m => m.type === 'assistant').pop()
      if (lastMsg && !lastMsg.finalized) {
        lastMsg.finalized = true
      }
      // Clear output transcription when turn is complete
      outputTranscription.value = ''
      
      // Also finalize any unfinalized user messages
      const lastUserMsg = messages.value.filter(m => m.type === 'user').pop()
      if (lastUserMsg && !lastUserMsg.finalized) {
        lastUserMsg.finalized = true
        inputTranscription.value = ''
      }
      
      // In scanner mode, mark as ready for next detection and clear buffer
      if (currentView.value === 'scanner') {
        isWaitingForResponse.value = false
        clearJsonBuffer() // Clear any incomplete JSON from previous response
      }
      break
      
    case 'generationComplete':
      // Also finalize on generation complete
      const lastAssistMsg = messages.value.filter(m => m.type === 'assistant').pop()
      if (lastAssistMsg && !lastAssistMsg.finalized) {
        lastAssistMsg.finalized = true
      }
      // Clear output transcription when generation is complete
      outputTranscription.value = ''
      
      // In scanner mode, allow next detection request and clear buffer
      if (currentView.value === 'scanner') {
        isWaitingForResponse.value = false
        clearJsonBuffer() // Clear any incomplete JSON from previous response
      }
      break
      
    case 'interrupted':
      audio.stopPlayback()
      addMessage('system', 'Response interrupted')
      break
      
    case 'productDetection':
      detectedProducts.value = data.products || []
      
      // Log for debugging
      const timestamp = new Date().toLocaleTimeString()
      const logEntry = `${timestamp}: Detected ${data.products?.length || 0} products`
      detectionLogs.value.push(logEntry)
      
      // Keep only last 10 logs
      if (detectionLogs.value.length > 10) {
        detectionLogs.value = detectionLogs.value.slice(-10)
      }
      break
      
    case 'text':
      // Process streaming JSON responses in scanner mode with buffering
      if (currentView.value === 'scanner') {
        console.log('🔍 Scanner received text fragment:', data.content)
        
        if (data.content && data.content.trim()) {
          // Use streaming JSON fragment processor
          const wasProcessed = processJsonFragment(data.content.trim())
          
          // Log the raw fragment for debugging
          const timestamp = new Date().toLocaleTimeString()
          const logEntry = `${timestamp}: Fragment: "${data.content.substring(0, 50)}${data.content.length > 50 ? '...' : ''}"`
          detectionLogs.value.push(logEntry)
          
          // Keep only last 20 logs
          if (detectionLogs.value.length > 20) {
            detectionLogs.value = detectionLogs.value.slice(-20)
          }
        }
      } else {
        addMessage('assistant', data.content)
      }
      break
      
    case 'error':
      addMessage('error', data.message)
      break
  }
}

// Disconnect
const disconnect = () => {
  if (ws.value) {
    ws.value.close()
    ws.value = null
  }
  isConnected.value = false
  actualModel.value = selectedModel.value // Reset to selected model
  modelSwitchNotification.value = null // Clear any notifications
  detectedProducts.value = [] // Clear detected products
  
  // Enhanced cleanup for streaming buffer system
  jsonBuffer.value = ''
  isBuffering.value = false
  if (bufferTimeout.value) {
    clearTimeout(bufferTimeout.value)
    bufferTimeout.value = null
  }
  currentRequestId.value = null
  pendingRequests.value.clear()
  
  stopRecording()
}

// Toggle recording
const toggleRecording = async () => {
  if (isRecording.value) {
    stopRecording()
  } else {
    await startRecording()
  }
}

// Start recording
const startRecording = async () => {
  try {
    const success = await audio.startRecording(
      (pcmData) => {
        // Send audio data to WebSocket only if not muted
        if (ws.value && ws.value.readyState === WebSocket.OPEN && !isMuted.value) {
          ws.value.send(pcmData)
        }
      },
      (level) => {
        // Update audio level for visualizer
        audioLevel.value = level
      }
    )
    
    if (success) {
      isRecording.value = true
      if (!features.value.enableVAD) {
        addMessage('system', 'Recording started - speak now!')
      }
    } else {
      addMessage('error', 'Failed to start recording')
    }
    
  } catch (error) {
    console.error('Recording error:', error)
    addMessage('error', 'Failed to start recording: ' + error.message)
  }
}

// Stop recording
const stopRecording = () => {
  audio.stopRecording()
  isRecording.value = false
  audioLevel.value = 0
  if (!features.value.enableVAD) {
    addMessage('system', 'Recording stopped')
  }
}

// Send text message
const sendText = (text) => {
  if (ws.value && ws.value.readyState === WebSocket.OPEN) {
    ws.value.send(JSON.stringify({ type: 'text', text }))
    addMessage('user', text)
  }
}

// Toggle mute
const toggleMute = () => {
  isMuted.value = !isMuted.value
  if (isMuted.value) {
    addMessage('system', 'Microphone muted')
  } else {
    addMessage('system', 'Microphone unmuted')
  }
}

// Live detection system with request expiry for truly live behavior
let detectionIntervalId = null
let lastDetectionFrame = null
let lastRequestTime = 0
const REQUEST_EXPIRY_MS = 3500 // 3.5 second expiry for requests (increased to reduce interrupts)

// Send video frame - just store latest frame, detection happens on interval
const sendVideoFrame = (frameData) => {
  if (ws.value && ws.value.readyState === WebSocket.OPEN) {
    // Always store the latest frame for live detection
    lastDetectionFrame = frameData
    
    // Just send the video stream continuously (for live video feed)
    ws.value.send(JSON.stringify({
      type: 'video',
      data: frameData.data,
      mimeType: frameData.mimeType
    }))
  }
}

// Start live detection interval - sends detection requests at regular intervals
const startLiveDetection = (intervalMs = 2000) => {
  if (detectionIntervalId) {
    clearInterval(detectionIntervalId)
  }
  
  console.log(`Starting live detection every ${intervalMs}ms`)
  
  detectionIntervalId = setInterval(() => {
    const now = Date.now()
    
    // Check if previous request has expired (older than 3.5 seconds)
    if (isWaitingForResponse.value && (now - lastRequestTime) > REQUEST_EXPIRY_MS) {
      console.log('🕒 Request expired after 3.5s, allowing new request')
      isWaitingForResponse.value = false
      lastRequestTime = 0
    }
    
    // Only send detection if we have a frame and not currently waiting
    if (lastDetectionFrame && !isWaitingForResponse.value && currentView.value === 'scanner') {
      sendDetectionRequest(lastDetectionFrame)
    }
  }, intervalMs)
}

// Stop live detection
const stopLiveDetection = () => {
  if (detectionIntervalId) {
    clearInterval(detectionIntervalId)
    detectionIntervalId = null
    console.log('Stopped live detection')
  }
}

// Send detection request with prompt
const sendDetectionRequest = (frameData) => {
  if (ws.value && ws.value.readyState === WebSocket.OPEN && frameData) {
    isWaitingForResponse.value = true
    lastRequestTime = Date.now() // Track request timing for expiry
    
    // Clear previous JSON response for new detection
    
    ws.value.send(JSON.stringify({
      type: 'video',
      data: frameData.data,
      mimeType: frameData.mimeType
      // No prompt - let backend use its constrained PRODUCT_DETECTION_PROMPT
    }))
    
    const timestamp = new Date().toLocaleTimeString()
    const logEntry = `${timestamp}: Sent detection request`
    detectionLogs.value.push(logEntry)
    
    // Keep only last 20 logs
    if (detectionLogs.value.length > 20) {
      detectionLogs.value = detectionLogs.value.slice(-20)
    }
  }
}

// Update detection interval
const updateDetectionInterval = (intervalMs) => {
  console.log(`Updating detection interval to ${intervalMs}ms`)
  if (currentView.value === 'scanner' && isConnected.value) {
    stopLiveDetection()
    startLiveDetection(intervalMs)
  }
}

// Add message to chat
const addMessage = (type, content, finalized = true) => {
  messages.value.push({
    id: Date.now(),
    type,
    content,
    timestamp: new Date(),
    finalized
  })
  
  // Keep only last 50 messages
  if (messages.value.length > 50) {
    messages.value = messages.value.slice(-50)
  }
}

// Cleanup
onUnmounted(() => {
  stopLiveDetection()
  clearJsonBuffer()
  disconnect()
})

// Page meta
const pageTitle = computed(() => {
  return currentView.value === 'scanner' 
    ? 'Gemini Live Scanner - Product Detection' 
    : 'Gemini Live Chat - Real-time AI Conversation'
})

const pageDescription = computed(() => {
  return currentView.value === 'scanner'
    ? 'Real-time product detection with AI-powered offers and discounts'
    : 'Experience real-time voice and video chat with Gemini AI'
})

useHead({
  title: pageTitle,
  meta: [
    { name: 'description', content: pageDescription }
  ]
})
</script>