<template>
  <div class="backdrop-blur-sm rounded-xl p-6 border" :class="[colors.surface, colors.border]">
    <h3 class="text-lg font-medium mb-4" :class="colors.headerText">Configuration</h3>
    
    <!-- Model Selection -->
    <div class="mb-4">
      <label class="block text-sm font-medium mb-2" :class="colors.textSecondary">AI Model</label>
      <div class="relative">
        <button
          @click="showModels = !showModels"
          :disabled="isConnected"
          class="w-full px-4 py-3 text-left backdrop-blur-sm border rounded-lg focus:ring-2 focus:border-transparent disabled:opacity-50 transition-all duration-200 hover:shadow-lg"
          :class="[
            colors.surface, colors.border, colors.text, colors.ring,
            isConnected ? 'cursor-not-allowed' : 'cursor-pointer hover:' + colors.surfaceHover.replace('bg-', 'bg-')
          ]"
        >
          <div class="flex items-center justify-between">
            <div class="flex items-center space-x-3">
              <div class="w-2 h-2 rounded-full bg-gradient-to-r" :class="colors.primary"></div>
              <div>
                <span class="font-medium">{{ models[selectedModel]?.name || 'Select Model' }}</span>
                <div v-if="isConnected && actualModel && actualModel !== selectedModel" class="text-xs opacity-75 text-blue-400">
                  Actually using: {{ models[actualModel]?.name }}
                </div>
              </div>
            </div>
            <svg 
              class="w-4 h-4 transition-transform duration-200" 
              :class="[colors.textMuted, { 'rotate-180': showModels }]"
              fill="none" stroke="currentColor" viewBox="0 0 24 24"
            >
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
            </svg>
          </div>
        </button>
        
        <!-- Model Dropdown -->
        <div 
          v-show="showModels"
          class="absolute top-full left-0 right-0 mt-2 rounded-lg border backdrop-blur-sm shadow-xl z-50 overflow-hidden"
          :class="[colors.surface, colors.border]"
        >
          <div class="max-h-60 overflow-y-auto">
            <button
              v-for="(model, key) in models"
              :key="key"
              @click="selectModel(key)"
              class="w-full px-4 py-3 text-left transition-colors hover:shadow-sm"
              :class="[
                selectedModel === key ? 'bg-gradient-to-r ' + colors.primary + ' text-white' : colors.text + ' hover:' + colors.surfaceHover.replace('bg-', 'bg-')
              ]"
            >
              <div class="flex items-center space-x-3">
                <div class="w-2 h-2 rounded-full" :class="selectedModel === key ? 'bg-white' : 'bg-gradient-to-r ' + colors.primary"></div>
                <div>
                  <div class="font-medium">{{ model.name }}</div>
                  <div class="text-xs opacity-75">{{ model.supports_video ? 'Video + Audio' : 'Audio Only' }}</div>
                </div>
              </div>
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Voice Selection -->
    <div class="mb-4">
      <label class="block text-sm font-medium mb-2" :class="colors.textSecondary">Voice</label>
      <div class="relative">
        <button
          @click="showVoices = !showVoices"
          :disabled="isConnected"
          class="w-full px-4 py-3 text-left backdrop-blur-sm border rounded-lg focus:ring-2 focus:border-transparent disabled:opacity-50 transition-all duration-200 hover:shadow-lg"
          :class="[
            colors.surface, colors.border, colors.text, colors.ring,
            isConnected ? 'cursor-not-allowed' : 'cursor-pointer hover:' + colors.surfaceHover.replace('bg-', 'bg-')
          ]"
        >
          <div class="flex items-center justify-between">
            <div class="flex items-center space-x-3">
              <svg class="w-4 h-4" :class="colors.textSecondary" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11a7 7 0 01-7 7m0 0a7 7 0 01-7-7m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z" />
              </svg>
              <span class="font-medium">{{ voices[selectedVoice] || 'Select Voice' }}</span>
            </div>
            <svg 
              class="w-4 h-4 transition-transform duration-200" 
              :class="[colors.textMuted, { 'rotate-180': showVoices }]"
              fill="none" stroke="currentColor" viewBox="0 0 24 24"
            >
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
            </svg>
          </div>
        </button>
        
        <!-- Voice Dropdown -->
        <div 
          v-show="showVoices"
          class="absolute top-full left-0 right-0 mt-2 rounded-lg border backdrop-blur-sm shadow-xl z-50 overflow-hidden"
          :class="[colors.surface, colors.border]"
        >
          <div class="max-h-60 overflow-y-auto">
            <button
              v-for="(voice, key) in voices"
              :key="key"
              @click="selectVoice(key)"
              class="w-full px-4 py-3 text-left transition-colors hover:shadow-sm"
              :class="[
                selectedVoice === key ? 'bg-gradient-to-r ' + colors.primary + ' text-white' : colors.text + ' hover:' + colors.surfaceHover.replace('bg-', 'bg-')
              ]"
            >
              <div class="flex items-center space-x-3">
                <svg class="w-4 h-4" :class="selectedVoice === key ? 'text-white' : colors.textSecondary" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11a7 7 0 01-7 7m0 0a7 7 0 01-7-7m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z" />
                </svg>
                <div>
                  <div class="font-medium">{{ voice }}</div>
                  <div class="text-xs opacity-75">{{ getVoiceDescription(key) }}</div>
                </div>
              </div>
            </button>
          </div>
        </div>
      </div>
    </div>


    <!-- Features Grid -->
    <div class="mb-6">
      <button 
        @click="showFeatures = !showFeatures"
        class="flex items-center justify-between w-full text-left mb-3 transition-colors"
        :class="`hover:${colors.text.replace('text-', 'text-')}`"
      >
        <h4 class="text-sm font-medium" :class="colors.textSecondary">Features</h4>
        <svg 
          class="w-4 h-4 transition-transform duration-200"
          :class="[colors.textMuted, { 'rotate-180': showFeatures }]"
          fill="none" stroke="currentColor" viewBox="0 0 24 24"
        >
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
        </svg>
      </button>
      <div v-show="showFeatures" :class="showAudioFeatures ? 'grid grid-cols-1 sm:grid-cols-2 gap-3' : 'space-y-3'">
        <!-- Audio Features - Only show in audio mode -->
        <div v-if="showAudioFeatures" class="space-y-3">
          <label class="flex items-center space-x-3 cursor-pointer p-2 rounded-lg transition-colors" :class="`hover:${colors.surfaceHover.replace('bg-', 'bg-')}`">
            <input 
              type="checkbox"
              :checked="features.enableVAD"
              @change="updateFeature('enableVAD', $event.target.checked)"
              :disabled="isConnected"
:class="['w-4', 'h-4', 'text-purple-600', 'rounded', 'focus:ring-purple-500', colors.surface, colors.border]"
            >
            <div class="flex-1">
              <span class="text-sm block" :class="colors.text">Voice Detection</span>
              <span class="text-xs" :class="colors.textMuted">Auto-detect speech</span>
            </div>
          </label>

          <label class="flex items-center space-x-3 cursor-pointer p-2 rounded-lg transition-colors" :class="`hover:${colors.surfaceHover.replace('bg-', 'bg-')}`">
            <input 
              type="checkbox"
              :checked="features.enableInterruption"
              @change="updateFeature('enableInterruption', $event.target.checked)"
              :disabled="isConnected"
:class="['w-4', 'h-4', 'text-purple-600', 'rounded', 'focus:ring-purple-500', colors.surface, colors.border]"
            >
            <div class="flex-1">
              <span class="text-sm block" :class="colors.text">Interruptions</span>
              <span class="text-xs" :class="colors.textMuted">Cut off AI speech</span>
            </div>
          </label>
        </div>

        <!-- Transcription Features -->
        <div class="space-y-3">
          <label class="flex items-center space-x-3 cursor-pointer p-2 rounded-lg transition-colors" :class="`hover:${colors.surfaceHover.replace('bg-', 'bg-')}`">
            <input 
              type="checkbox"
              :checked="features.inputTranscription"
              @change="updateFeature('inputTranscription', $event.target.checked)"
              :disabled="isConnected"
:class="['w-4', 'h-4', 'text-purple-600', 'rounded', 'focus:ring-purple-500', colors.surface, colors.border]"
            >
            <div class="flex-1">
              <span class="text-sm block" :class="colors.text">Your Speech</span>
              <span class="text-xs" :class="colors.textMuted">Show what you say</span>
            </div>
          </label>

          <label v-if="showAudioFeatures" class="flex items-center space-x-3 cursor-pointer p-2 rounded-lg transition-colors" :class="`hover:${colors.surfaceHover.replace('bg-', 'bg-')}`">
            <input 
              type="checkbox"
              :checked="features.outputTranscription"
              @change="updateFeature('outputTranscription', $event.target.checked)"
              :disabled="isConnected"
:class="['w-4', 'h-4', 'text-purple-600', 'rounded', 'focus:ring-purple-500', colors.surface, colors.border]"
            >
            <div class="flex-1">
              <span class="text-sm block" :class="colors.text">AI Speech</span>
              <span class="text-xs" :class="colors.textMuted">Show AI responses</span>
            </div>
          </label>
        </div>
      </div>

      <!-- Video Toggle - Full Width -->
      <label class="flex items-center space-x-3 cursor-pointer p-2 rounded-lg transition-colors mt-3" :class="`hover:${colors.surfaceHover.replace('bg-', 'bg-')}`">
        <input 
          type="checkbox"
          :checked="features.enableVideo"
          @change="updateFeature('enableVideo', $event.target.checked)"
          :disabled="isConnected"
          :class="['w-4', 'h-4', 'text-purple-600', 'rounded', 'focus:ring-purple-500', colors.surface, colors.border]"
        >
        <div class="flex-1">
          <span class="text-sm block" :class="colors.text">Enable Video</span>
          <span class="text-xs" :class="colors.textMuted">Share camera or screen</span>
        </div>
      </label>
    </div>

    <!-- Output Mode -->
    <div class="mb-6">
      <h4 class="text-sm font-medium mb-3" :class="colors.textSecondary">Output Mode</h4>
      <div class="grid grid-cols-2 gap-2">
        <label class="flex items-center justify-center p-3 rounded-lg cursor-pointer transition-colors"
               :class="[
                 features.outputMode === 'audio' ? 'bg-purple-600/20 border border-purple-500' : `${colors.surfaceHover} hover:${colors.surface.replace('bg-', 'bg-')}`
               ]">
          <input 
            type="radio"
            name="outputMode"
            value="audio"
            :checked="features.outputMode === 'audio'"
            @change="updateFeature('outputMode', 'audio')"
            :disabled="isConnected"
            class="sr-only"
          >
          <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.536 8.464a5 5 0 010 7.072m2.828-9.9a9 9 0 010 12.728M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" />
          </svg>
          <span class="text-sm" :class="colors.text">Audio</span>
        </label>
        
        <label class="flex items-center justify-center p-3 rounded-lg cursor-pointer transition-colors"
               :class="[
                 features.outputMode === 'text' ? 'bg-purple-600/20 border border-purple-500' : `${colors.surfaceHover} hover:${colors.surface.replace('bg-', 'bg-')}`
               ]">
          <input 
            type="radio"
            name="outputMode"
            value="text"
            :checked="features.outputMode === 'text'"
            @change="updateFeature('outputMode', 'text')"
            :disabled="isConnected"
            class="sr-only"
          >
          <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 8h10M7 12h4m1 8l-4-4H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-3l-4 4z" />
          </svg>
          <span class="text-sm" :class="colors.text">Text</span>
        </label>
      </div>
    </div>

    <!-- Connect Button -->
    <button
      @click="isConnected ? $emit('disconnect') : $emit('connect')"
      :disabled="isConnecting"
      class="w-full py-3 px-4 rounded-lg font-medium transition-all duration-200 transform hover:scale-[1.02] active:scale-[0.98]"
      :class="{
        'bg-gradient-to-r from-purple-600 to-blue-600 text-white hover:from-purple-700 hover:to-blue-700': !isConnected && !isConnecting,
        'bg-red-600 text-white hover:bg-red-700': isConnected,
        'bg-gray-600 text-gray-300 cursor-wait': isConnecting
      }"
    >
      <span v-if="isConnecting" class="flex items-center justify-center">
        <svg class="animate-spin -ml-1 mr-3 h-5 w-5 text-white" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
        </svg>
        Connecting...
      </span>
      <span v-else-if="isConnected">
        Disconnect
      </span>
      <span v-else>
        Connect to AI
      </span>
    </button>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useTheme } from '../composables/useTheme'

// Theme composable
const { currentTheme, availableThemes, setTheme, colors } = useTheme()

// Component state
const showFeatures = ref(false)
const showModels = ref(false)
const showVoices = ref(false)

const props = defineProps({
  models: Object,
  voices: Object,
  selectedModel: String,
  actualModel: String, // The model actually being used (after auto-switching)
  selectedVoice: String,
  features: Object,
  showAudioFeatures: Boolean, // Whether to show audio-related features
  isConnected: Boolean,
  isConnecting: Boolean
})

const emit = defineEmits(['update:model', 'update:voice', 'update:features', 'connect', 'disconnect'])

const updateFeature = (key, value) => {
  emit('update:features', {
    ...props.features,
    [key]: value
  })
}

// Dropdown selection functions
const selectModel = (modelKey) => {
  emit('update:model', modelKey)
  showModels.value = false
}

const selectVoice = (voiceKey) => {
  emit('update:voice', voiceKey)
  showVoices.value = false
}

// Voice descriptions for better UX
const getVoiceDescription = (voiceKey) => {
  const descriptions = {
    'Puck': 'Playful & energetic',
    'Charon': 'Deep & authoritative', 
    'Kore': 'Warm & friendly',
    'Fenrir': 'Strong & confident',
    'Aoede': 'Melodic & expressive'
  }
  return descriptions[voiceKey] || 'AI voice'
}
</script>