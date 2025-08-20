<template>
  <div class="h-full bg-gradient-to-br flex" :class="colors.background">
    <!-- Main Scanner Area -->
    <div class="flex-1 flex flex-col items-center justify-center relative">
      <!-- Video Display -->
      <div v-if="isVideoActive" class="relative w-full h-full bg-black">
        <video 
          ref="videoElement"
          class="w-full h-full object-contain"
          autoplay
          muted
          playsinline
          @loadedmetadata="onVideoLoaded"
        ></video>
        
        <!-- Product Detection Overlays -->
        <ProductDetectionOverlay 
          :detected-products="detectedProducts"
          :video-width="videoElement?.videoWidth || 1280"
          :video-height="videoElement?.videoHeight || 720"
        />
        
        <!-- Video Controls Overlay -->
        <div class="absolute bottom-4 right-4 flex space-x-2">
          <button
            @click="stopVideo"
            class="p-3 bg-red-600/80 backdrop-blur-sm rounded-full text-white hover:bg-red-700 transition-colors"
          >
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 10a1 1 0 011-1h4a1 1 0 011 1v4a1 1 0 01-1 1h-4a1 1 0 01-1-1v-4z" />
            </svg>
          </button>
        </div>
      </div>

      <!-- Scanner Start Screen -->
      <div v-else class="flex flex-col items-center justify-center space-y-8 p-8">
        <div class="text-center">
          <svg class="w-24 h-24 mx-auto mb-6 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1" d="M3 9a2 2 0 012-2h.93a2 2 0 001.664-.89l.812-1.22A2 2 0 0110.07 4h3.86a2 2 0 011.664.89l.812 1.22A2 2 0 0018.07 7H19a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V9z" />
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1" d="M15 13a3 3 0 11-6 0 3 3 0 016 0z" />
          </svg>
          <h2 class="text-3xl font-bold mb-2" :class="colors.headerText">Ready to Scan Products</h2>
          <p class="text-lg" :class="colors.textSecondary">Choose your input source to start detection</p>
        </div>
        
        <div class="flex space-x-4">
          <button
            @click="startCamera"
            class="flex items-center space-x-3 px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white rounded-lg font-medium transition-colors"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" />
            </svg>
            <span>Start Camera</span>
          </button>
          
          <button
            @click="startScreenShare"
            class="flex items-center space-x-3 px-6 py-3 bg-purple-600 hover:bg-purple-700 text-white rounded-lg font-medium transition-colors"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
            </svg>
            <span>Share Screen</span>
          </button>
        </div>
      </div>
    </div>

    <!-- Right Sidebar - Dashboard -->
    <div class="w-80 bg-white/95 backdrop-blur-sm border-l" :class="colors.border">
      <div class="p-6 space-y-6">
        <!-- Model Configuration -->
        <div>
          <h3 class="text-lg font-semibold mb-4" :class="colors.headerText">Model Configuration</h3>
          
          <div class="space-y-3">
            <div>
              <label class="block text-sm font-medium mb-2" :class="colors.text">Selected Model</label>
              <select 
                :value="selectedModel"
                @change="emit('update:model', $event.target.value)"
                :disabled="isConnected"
                class="w-full px-3 py-2 border rounded-lg text-sm focus:outline-none focus:border-purple-500" 
                :class="[colors.surface, colors.border, colors.text, isConnected ? 'opacity-50 cursor-not-allowed' : '']"
              >
                <option value="">Select a model...</option>
                <option v-for="(model, key) in models" :key="key" :value="key">
                  {{ model.displayName || key }}
                </option>
              </select>
            </div>
            
            <div>
              <label class="block text-sm font-medium mb-2" :class="colors.text">Active Model</label>
              <div class="px-3 py-2 border rounded-lg text-sm" :class="[colors.surface, colors.border, colors.text]">
                {{ actualModel || 'Not connected' }}
              </div>
            </div>
            
            <div>
              <label class="block text-sm font-medium mb-2" :class="colors.text">Connection Status</label>
              <div class="flex items-center justify-between">
                <div class="flex items-center space-x-2">
                  <div class="w-2 h-2 rounded-full" :class="isConnected ? 'bg-green-500' : 'bg-red-500'"></div>
                  <span class="text-sm" :class="colors.text">
                    {{ isConnected ? 'Connected' : 'Disconnected' }}
                  </span>
                </div>
                <button
                  v-if="!isConnected"
                  @click="emit('connect-scanner')"
                  class="px-3 py-1 text-xs bg-blue-600 hover:bg-blue-700 text-white rounded-md transition-colors"
                >
                  Connect
                </button>
                <button
                  v-else
                  @click="emit('disconnect-scanner')"
                  class="px-3 py-1 text-xs bg-red-600 hover:bg-red-700 text-white rounded-md transition-colors"
                >
                  Disconnect
                </button>
              </div>
            </div>
          </div>
        </div>

        <!-- Detection Settings -->
        <div>
          <h3 class="text-lg font-semibold mb-4" :class="colors.headerText">Detection Settings</h3>
          
          <div class="space-y-4">
            <div>
              <label class="block text-sm font-medium mb-2" :class="colors.text">Confidence Threshold</label>
              <select 
                v-model="confidenceThreshold" 
                class="w-full px-3 py-2 border rounded-lg focus:outline-none focus:border-purple-500" 
                :class="[colors.surface, colors.border]"
              >
                <option value="40">40%</option>
                <option value="60">60%</option>
                <option value="80">80%</option>
              </select>
            </div>
            
            <div class="flex items-center justify-between">
              <span class="text-sm font-medium" :class="colors.text">Show Offers</span>
              <label class="relative inline-flex items-center cursor-pointer">
                <input v-model="showOffers" type="checkbox" class="sr-only peer">
                <div class="w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-blue-300 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-blue-600"></div>
              </label>
            </div>
            
            <div class="flex items-center justify-between">
              <span class="text-sm font-medium" :class="colors.text">Detection Status</span>
              <div class="flex items-center space-x-2">
                <div 
                  class="w-2 h-2 rounded-full" 
                  :class="isWaitingForResponse ? 'bg-orange-500 animate-pulse' : 'bg-green-500'"
                ></div>
                <span class="text-xs" :class="colors.text">
                  {{ isWaitingForResponse ? 'Processing...' : 'Ready' }}
                </span>
              </div>
            </div>
          </div>
        </div>

        <!-- Statistics -->
        <div>
          <h3 class="text-lg font-semibold mb-4" :class="colors.headerText">Statistics</h3>
          
          <div class="space-y-3">
            <div class="flex justify-between">
              <span class="text-sm" :class="colors.textSecondary">Total Detections:</span>
              <span class="font-bold" :class="colors.text">{{ totalDetections }}</span>
            </div>
            
            <div class="flex justify-between">
              <span class="text-sm" :class="colors.textSecondary">Frame Rate:</span>
              <span class="font-bold" :class="colors.text">{{ frameRate }} FPS</span>
            </div>
            
            <div class="flex justify-between">
              <span class="text-sm" :class="colors.textSecondary">Camera Status:</span>
              <span class="font-bold" :class="[isVideoActive ? 'text-green-600' : 'text-gray-500']">
                {{ isVideoActive ? 'Active' : 'Inactive' }}
              </span>
            </div>
            
            <div class="flex justify-between">
              <span class="text-sm" :class="colors.textSecondary">Processing Time:</span>
              <span class="font-bold" :class="colors.text">{{ processingTime }}ms</span>
            </div>
            
            <div class="flex justify-between">
              <span class="text-sm" :class="colors.textSecondary">Last Response:</span>
              <span class="font-bold" :class="colors.text">{{ lastResponse }}</span>
            </div>
          </div>
        </div>

        <!-- Target Products -->
        <div>
          <h3 class="text-lg font-semibold mb-4" :class="colors.headerText">Target Products</h3>
          
          <div class="space-y-2">
            <label v-for="product in targetProducts" :key="product.key" class="flex items-center space-x-3">
              <input 
                v-model="product.enabled" 
                type="checkbox" 
                class="w-4 h-4 text-blue-600 bg-gray-100 border-gray-300 rounded focus:ring-blue-500"
              >
              <div class="flex items-center space-x-2">
                <div class="w-3 h-3 rounded-full" :class="product.color"></div>
                <span class="text-sm" :class="colors.text">{{ product.name }}</span>
              </div>
            </label>
          </div>
        </div>

        <!-- Frame Rate Control -->
        <div>
          <h3 class="text-lg font-semibold mb-4" :class="colors.headerText">Performance</h3>
          
          <div>
            <label class="block text-sm font-medium mb-2" :class="colors.text">Detection Rate</label>
            <select 
              v-model="detectionInterval" 
              @change="updateDetectionRate"
              class="w-full px-3 py-2 border rounded-lg focus:outline-none focus:border-purple-500" 
              :class="[colors.surface, colors.border]"
            >
              <option value="100">10 FPS (Fast)</option>
              <option value="200">5 FPS (Balanced)</option>
              <option value="500">2 FPS (Battery Saver)</option>
              <option value="1000">1 FPS (Slow)</option>
              <option value="2000">0.5 FPS (Very Slow)</option>
              <option value="5000">0.2 FPS (Ultra Slow)</option>
            </select>
          </div>
        </div>

        <!-- Debug Information -->
        <div>
          <h3 class="text-lg font-semibold mb-4" :class="colors.headerText">Debug Information</h3>
          
          <div class="space-y-3">
            <div>
              <label class="block text-sm font-medium mb-2" :class="colors.text">Raw JSON Response</label>
              <div class="px-3 py-2 border rounded-lg text-xs font-mono bg-gray-50 max-h-32 overflow-y-auto whitespace-pre-wrap break-words" :class="[colors.border]">
                {{ lastJsonResponse || 'No response yet' }}
              </div>
            </div>
            
            <div>
              <label class="block text-sm font-medium mb-2" :class="colors.text">Detection Log</label>
              <div class="px-3 py-2 border rounded-lg text-xs max-h-40 overflow-y-auto" :class="[colors.surface, colors.border, colors.text]">
                <div v-for="(log, index) in detectionLogs" :key="index" class="mb-1 font-mono">
                  {{ log }}
                </div>
                <div v-if="detectionLogs.length === 0" class="text-gray-500">
                  No detection logs yet
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick } from 'vue'
import { useTheme } from '../composables/useTheme'
import ProductDetectionOverlay from './ProductDetectionOverlay.vue'

const emit = defineEmits(['video-frame', 'connect-scanner', 'disconnect-scanner', 'update:model'])

const props = defineProps({
  isConnected: {
    type: Boolean,
    default: false
  },
  detectedProducts: {
    type: Array,
    default: () => []
  },
  actualModel: {
    type: String,
    default: 'Not connected'
  },
  selectedModel: {
    type: String,
    default: ''
  },
  models: {
    type: Object,
    default: () => ({})
  },
  lastJsonResponse: {
    type: String,
    default: ''
  },
  detectionLogs: {
    type: Array,
    default: () => []
  },
  isWaitingForResponse: {
    type: Boolean,
    default: false
  }
})

// Theme
const { colors } = useTheme()

// Video state
const videoElement = ref(null)
const isVideoActive = ref(false)
const activeSource = ref('')

// Detection settings
const confidenceThreshold = ref('60')
const showOffers = ref(true)
const detectionInterval = ref(1000)

// Statistics
const totalDetections = ref(0)
const frameRate = ref(5)
const processingTime = ref(0)
const lastResponse = ref('Never')

// Target products
const targetProducts = ref([
  { key: 'iphone', name: 'iPhone', enabled: true, color: 'bg-blue-500' },
  { key: 'hajmola', name: 'Hajmola', enabled: false, color: 'bg-yellow-500' },
  { key: 'fitbit', name: 'Fitbit Watch', enabled: true, color: 'bg-green-500' }
])

// Media stream
let mediaStream = null
let frameInterval = null

// Video loaded handler
const onVideoLoaded = () => {
  console.log('Video metadata loaded, dimensions:', videoElement.value.videoWidth, 'x', videoElement.value.videoHeight)
  startFrameCapture()
}

const startCamera = async () => {
  try {
    console.log('Starting camera...')
    stopVideo()
    
    // Request camera access
    mediaStream = await navigator.mediaDevices.getUserMedia({
      video: {
        width: { ideal: 1280, min: 640 },
        height: { ideal: 720, min: 480 },
        facingMode: 'user' // Start with front camera for better user experience
      }
    })
    
    console.log('Camera stream obtained:', mediaStream)
    console.log('Video element exists:', !!videoElement.value)
    
    // Set video source first, then wait for the element to be ready
    activeSource.value = 'camera'
    isVideoActive.value = true
    
    // Wait for next tick to ensure DOM is updated
    await nextTick()
    
    if (videoElement.value && mediaStream) {
      videoElement.value.srcObject = mediaStream
      
      console.log('Video element configured, waiting for metadata')
      
      // Add error handler
      videoElement.value.onerror = (e) => {
        console.error('Video element error:', e)
      }
      
      // Add play handler
      videoElement.value.onplay = () => {
        console.log('Video started playing')
      }
    } else {
      console.error('Video element or media stream missing after nextTick:', {
        videoElement: !!videoElement.value,
        mediaStream: !!mediaStream
      })
    }
    
  } catch (error) {
    console.error('Camera error:', error)
    alert(`Failed to access camera: ${error.message}\n\nPlease ensure:\n1. Camera permissions are granted\n2. Camera is not being used by another application\n3. You're using HTTPS or localhost`)
  }
}

const startScreenShare = async () => {
  try {
    console.log('Starting screen share...')
    stopVideo()
    
    mediaStream = await navigator.mediaDevices.getDisplayMedia({
      video: {
        width: { ideal: 1920 },
        height: { ideal: 1080 }
      },
      audio: false
    })
    
    console.log('Screen share stream obtained:', mediaStream)
    
    // Set video source first, then wait for the element to be ready
    activeSource.value = 'screen'
    isVideoActive.value = true
    
    // Wait for next tick to ensure DOM is updated
    await nextTick()
    
    if (videoElement.value && mediaStream) {
      videoElement.value.srcObject = mediaStream
      
      // Handle screen share ending
      mediaStream.getVideoTracks()[0].onended = () => {
        console.log('Screen share ended by user')
        stopVideo()
      }
    } else {
      console.error('Video element or media stream missing for screen share after nextTick:', {
        videoElement: !!videoElement.value,
        mediaStream: !!mediaStream
      })
    }
    
  } catch (error) {
    console.error('Screen share error:', error)
    if (error.name === 'NotAllowedError') {
      alert('Screen sharing permission denied. Please allow screen sharing and try again.')
    } else {
      alert(`Failed to start screen share: ${error.message}`)
    }
  }
}

const stopVideo = () => {
  if (mediaStream) {
    mediaStream.getTracks().forEach(track => track.stop())
    mediaStream = null
  }
  
  if (videoElement.value) {
    videoElement.value.srcObject = null
  }
  
  isVideoActive.value = false
  activeSource.value = ''
  
  if (frameInterval) {
    clearInterval(frameInterval)
    frameInterval = null
  }
}

const startFrameCapture = () => {
  console.log('Starting frame capture with interval:', detectionInterval.value)
  const canvas = document.createElement('canvas')
  const ctx = canvas.getContext('2d')
  
  frameInterval = setInterval(() => {
    if (videoElement.value && videoElement.value.readyState === 4) {
      const startTime = Date.now()
      
      canvas.width = videoElement.value.videoWidth
      canvas.height = videoElement.value.videoHeight
      ctx.drawImage(videoElement.value, 0, 0)
      
      console.log('Capturing frame:', canvas.width, 'x', canvas.height)
      
      canvas.toBlob((blob) => {
        if (blob) {
          const reader = new FileReader()
          reader.onloadend = () => {
            console.log('Emitting video frame')
            emit('video-frame', {
              data: reader.result.split(',')[1],
              mimeType: 'image/jpeg'
              // No prompt - rely on initial system prompt to avoid interruptions
            })
            
            // Update processing metrics
            processingTime.value = Date.now() - startTime
            lastResponse.value = new Date().toLocaleTimeString()
          }
          reader.readAsDataURL(blob)
        }
      }, 'image/jpeg', 0.8)
    } else {
      console.log('Video not ready, readyState:', videoElement.value?.readyState)
    }
  }, parseInt(detectionInterval.value))
}

const updateDetectionRate = () => {
  frameRate.value = Math.round(1000 / parseInt(detectionInterval.value))
  
  if (isVideoActive.value) {
    if (frameInterval) {
      clearInterval(frameInterval)
    }
    startFrameCapture()
  }
}

// Watch for detected products to update statistics
const updateStats = () => {
  if (props.detectedProducts.length > 0) {
    totalDetections.value++
  }
}

onMounted(() => {
  // Watch for product detection changes
  const unwatchProducts = computed(() => props.detectedProducts)
  
  // Update frame rate display
  frameRate.value = Math.round(1000 / parseInt(detectionInterval.value))
})

onUnmounted(() => {
  stopVideo()
})

// Watch detected products for statistics
computed(() => {
  if (props.detectedProducts.length > 0) {
    updateStats()
  }
  return props.detectedProducts
})
</script>