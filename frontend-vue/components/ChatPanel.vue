<template>
  <div class="backdrop-blur-sm rounded-xl border flex flex-col h-[calc(100vh-200px)] sm:h-[calc(100vh-280px)] min-h-[400px] sm:min-h-[500px]" :class="[colors.surface, colors.border]">
    <!-- Header -->
    <div class="p-3 sm:p-4 border-b" :class="colors.border">
      <h2 class="text-lg sm:text-xl font-semibold" :class="colors.headerText">Conversation</h2>
    </div>

    <!-- Messages -->
    <div class="flex-1 overflow-y-auto p-3 sm:p-4 space-y-2 sm:space-y-3" ref="messagesContainer">
      <div 
        v-for="msg in messages" 
        :key="msg.id"
        class="message-item"
        :class="{
          'message-user': msg.type === 'user',
          'message-assistant': msg.type === 'assistant',
          'message-system': msg.type === 'system',
          'message-error': msg.type === 'error'
        }"
      >
        <div class="message-bubble" :class="getMessageBubbleClass(msg.type)">
          <span class="message-content">{{ msg.content }}</span>
          <span class="message-time">{{ formatTime(msg.timestamp) }}</span>
        </div>
      </div>

      <!-- Live Input Transcription (only show if different from last finalized message) -->
      <div v-if="showLiveInputTranscription" class="message-item message-user">
        <div class="message-bubble" :class="getMessageBubbleClass('user') + ' opacity-75 border-dashed'">
          <span class="message-content">{{ inputTranscription }}</span>
          <span class="message-time">
            <div class="flex items-center space-x-1">
              <div class="w-2 h-2 bg-blue-500 rounded-full animate-pulse"></div>
              <span class="text-xs">Speaking...</span>
            </div>
          </span>
        </div>
      </div>

      <!-- Live Output Transcription (only show during active AI response) -->
      <div v-if="showLiveOutputTranscription" class="message-item message-assistant">
        <div class="message-bubble" :class="getMessageBubbleClass('assistant') + ' opacity-75 border-dashed'">
          <span class="message-content">{{ outputTranscription }}</span>
          <span class="message-time">
            <div class="flex items-center space-x-1">
              <div class="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
              <span class="text-xs">AI Speaking...</span>
            </div>
          </span>
        </div>
      </div>
      
      <div v-if="messages.length === 0" class="text-center py-12" :class="colors.textMuted">
        <svg class="w-12 h-12 mx-auto mb-4" :class="colors.textMuted" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
        </svg>
        <p>Start a conversation by connecting and speaking</p>
      </div>
    </div>

    <!-- Input Area -->
    <div class="p-3 sm:p-4 border-t" :class="colors.border">
      <div class="flex space-x-2">
        <input
          v-model="textInput"
          @keyup.enter="sendMessage"
          :disabled="!isConnected"
          placeholder="Type a message..."
          class="flex-1 px-4 py-2 border rounded-lg placeholder-gray-400 focus:ring-2 focus:border-transparent disabled:opacity-50"
          :class="[colors.surface, colors.border, colors.text, colors.ring]"
        >
        
        <button
          v-if="showAudioControls"
          @click="toggleMute"
          :disabled="!isConnected"
          :title="isMuted ? 'Unmute microphone' : 'Mute microphone'"
          class="p-2 rounded-lg transition-all duration-200"
          :class="{
            'bg-red-600 hover:bg-red-700 text-white': isMuted,
            'bg-gray-700 hover:bg-gray-600 text-white': !isMuted && isConnected,
            'bg-gray-700 text-gray-500 cursor-not-allowed': !isConnected
          }"
        >
          <svg v-if="!isMuted" class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11a7 7 0 01-7 7m0 0a7 7 0 01-7-7m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z" />
          </svg>
          <svg v-else class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" />
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2" />
          </svg>
        </button>
        
        <button
          @click="sendMessage"
          :disabled="!isConnected || !textInput.trim()"
          class="p-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
          </svg>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, nextTick, computed } from 'vue'
import { useTheme } from '../composables/useTheme'

const props = defineProps({
  messages: Array,
  inputTranscription: String,
  outputTranscription: String,
  isRecording: Boolean,
  isConnected: Boolean,
  isMuted: Boolean,
  showAudioControls: Boolean
})

const emit = defineEmits(['toggle-recording', 'toggle-mute', 'send-text'])

// Theme
const { colors } = useTheme()

const textInput = ref('')
const messagesContainer = ref(null)

// Computed properties to control live transcription display
const showLiveInputTranscription = computed(() => {
  if (!props.inputTranscription || !props.inputTranscription.trim()) return false
  
  // Don't show if the last user message has the same content
  const lastUserMsg = props.messages.filter(m => m.type === 'user').pop()
  if (lastUserMsg && lastUserMsg.content === props.inputTranscription.trim()) return false
  
  return true
})

const showLiveOutputTranscription = computed(() => {
  if (!props.outputTranscription || !props.outputTranscription.trim()) return false
  
  // Don't show if the last assistant message has the same content
  const lastAssistantMsg = props.messages.filter(m => m.type === 'assistant').pop()
  if (lastAssistantMsg && lastAssistantMsg.content.includes(props.outputTranscription.trim())) return false
  
  return true
})

// Format timestamp
const formatTime = (timestamp) => {
  const date = new Date(timestamp)
  return date.toLocaleTimeString('en-US', { 
    hour: '2-digit', 
    minute: '2-digit' 
  })
}

// Send message
const sendMessage = () => {
  if (textInput.value.trim() && props.isConnected) {
    emit('send-text', textInput.value.trim())
    textInput.value = ''
  }
}

// Toggle recording
const toggleRecording = () => {
  emit('toggle-recording')
}

// Toggle mute
const toggleMute = () => {
  emit('toggle-mute')
}

// Get message bubble styling based on type and theme
const getMessageBubbleClass = (type) => {
  switch (type) {
    case 'user':
      // User messages - subtle colored background with theme accent, not full gradient
      return `${colors.value.surfaceHover} ${colors.value.text} border-l-4 border-l-blue-500 shadow-sm backdrop-blur-sm`
    case 'assistant':
      // AI messages use contrasting surface with proper text color
      return `${colors.value.surface} ${colors.value.text} border ${colors.value.border} shadow-sm backdrop-blur-sm`
    case 'system':
      // System messages are subtle with muted styling
      return `${colors.value.surface} ${colors.value.textMuted} text-sm max-w-none opacity-75 border ${colors.value.border} italic`
    case 'error':
      // Error messages always red for visibility
      return 'bg-red-600/20 text-red-400 border border-red-600/50 text-sm max-w-none'
    default:
      return `${colors.value.surfaceHover} ${colors.value.text} border ${colors.value.border}`
  }
}

// Smooth auto-scroll function
const scrollToBottom = () => {
  nextTick(() => {
    if (messagesContainer.value) {
      messagesContainer.value.scrollTo({
        top: messagesContainer.value.scrollHeight,
        behavior: 'smooth'
      })
    }
  })
}

// Auto-scroll to bottom when messages change (including content updates during streaming)
watch(() => props.messages, () => {
  scrollToBottom()
}, { deep: true })

// Also watch for transcription updates to auto-scroll
watch(() => [props.inputTranscription, props.outputTranscription], () => {
  scrollToBottom()
})
</script>

<style scoped>
.message-item {
  @apply flex;
}

.message-user {
  @apply justify-end;
}

.message-assistant {
  @apply justify-start;
}

.message-system,
.message-error {
  @apply justify-center;
}

.message-bubble {
  @apply max-w-[70%] rounded-lg px-4 py-2 relative;
}

.message-time {
  @apply text-xs opacity-70 ml-2;
}
</style>