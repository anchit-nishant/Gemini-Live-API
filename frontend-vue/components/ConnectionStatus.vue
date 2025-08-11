<template>
  <div class="flex items-center space-x-2">
    <div class="relative">
      <div 
        class="w-3 h-3 rounded-full transition-all duration-300"
        :class="{
          'bg-green-500': status === 'connected',
          'bg-yellow-500': status === 'connecting',
          'bg-red-500': status === 'disconnected'
        }"
      ></div>
      <div 
        v-if="status === 'connected'"
        class="absolute inset-0 w-3 h-3 rounded-full bg-green-500 animate-ping"
      ></div>
    </div>
    <span class="text-sm font-medium text-gray-300">
      {{ statusText }}
    </span>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  status: String,
  isConnected: Boolean
})

const statusText = computed(() => {
  switch (props.status) {
    case 'connected':
      return 'Connected'
    case 'connecting':
      return 'Connecting...'
    default:
      return 'Disconnected'
  }
})
</script>