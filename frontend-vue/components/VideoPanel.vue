<template>
  <div class="backdrop-blur-sm rounded-xl p-6 border" :class="[colors.surface, colors.border]">
    <div class="flex items-center justify-between mb-4">
      <h3 class="text-lg font-medium" :class="colors.headerText">Video Input</h3>
      <div class="flex space-x-2">
        <button
          @click="() => startVideo('camera')"
          :class="[
            'px-3 py-1 rounded-lg text-sm font-medium transition-colors',
            activeSource === 'camera' 
              ? 'bg-purple-600 text-white' 
              : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
          ]"
        >
          Camera
        </button>
        <button
          @click="() => startVideo('screen')"
          :class="[
            'px-3 py-1 rounded-lg text-sm font-medium transition-colors',
            activeSource === 'screen' 
              ? 'bg-purple-600 text-white' 
              : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
          ]"
        >
          Screen
        </button>
      </div>
    </div>
    
    <div class="relative">
      <video 
        ref="videoElement"
        class="w-full h-64 rounded-lg bg-black object-cover"
        autoplay
        muted
        playsinline
      ></video>
      
      <!-- Product Detection Overlay -->
      <ProductDetectionOverlay 
        v-if="productDetectionMode"
        :detected-products="detectedProducts"
        :video-width="videoElement?.videoWidth || 640"
        :video-height="videoElement?.videoHeight || 480"
      />
      
      <div class="absolute top-4 left-4">
        <div v-if="isActive" class="flex items-center space-x-2 bg-black/50 backdrop-blur-sm px-3 py-1 rounded-full">
          <div class="w-2 h-2 bg-red-500 rounded-full animate-pulse"></div>
          <span class="text-sm font-medium" :class="colors.text">
            {{ activeSource === 'camera' ? 'Camera' : 'Screen Share' }} Active
          </span>
        </div>
      </div>
      
      <div class="absolute bottom-4 right-4 flex space-x-2">
        <button
          @click="toggleVideo"
          class="p-3 bg-gray-700/80 backdrop-blur-sm rounded-full text-white hover:bg-gray-600 transition-colors"
        >
          <svg v-if="!isActive" class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" />
          </svg>
          <svg v-else class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 10a1 1 0 011-1h4a1 1 0 011 1v4a1 1 0 01-1 1h-4a1 1 0 01-1-1v-4z" />
          </svg>
        </button>
        
        <button
          v-if="isActive"
          @click="captureFrame"
          class="p-3 bg-purple-600/80 backdrop-blur-sm rounded-full text-white hover:bg-purple-700 transition-colors"
        >
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 9a2 2 0 012-2h.93a2 2 0 001.664-.89l.812-1.22A2 2 0 0110.07 4h3.86a2 2 0 011.664.89l.812 1.22A2 2 0 0018.07 7H19a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V9z" />
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 13a3 3 0 11-6 0 3 3 0 016 0z" />
          </svg>
        </button>
      </div>
    </div>
    
    <div class="mt-4 flex items-center justify-between">
      <p class="text-sm" :class="colors.textSecondary">
        {{ statusText }}
      </p>
      <div class="flex items-center space-x-2">
        <span class="text-xs" :class="colors.textMuted">Frame rate:</span>
        <select 
          v-model="frameRate" 
          @change="updateFrameRate"
          class="text-xs rounded px-2 py-1 border" :class="[colors.surface, colors.text, colors.border]"
        >
          <option value="100">10 FPS</option>
          <option value="200">5 FPS</option>
          <option value="500">2 FPS</option>
          <option value="1000">1 FPS</option>
        </select>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onUnmounted } from 'vue'
import { useTheme } from '../composables/useTheme'
import ProductDetectionOverlay from './ProductDetectionOverlay.vue'

const emit = defineEmits(['video-frame'])

const props = defineProps({
  productDetectionMode: {
    type: Boolean,
    default: false
  },
  detectedProducts: {
    type: Array,
    default: () => []
  }
})

// Theme
const { colors } = useTheme()

const videoElement = ref(null)
const isActive = ref(false)
const activeSource = ref('')
const frameRate = ref(1000) // Default 1 FPS for efficiency

let mediaStream = null
let frameInterval = null

const statusText = computed(() => {
  if (!isActive.value) return 'Click Camera or Screen to start video input'
  const modeText = props.productDetectionMode ? 'for Product Detection' : 'to AI'
  return `Sending ${activeSource.value} frames ${modeText} every ${frameRate.value}ms`
})

const startVideo = async (source) => {
  try {
    // Stop any existing stream
    stopVideo()
    
    if (source === 'camera') {
      mediaStream = await navigator.mediaDevices.getUserMedia({
        video: {
          width: { ideal: 640 },
          height: { ideal: 480 },
          facingMode: 'user'
        }
      })
    } else if (source === 'screen') {
      mediaStream = await navigator.mediaDevices.getDisplayMedia({
        video: {
          width: { ideal: 1280 },
          height: { ideal: 720 }
        },
        audio: false
      })
    }
    
    if (videoElement.value && mediaStream) {
      videoElement.value.srcObject = mediaStream
      activeSource.value = source
      isActive.value = true
      
      // Start sending frames
      startFrameCapture()
    }
    
  } catch (error) {
    console.error(`${source} error:`, error)
    alert(`Failed to access ${source}: ${error.message}`)
  }
}

const toggleVideo = () => {
  if (isActive.value) {
    stopVideo()
  } else {
    // Default to camera
    startVideo('camera')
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
  
  isActive.value = false
  activeSource.value = ''
  
  // Stop sending frames
  if (frameInterval) {
    clearInterval(frameInterval)
    frameInterval = null
  }
}

const updateFrameRate = () => {
  if (isActive.value) {
    // Restart frame capture with new rate
    if (frameInterval) {
      clearInterval(frameInterval)
    }
    startFrameCapture()
  }
}

const startFrameCapture = () => {
  const canvas = document.createElement('canvas')
  const ctx = canvas.getContext('2d')
  
  frameInterval = setInterval(() => {
    if (videoElement.value && videoElement.value.readyState === 4) {
      canvas.width = videoElement.value.videoWidth
      canvas.height = videoElement.value.videoHeight
      ctx.drawImage(videoElement.value, 0, 0)
      
      // Convert to base64 JPEG with compression
      canvas.toBlob((blob) => {
        if (blob) {
          const reader = new FileReader()
          reader.onloadend = () => {
            emit('video-frame', {
              data: reader.result.split(',')[1], // Remove data:image/jpeg;base64,
              mimeType: 'image/jpeg'
            })
          }
          reader.readAsDataURL(blob)
        }
      }, 'image/jpeg', 0.6) // Lower quality for efficiency
    }
  }, parseInt(frameRate.value))
}

const captureFrame = () => {
  // Manually capture a single frame
  if (videoElement.value && videoElement.value.readyState === 4) {
    const canvas = document.createElement('canvas')
    const ctx = canvas.getContext('2d')
    
    canvas.width = videoElement.value.videoWidth
    canvas.height = videoElement.value.videoHeight
    ctx.drawImage(videoElement.value, 0, 0)
    
    canvas.toBlob((blob) => {
      if (blob) {
        const reader = new FileReader()
        reader.onloadend = () => {
          emit('video-frame', {
            data: reader.result.split(',')[1],
            mimeType: 'image/jpeg'
          })
        }
        reader.readAsDataURL(blob)
      }
    }, 'image/jpeg', 0.8)
  }
}

onUnmounted(() => {
  stopVideo()
})
</script>