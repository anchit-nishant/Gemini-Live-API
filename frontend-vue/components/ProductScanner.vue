<template>
  <div class="h-full bg-gradient-to-br" :class="colors.background">

    <!-- Mobile Layout: Full Screen Video or Start Screen -->
    <div class="md:hidden h-full">
      <!-- Mobile Video - Full Screen -->
      <div v-if="isVideoActive" class="relative h-full w-full bg-black">
        <video 
          ref="videoElement"
          class="w-full h-full object-cover"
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
        
        <!-- Mobile Controls - Bottom overlay -->
        <div class="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 to-transparent p-4">
          <div class="flex items-center justify-between">
            <div class="flex items-center space-x-3">
              <div class="flex items-center space-x-2">
                <div class="w-2 h-2 rounded-full" :class="isConnected ? 'bg-green-500' : 'bg-red-500'"></div>
                <span class="text-white text-sm font-medium">{{ detectedProducts.length }} found</span>
              </div>
              <div class="text-white text-xs">{{ frameRate }} FPS</div>
            </div>
            
            <div class="flex space-x-2">
              <button
                @click="showMobileSettings = !showMobileSettings"
                class="p-3 bg-white/20 backdrop-blur-sm rounded-full text-white hover:bg-white/30 transition-colors"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z" />
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
                </svg>
              </button>
              
              <button
                @click="stopVideo"
                class="p-3 bg-red-600/80 backdrop-blur-sm rounded-full text-white hover:bg-red-700 transition-colors"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 10a1 1 0 011-1h4a1 1 0 011 1v4a1 1 0 01-1 1h-4a1 1 0 01-1-1v-4z" />
                </svg>
              </button>
            </div>
          </div>
        </div>
      </div>
      
      <!-- Mobile Start Screen -->
      <div v-else class="flex flex-col items-center justify-center h-full space-y-8 p-4">
        <div class="text-center">
          <svg class="w-16 h-16 mx-auto mb-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1" d="M3 9a2 2 0 012-2h.93a2 2 0 001.664-.89l.812-1.22A2 2 0 0110.07 4h3.86a2 2 0 011.664.89l.812 1.22A2 2 0 0018.07 7H19a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V9z" />
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1" d="M15 13a3 3 0 11-6 0 3 3 0 016 0z" />
          </svg>
          <h2 class="text-xl font-bold mb-2" :class="colors.headerText">Ready to Scan</h2>
          <p class="text-sm" :class="colors.textSecondary">Point your camera at products</p>
        </div>
        
        <div class="flex flex-col space-y-3 w-full max-w-xs">
          <button
            @click="startBackCamera"
            class="flex items-center justify-center space-x-3 px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white rounded-lg font-medium transition-colors"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" />
            </svg>
            <span>Back Camera</span>
          </button>
          
          <button
            @click="startCamera"
            class="flex items-center justify-center space-x-3 px-6 py-3 bg-green-600 hover:bg-green-700 text-white rounded-lg font-medium transition-colors"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" />
            </svg>
            <span>Front Camera</span>
          </button>
        </div>
        
        <!-- Mobile Connection Control -->
        <div class="w-full max-w-xs">
          <div class="flex items-center justify-between p-3 backdrop-blur-sm rounded-lg border" :class="[colors.surface, colors.border]">
            <div class="flex items-center space-x-2">
              <div class="w-2 h-2 rounded-full" :class="isConnected ? 'bg-green-500' : 'bg-red-500'"></div>
              <span class="text-sm" :class="colors.text">{{ isConnected ? 'Connected' : 'Disconnected' }}</span>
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
      
      <!-- Mobile Settings Overlay -->
      <div 
        v-if="showMobileSettings"
        class="absolute inset-0 bg-black/90 backdrop-blur-sm z-50 flex items-end justify-center p-0"
        @click="showMobileSettings = false"
      >
        <div 
          class="rounded-t-2xl w-full max-h-[80vh] overflow-y-auto"
          :class="colors.surface"
          @click.stop
        >
          <!-- Handle bar -->
          <div class="flex justify-center p-2">
            <div class="w-10 h-1 bg-gray-300 rounded-full"></div>
          </div>
          
          <div class="p-6 space-y-6">
            <div class="flex justify-between items-center">
              <h3 class="text-xl font-bold" :class="colors.headerText">Scanner Settings</h3>
              <button @click="showMobileSettings = false" class="p-1" :class="colors.textMuted">
                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
                </svg>
              </button>
            </div>
            
            <!-- Model Configuration -->
            <div class="space-y-4">
              <h4 class="text-lg font-semibold" :class="colors.headerText">Model Configuration</h4>
              
              <div>
                <label class="block text-sm font-medium mb-2" :class="colors.text">AI Model</label>
                <select 
                  :value="selectedModel"
                  @change="emit('update:model', $event.target.value)"
                  :disabled="isConnected"
                  class="w-full px-4 py-3 border rounded-xl focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200 text-base"
                  :class="[colors.surface, colors.border, colors.text, isConnected ? 'opacity-50 cursor-not-allowed' : '']"
                >
                  <option value="">Select AI model...</option>
                  <option v-for="(model, key) in models" :key="key" :value="key">
                    {{ model.displayName || key }}
                  </option>
                </select>
              </div>
              
              <div>
                <label class="block text-sm font-medium mb-2" :class="colors.text">Active Model</label>
                <div class="px-4 py-3 border rounded-xl" :class="[colors.surface, colors.border, colors.text]">
                  {{ actualModel || 'Not connected' }}
                </div>
              </div>
            </div>
            
            <!-- Detection Settings -->
            <div class="space-y-4">
              <h4 class="text-lg font-semibold" :class="colors.headerText">Detection Settings</h4>
              
              <div>
                <label class="block text-sm font-medium mb-2" :class="colors.text">Detection Speed</label>
                <select 
                  v-model="detectionInterval" 
                  @change="updateDetectionRate"
                  class="w-full px-4 py-3 border rounded-xl focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200 text-base"
                  :class="[colors.surface, colors.border, colors.text]"
                >
                  <option value="1000">⚡ Fast (1s)</option>
                  <option value="2000">⚖️ Normal (2s)</option>
                  <option value="3000">🐌 Slow (3s)</option>
                  <option value="5000">🛌 Very Slow (5s)</option>
                </select>
              </div>
              
              <div class="flex items-center justify-between p-4 rounded-xl" :class="colors.surfaceHover">
                <div>
                  <span class="text-sm font-medium" :class="colors.text">Show Discount Offers</span>
                  <p class="text-xs" :class="colors.textSecondary">Display offers when products are detected</p>
                </div>
                <label class="relative inline-flex items-center cursor-pointer">
                  <input v-model="showOffers" type="checkbox" class="sr-only peer">
                  <div class="w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-blue-300 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-blue-600"></div>
                </label>
              </div>
            </div>
            
            <!-- Statistics -->
            <div class="space-y-4">
              <h4 class="text-lg font-semibold" :class="colors.headerText">Statistics</h4>
              <div class="grid grid-cols-2 gap-3">
                <div class="p-3 rounded-xl border" :class="[colors.surface, colors.border]">
                  <div class="text-lg font-bold text-green-600">{{ detectedProducts.length }}</div>
                  <div class="text-xs text-green-500">Products Found</div>
                </div>
                <div class="p-3 rounded-xl border" :class="[colors.surface, colors.border]">
                  <div class="text-lg font-bold text-blue-600">{{ frameRate }}s</div>
                  <div class="text-xs text-blue-500">Detection Rate</div>
                </div>
                <div class="p-3 rounded-xl border" :class="[colors.surface, colors.border]">
                  <div class="text-lg font-bold text-purple-600">{{ processingTime }}ms</div>
                  <div class="text-xs text-purple-500">Processing Time</div>
                </div>
                <div class="p-3 rounded-xl border" :class="[colors.surface, colors.border]">
                  <div class="text-lg font-bold" :class="isVideoActive ? 'text-orange-600' : colors.textMuted">
                    {{ isVideoActive ? 'Active' : 'Inactive' }}
                  </div>
                  <div class="text-xs" :class="isVideoActive ? 'text-orange-500' : colors.textMuted">Camera Status</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Desktop Layout -->
    <div class="hidden md:flex h-full">
      <!-- Main Scanner Area -->
      <div class="flex-1 flex flex-col items-center justify-center relative">
        <!-- Desktop Start Screen -->
        <div v-if="!isVideoActive" class="flex flex-col items-center justify-center space-y-8 p-8">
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

        <!-- Desktop Video Area -->
        <div v-else class="w-full h-full relative bg-black flex items-center justify-center">
          <div class="relative max-w-full max-h-full">
            <video 
              ref="desktopVideoElement"
              class="max-w-full max-h-full object-contain"
              autoplay
              muted
              playsinline
              @loadedmetadata="onVideoLoaded"
            ></video>
            
            <!-- Product Detection Overlays - positioned relative to video element -->
            <ProductDetectionOverlay 
              :detected-products="detectedProducts"
              :video-width="desktopVideoElement?.videoWidth || 1280"
              :video-height="desktopVideoElement?.videoHeight || 720"
            />
          </div>
          
          <!-- Desktop Controls - Top overlay -->
          <div class="absolute top-4 left-4 right-4 flex justify-between items-center">
            <div class="flex items-center space-x-4 bg-black/50 backdrop-blur-sm rounded-lg px-4 py-2">
              <div class="flex items-center space-x-2">
                <div class="w-2 h-2 rounded-full" :class="isConnected ? 'bg-green-500' : 'bg-red-500'"></div>
                <span class="text-white text-sm font-medium">{{ detectedProducts.length }} found</span>
              </div>
              <div class="text-white text-xs">{{ frameRate }} FPS</div>
            </div>
            
            <button
              @click="stopVideo"
              class="p-3 bg-red-600/80 backdrop-blur-sm rounded-full text-white hover:bg-red-700 transition-colors"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 10a1 1 0 011-1h4a1 1 0 011 1v4a1 1 0 01-1 1h-4a1 1 0 01-1-1v-4z" />
              </svg>
            </button>
          </div>
        </div>
      </div>

      <!-- Right Sidebar - Dashboard -->
      <div class="w-80 backdrop-blur-sm border-l" :class="[colors.surface, colors.border]">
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
              <span class="font-bold" :class="colors.text">{{ detectedProducts.length }}</span>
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
          <button 
            @click="showTargetProducts = !showTargetProducts"
            class="flex items-center justify-between w-full text-lg font-semibold mb-4" 
            :class="colors.headerText"
          >
            <span>Target Products</span>
            <svg 
              class="w-5 h-5 transition-transform" 
              :class="showTargetProducts ? 'rotate-180' : ''"
              fill="none" stroke="currentColor" viewBox="0 0 24 24"
            >
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
            </svg>
          </button>
          
          <div v-show="showTargetProducts" class="space-y-2 max-h-40 overflow-y-auto">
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
              <label class="block text-sm font-medium mb-2" :class="colors.text">Detection Log</label>
              <div class="px-3 py-2 border rounded-lg text-xs h-40 overflow-y-auto" :class="[colors.surface, colors.border, colors.text]">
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
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick, watch } from 'vue'
import { useTheme } from '../composables/useTheme'
import ProductDetectionOverlay from './ProductDetectionOverlay.vue'

const emit = defineEmits(['video-frame', 'connect-scanner', 'disconnect-scanner', 'update:model', 'update:detection-interval'])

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
const desktopVideoElement = ref(null)
const isVideoActive = ref(false)
const activeSource = ref('')
const showMobileSettings = ref(false)
const showTargetProducts = ref(false)

// Get current video element based on screen size
const getCurrentVideoElement = () => {
  return window.innerWidth >= 768 ? desktopVideoElement.value : videoElement.value
}

// Detection settings
const confidenceThreshold = ref('60')
const showOffers = ref(true)
const detectionInterval = ref(1000)

// Statistics
const frameRate = ref(5)
const processingTime = ref(0)
const lastResponse = ref('Never')

// Target products
const targetProducts = ref([
  { key: 'iphone', name: 'iPhone', enabled: true, color: 'bg-blue-500' },
  { key: 'hajmola', name: 'Hajmola', enabled: true, color: 'bg-yellow-500' },
  { key: 'fitbit', name: 'Fitbit Watch', enabled: true, color: 'bg-green-500' },
  { key: 'macbook', name: 'MacBook', enabled: true, color: 'bg-gray-500' },
  { key: 'ipad', name: 'iPad', enabled: true, color: 'bg-purple-500' },
  { key: 'airpods', name: 'AirPods', enabled: true, color: 'bg-white-500' },
  { key: 'logitech mouse', name: 'Logitech Mouse', enabled: true, color: 'bg-red-500' }
])

// Media stream
let mediaStream = null
let frameInterval = null

// Video loaded handler
const onVideoLoaded = () => {
  console.log('Video metadata loaded, dimensions:', videoElement.value.videoWidth, 'x', videoElement.value.videoHeight)
  startFrameCapture()
}

const startBackCamera = async () => {
  try {
    console.log('Starting back camera...')
    stopVideo()
    
    // Request back camera access for mobile product scanning
    mediaStream = await navigator.mediaDevices.getUserMedia({
      video: {
        width: { ideal: 1280, min: 640 },
        height: { ideal: 720, min: 480 },
        facingMode: 'environment' // Use back camera for product scanning
      }
    })
    
    console.log('Back camera stream obtained:', mediaStream)
    console.log('Video element exists:', !!videoElement.value)
    
    // Set video source first
    activeSource.value = 'back-camera'
    isVideoActive.value = true
    
    // Wait for DOM to update
    await nextTick()
    await nextTick() // Double tick to ensure video element is rendered
    
    // Set stream on both mobile and desktop video elements
    const setVideoStream = (element, label) => {
      if (element && mediaStream) {
        element.srcObject = mediaStream
        console.log(`${label} video element configured`)
        
        // Add error handler
        element.onerror = (e) => {
          console.error(`${label} video element error:`, e)
        }
        
        // Add play handler
        element.onplay = () => {
          console.log(`${label} back camera started playing`)
        }
      }
    }
    
    setVideoStream(videoElement.value, 'Mobile')
    setVideoStream(desktopVideoElement.value, 'Desktop')
    
    if (!videoElement.value && !desktopVideoElement.value) {
      console.error('No video elements available after nextTick')
    }
    
  } catch (error) {
    console.error('Back camera error:', error)
    alert(`Failed to access back camera: ${error.message}\\n\\nPlease ensure:\\n1. Camera permissions are granted\\n2. Camera is not being used by another application\\n3. You're using HTTPS or localhost`)
  }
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
    
    // Set video source first
    activeSource.value = 'camera'
    isVideoActive.value = true
    
    // Wait for DOM to update
    await nextTick()
    await nextTick() // Double tick to ensure video element is rendered
    
    // Set stream on both mobile and desktop video elements
    const setVideoStream = (element, label) => {
      if (element && mediaStream) {
        element.srcObject = mediaStream
        console.log(`${label} video element configured`)
        
        // Add error handler
        element.onerror = (e) => {
          console.error(`${label} video element error:`, e)
        }
        
        // Add play handler
        element.onplay = () => {
          console.log(`${label} camera started playing`)
        }
      }
    }
    
    setVideoStream(videoElement.value, 'Mobile')
    setVideoStream(desktopVideoElement.value, 'Desktop')
    
    if (!videoElement.value && !desktopVideoElement.value) {
      console.error('No video elements available after nextTick')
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
    
    // Set video source first
    activeSource.value = 'screen'
    isVideoActive.value = true
    
    // Wait for DOM to update
    await nextTick()
    await nextTick() // Double tick to ensure video element is rendered
    
    // Set stream on both mobile and desktop video elements
    const setVideoStream = (element, label) => {
      if (element && mediaStream) {
        element.srcObject = mediaStream
        console.log(`${label} screen share configured`)
      }
    }
    
    setVideoStream(videoElement.value, 'Mobile')
    setVideoStream(desktopVideoElement.value, 'Desktop')
    
    if (!videoElement.value && !desktopVideoElement.value) {
      console.error('No video elements available for screen share after nextTick')
    }
    
    // Handle screen share ending
    if (mediaStream) {
      mediaStream.getVideoTracks()[0].onended = () => {
        console.log('Screen share ended by user')
        stopVideo()
      }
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
  
  // Clear both video elements
  if (videoElement.value) {
    videoElement.value.srcObject = null
  }
  if (desktopVideoElement.value) {
    desktopVideoElement.value.srcObject = null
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
    const currentVideo = getCurrentVideoElement()
    if (currentVideo && currentVideo.readyState === 4) {
      const startTime = Date.now()
      
      canvas.width = currentVideo.videoWidth
      canvas.height = currentVideo.videoHeight
      ctx.drawImage(currentVideo, 0, 0)
      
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
      console.log('Video not ready, readyState:', currentVideo?.readyState)
    }
  }, parseInt(detectionInterval.value))
}

const updateDetectionRate = () => {
  frameRate.value = Math.round(1000 / parseInt(detectionInterval.value))
  
  // Emit detection interval change to parent for live detection
  emit('update:detection-interval', parseInt(detectionInterval.value))
  
  if (isVideoActive.value) {
    if (frameInterval) {
      clearInterval(frameInterval)
    }
    startFrameCapture()
  }
}

onMounted(() => {
  // Update frame rate display
  frameRate.value = Math.round(1000 / parseInt(detectionInterval.value))
})

onUnmounted(() => {
  stopVideo()
})
</script>