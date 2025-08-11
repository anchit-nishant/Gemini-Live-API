<template>
  <div class="backdrop-blur-sm rounded-xl p-6 border" :class="[colors.surface, colors.border]">
    <h3 class="text-lg font-medium mb-4" :class="colors.headerText">Audio Status</h3>
    
    <div class="relative h-32 rounded-lg overflow-hidden" :class="colors.surfaceHover">
      <!-- Waveform visualization -->
      <div class="absolute inset-0 flex items-center justify-center">
        <div class="flex space-x-1 h-full items-center">
          <div 
            v-for="i in 20" 
            :key="i"
            class="w-2 bg-gradient-to-t from-purple-600 to-blue-500 rounded-full transition-all duration-150"
            :style="{
              height: getBarHeight(i) + '%',
              opacity: isActive ? 1 : 0.3
            }"
          ></div>
        </div>
      </div>
      
    </div>
    
    <!-- Audio level indicator -->
    <div class="mt-4">
      <div class="flex items-center justify-between text-sm mb-1" :class="colors.textSecondary">
        <span>Audio Level</span>
        <span>{{ Math.round(audioLevel * 100) }}%</span>
      </div>
      <div class="h-2 rounded-full overflow-hidden" :class="colors.surfaceHover">
        <div 
          class="h-full bg-gradient-to-r from-blue-500 to-purple-600 transition-all duration-150"
          :style="{ width: (audioLevel * 100) + '%' }"
        ></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useTheme } from '../composables/useTheme'

const props = defineProps({
  isRecording: Boolean,
  isPlaying: Boolean,
  audioLevel: Number
})

// Theme
const { colors } = useTheme()

const isActive = computed(() => props.isRecording || props.isPlaying)

// Generate random bar heights for visualization
const barHeights = ref(Array(20).fill(0).map(() => Math.random()))

// Update bar heights periodically when active
let animationInterval = null

const getBarHeight = (index) => {
  if (!isActive.value) return 20
  
  // Create wave effect based on audio level
  const baseHeight = 20
  const maxHeight = 80
  const wave = Math.sin((Date.now() / 200) + (index * 0.5)) * 0.5 + 0.5
  const level = props.audioLevel || 0.2
  
  return baseHeight + (wave * level * (maxHeight - baseHeight))
}

// Update visualization
setInterval(() => {
  if (isActive.value) {
    barHeights.value = barHeights.value.map(() => Math.random())
  }
}, 100)
</script>