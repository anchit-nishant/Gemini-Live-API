<template>
  <div class="absolute inset-0 pointer-events-none">
    <!-- Product Detection Overlays -->
    <div 
      v-for="product in detectedProducts" 
      :key="product.id"
      class="absolute border-2 border-green-400 rounded-lg shadow-lg pointer-events-auto"
      :style="getBoundingBoxStyle(product.bounding_box)"
    >
      <!-- Bounding Box Label -->
      <div class="absolute -top-8 left-0 bg-green-400 text-black px-2 py-1 rounded text-xs font-medium">
        {{ product.object_name }}
      </div>
      
      <!-- Offer Panel -->
      <div 
        v-if="getProductOffer(product.object_name)"
        class="absolute top-2 right-2 bg-red-500 text-white p-3 rounded-lg shadow-xl max-w-xs z-10 animate-pulse"
        @click="showOfferDetails(product, getProductOffer(product.object_name))"
      >
        <div class="flex items-center space-x-2">
          <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M12.395 2.553a1 1 0 00-1.45-.385c-.345.23-.614.558-.822.88-.214.33-.403.713-.57 1.116-.334.804-.614 1.768-.84 2.734a31.365 31.365 0 00-.613 3.58 2.64 2.64 0 01-.945-1.067c-.328-.68-.398-1.534-.398-2.654A1 1 0 005.05 6.05 6.981 6.981 0 003 11a7 7 0 1011.95-4.95c-.592-.591-.98-.985-1.348-1.467-.363-.476-.724-1.063-1.207-2.03zM12.12 15.12A3 3 0 017 13s.879.5 2.5.5c0-1 .5-4 1.25-4.5.5 1 .786 1.293 1.371 1.879A2.99 2.99 0 0113 13a2.99 2.99 0 01-.879 2.121z" clip-rule="evenodd" />
          </svg>
          <span class="text-xs font-bold">{{ getProductOffer(product.object_name).discount }}% OFF</span>
        </div>
        <div class="text-xs mt-1">{{ getProductOffer(product.object_name).title }}</div>
        <div class="text-xs opacity-90">Click for details</div>
      </div>
    </div>

    <!-- Offer Details Modal -->
    <div 
      v-if="selectedOffer"
      class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 pointer-events-auto"
      @click="closeOfferDetails"
    >
      <div class="bg-white rounded-xl p-6 max-w-sm mx-4 shadow-2xl" @click.stop>
        <div class="flex justify-between items-start mb-4">
          <h3 class="text-lg font-bold text-gray-900">{{ selectedOffer.title }}</h3>
          <button @click="closeOfferDetails" class="text-gray-500 hover:text-gray-700">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>
        
        <div class="space-y-3">
          <div class="bg-red-100 text-red-800 px-3 py-2 rounded-lg text-center">
            <div class="text-2xl font-bold">{{ selectedOffer.discount }}% OFF</div>
            <div class="text-sm">Limited Time Offer</div>
          </div>
          
          <p class="text-gray-600">{{ selectedOffer.description }}</p>
          
          <div class="text-sm text-gray-500">
            <div>Original Price: <span class="line-through">${{ selectedOffer.originalPrice }}</span></div>
            <div class="text-lg font-bold text-green-600">Sale Price: ${{ selectedOffer.salePrice }}</div>
          </div>
          
          <div class="flex space-x-3 mt-4">
            <button class="flex-1 bg-blue-600 text-white py-2 px-4 rounded-lg hover:bg-blue-700 transition-colors">
              View Details
            </button>
            <button class="flex-1 bg-green-600 text-white py-2 px-4 rounded-lg hover:bg-green-700 transition-colors">
              Buy Now
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Detection Status -->
    <div class="absolute top-4 left-4 bg-black bg-opacity-70 text-white px-3 py-2 rounded-lg">
      <div class="flex items-center space-x-2">
        <div class="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
        <span class="text-sm">{{ detectedProducts.length }} product(s) detected</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'

const props = defineProps({
  detectedProducts: {
    type: Array,
    default: () => []
  },
  videoWidth: {
    type: Number,
    default: 640
  },
  videoHeight: {
    type: Number,
    default: 480
  }
})

const selectedOffer = ref(null)

// Sample product offers database - matches backend product_prompts.py
const productOffers = {
  'iphone': {
    title: 'iPhone 15 Pro',
    discount: 15,
    description: 'Get the latest iPhone with titanium design and advanced camera system.',
    originalPrice: 999,
    salePrice: 849,
    validUntil: '2024-12-31'
  },
  'fitbit': {
    title: 'Fitbit Charge 6',
    discount: 25,
    description: 'Advanced fitness tracker with built-in GPS and health monitoring.',
    originalPrice: 199,
    salePrice: 149,
    validUntil: '2024-12-31'
  },
  'apple watch': {
    title: 'Apple Watch Series 9',
    discount: 20,
    description: 'The most advanced Apple Watch with faster performance and new features.',
    originalPrice: 399,
    salePrice: 319,
    validUntil: '2024-12-31'
  },
  'samsung': {
    title: 'Samsung Galaxy S24',
    discount: 18,
    description: 'Premium Android phone with AI-powered camera and long-lasting battery.',
    originalPrice: 899,
    salePrice: 737,
    validUntil: '2024-12-31'
  },
  'macbook': {
    title: 'MacBook Air M3',
    discount: 12,
    description: 'Ultra-fast MacBook Air with M3 chip for incredible performance.',
    originalPrice: 1199,
    salePrice: 1055,
    validUntil: '2024-12-31'
  },
  'ipad': {
    title: 'iPad Pro 12.9"',
    discount: 22,
    description: 'Professional-grade iPad with M2 chip and stunning Liquid Retina display.',
    originalPrice: 1099,
    salePrice: 857,
    validUntil: '2024-12-31'
  },
  'airpods': {
    title: 'AirPods Pro (2nd Gen)',
    discount: 30,
    description: 'Active noise cancellation and spatial audio for immersive sound.',
    originalPrice: 249,
    salePrice: 174,
    validUntil: '2024-12-31'
  },
  'nintendo switch': {
    title: 'Nintendo Switch OLED',
    discount: 15,
    description: 'Enhanced gaming experience with vibrant OLED screen.',
    originalPrice: 349,
    salePrice: 297,
    validUntil: '2024-12-31'
  },
  'smartwatch': {
    title: 'Premium Smartwatch',
    discount: 20,
    description: 'Advanced smartwatch with health monitoring and notifications.',
    originalPrice: 299,
    salePrice: 239,
    validUntil: '2024-12-31'
  },
  'smartphone': {
    title: 'Latest Smartphone',
    discount: 15,
    description: 'Cutting-edge smartphone with advanced camera and features.',
    originalPrice: 699,
    salePrice: 594,
    validUntil: '2024-12-31'
  },
  'tablet': {
    title: 'High-Performance Tablet',
    discount: 18,
    description: 'Versatile tablet for work and entertainment.',
    originalPrice: 499,
    salePrice: 409,
    validUntil: '2024-12-31'
  },
  'laptop': {
    title: 'Ultra-Portable Laptop',
    discount: 12,
    description: 'Lightweight laptop with powerful performance.',
    originalPrice: 999,
    salePrice: 879,
    validUntil: '2024-12-31'
  }
}

const getBoundingBoxStyle = (boundingBox) => {
  if (!boundingBox || boundingBox.length !== 4) return {}
  
  // Handle different coordinate formats from the model
  // Based on logs: [363, 680, 936, 769] appears to be [left, top, right, bottom]
  const [coord1, coord2, coord3, coord4] = boundingBox
  
  // Try to detect coordinate format based on values
  let left, top, width, height
  
  // If values suggest [left, top, right, bottom] format (most common from vision models)
  if (coord1 < coord3 && coord2 < coord4) {
    left = (coord1 / 1000) * 100
    top = (coord2 / 1000) * 100
    width = ((coord3 - coord1) / 1000) * 100
    height = ((coord4 - coord2) / 1000) * 100
  } 
  // If values suggest [top, left, bottom, right] format (our expected format)
  else if (coord2 < coord4 && coord1 < coord3) {
    left = (coord2 / 1000) * 100
    top = (coord1 / 1000) * 100
    width = ((coord4 - coord2) / 1000) * 100
    height = ((coord3 - coord1) / 1000) * 100
  }
  // Fallback: assume [left, top, right, bottom]
  else {
    left = (coord1 / 1000) * 100
    top = (coord2 / 1000) * 100
    width = ((coord3 - coord1) / 1000) * 100
    height = ((coord4 - coord2) / 1000) * 100
  }
  
  return {
    left: `${Math.max(0, left)}%`,
    top: `${Math.max(0, top)}%`,
    width: `${Math.max(1, width)}%`,
    height: `${Math.max(1, height)}%`
  }
}

const getProductOffer = (productName) => {
  const normalizedName = productName.toLowerCase()
  
  // Check for various product keywords
  for (const [key, offer] of Object.entries(productOffers)) {
    if (normalizedName.includes(key) || key.includes(normalizedName)) {
      return offer
    }
  }
  
  return null
}

const showOfferDetails = (product, offer) => {
  selectedOffer.value = offer
}

const closeOfferDetails = () => {
  selectedOffer.value = null
}
</script>