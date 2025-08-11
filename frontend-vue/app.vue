<template>
  <div class="min-h-screen bg-gradient-to-br" :class="colors.background">
    <!-- Background pattern -->
    <div class="absolute inset-0 opacity-20">
      <div class="absolute inset-0" style="background-image: url(&quot;data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%239C92AC' fill-opacity='0.05'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E&quot;)"></div>
    </div>
    
    <div class="relative z-10 max-w-7xl mx-auto p-4 sm:p-6">
      <!-- Header -->
      <header class="mb-6 sm:mb-8">
        <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
          <div class="flex items-center space-x-3 sm:space-x-4">
            <div class="w-10 h-10 sm:w-12 sm:h-12 rounded-xl bg-gradient-to-br flex items-center justify-center flex-shrink-0" :class="colors.primary">
              <svg class="w-6 h-6 sm:w-8 sm:h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
              </svg>
            </div>
            <div>
              <h1 class="text-2xl sm:text-3xl font-bold" :class="colors.headerText">Gemini Live Chat</h1>
              <p class="text-sm sm:text-base" :class="colors.textSecondary">Real-time AI conversation</p>
            </div>
          </div>
          
          <div class="flex items-center space-x-4">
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

      <!-- Main Content -->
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

        <!-- Video Panel - Responsive floating overlay -->
        <div v-if="features.enableVideo && isConnected" 
             class="absolute top-0 right-0 z-20 w-80 max-w-[90vw] m-2 sm:m-4">
          <VideoPanel @video-frame="sendVideoFrame" />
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
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import ConnectionStatus from './components/ConnectionStatus.vue'
import ControlPanel from './components/ControlPanel.vue'
import AudioVisualizer from './components/ModernAudioVisualizer.vue'
import ChatPanel from './components/ChatPanel.vue'
import VideoPanel from './components/VideoPanel.vue'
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
      
    case 'text':
      addMessage('assistant', data.content)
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
      break
      
    case 'generationComplete':
      // Also finalize on generation complete
      const lastAssistMsg = messages.value.filter(m => m.type === 'assistant').pop()
      if (lastAssistMsg && !lastAssistMsg.finalized) {
        lastAssistMsg.finalized = true
      }
      // Clear output transcription when generation is complete
      outputTranscription.value = ''
      break
      
    case 'interrupted':
      audio.stopPlayback()
      addMessage('system', 'Response interrupted')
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

// Send video frame
const sendVideoFrame = (frameData) => {
  if (ws.value && ws.value.readyState === WebSocket.OPEN) {
    ws.value.send(JSON.stringify({
      type: 'video',
      data: frameData.data,
      mimeType: frameData.mimeType
    }))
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
  disconnect()
})

// Page meta
useHead({
  title: 'Gemini Live Chat - Real-time AI Conversation',
  meta: [
    { name: 'description', content: 'Experience real-time voice and video chat with Gemini AI' }
  ]
})
</script>