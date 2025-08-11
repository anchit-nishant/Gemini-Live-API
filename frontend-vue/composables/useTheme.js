/**
 * Theme Management Composable
 * 
 * Provides a comprehensive theme system with multiple color schemes
 * for the Gemini Live Chat application.
 */

import { ref, computed, watch, readonly } from 'vue'

// Available themes with their color schemes (3 dark + 3 light)
export const themes = {
  // Dark Themes
  ocean: {
    name: 'Ocean Dark',
    colors: {
      primary: 'from-blue-500 to-purple-600',
      primaryHover: 'from-blue-600 to-purple-700',
      accent: 'bg-blue-600',
      accentHover: 'bg-blue-700',
      background: 'from-gray-900 via-blue-900 to-gray-900',
      surface: 'bg-gray-800/50',
      surfaceHover: 'bg-gray-700/50',
      border: 'border-gray-700',
      text: 'text-white',
      textSecondary: 'text-gray-400',
      textMuted: 'text-gray-500',
      ring: 'ring-blue-500',
      headerText: 'text-white',
      buttonText: 'text-white'
    }
  },
  forest: {
    name: 'Forest Dark',
    colors: {
      primary: 'from-green-500 to-emerald-600',
      primaryHover: 'from-green-600 to-emerald-700',
      accent: 'bg-green-600',
      accentHover: 'bg-green-700',
      background: 'from-gray-900 via-green-900 to-gray-900',
      surface: 'bg-gray-800/50',
      surfaceHover: 'bg-gray-700/50',
      border: 'border-gray-700',
      text: 'text-white',
      textSecondary: 'text-gray-400',
      textMuted: 'text-gray-500',
      ring: 'ring-green-500',
      headerText: 'text-white',
      buttonText: 'text-white'
    }
  },
  sunset: {
    name: 'Sunset Dark',
    colors: {
      primary: 'from-orange-500 to-red-600',
      primaryHover: 'from-orange-600 to-red-700',
      accent: 'bg-orange-600',
      accentHover: 'bg-orange-700',
      background: 'from-gray-900 via-orange-900 to-gray-900',
      surface: 'bg-gray-800/50',
      surfaceHover: 'bg-gray-700/50',
      border: 'border-gray-700',
      text: 'text-white',
      textSecondary: 'text-gray-400',
      textMuted: 'text-gray-500',
      ring: 'ring-orange-500',
      headerText: 'text-white',
      buttonText: 'text-white'
    }
  },
  // Light Themes
  sky: {
    name: 'Sky Light',
    colors: {
      primary: 'from-blue-500 to-indigo-600',
      primaryHover: 'from-blue-600 to-indigo-700',
      accent: 'bg-blue-600',
      accentHover: 'bg-blue-700',
      background: 'from-blue-50 via-indigo-50 to-blue-50',
      surface: 'bg-white/90',
      surfaceHover: 'bg-blue-50/80',
      border: 'border-blue-300',
      text: 'text-gray-900',
      textSecondary: 'text-gray-700',
      textMuted: 'text-gray-600',
      ring: 'ring-blue-500',
      headerText: 'text-gray-900',
      buttonText: 'text-white'
    }
  },
  mint: {
    name: 'Mint Light',
    colors: {
      primary: 'from-green-500 to-emerald-600',
      primaryHover: 'from-green-600 to-emerald-700',
      accent: 'bg-green-600',
      accentHover: 'bg-green-700',
      background: 'from-green-50 via-emerald-50 to-green-50',
      surface: 'bg-white/90',
      surfaceHover: 'bg-green-50/80',
      border: 'border-green-300',
      text: 'text-gray-900',
      textSecondary: 'text-gray-700',
      textMuted: 'text-gray-600',
      ring: 'ring-green-500',
      headerText: 'text-gray-900',
      buttonText: 'text-white'
    }
  },
  rose: {
    name: 'Rose Light',
    colors: {
      primary: 'from-pink-500 to-rose-600',
      primaryHover: 'from-pink-600 to-rose-700',
      accent: 'bg-pink-600',
      accentHover: 'bg-pink-700',
      background: 'from-pink-50 via-rose-50 to-pink-50',
      surface: 'bg-white/90',
      surfaceHover: 'bg-pink-50/80',
      border: 'border-pink-300',
      text: 'text-gray-900',
      textSecondary: 'text-gray-700',
      textMuted: 'text-gray-600',
      ring: 'ring-pink-500',
      headerText: 'text-gray-900',
      buttonText: 'text-white'
    }
  }
}

// Theme state
const currentTheme = ref('ocean') // Default to ocean blue
const isDarkMode = ref(true)

// Detect system theme preference
const detectSystemTheme = () => {
  if (typeof window !== 'undefined' && window.matchMedia) {
    return window.matchMedia('(prefers-color-scheme: dark)').matches
  }
  return true // Default to dark mode
}

// Load theme from localStorage on initialization
if (typeof window !== 'undefined') {
  const savedTheme = localStorage.getItem('gemini-chat-theme')
  const savedDarkMode = localStorage.getItem('gemini-chat-dark-mode')
  
  // If no saved preference, use system preference and appropriate theme
  if (!savedTheme) {
    const systemPrefersDark = detectSystemTheme()
    isDarkMode.value = systemPrefersDark
    
    // Set default theme based on system preference
    if (systemPrefersDark) {
      currentTheme.value = 'ocean' // Default dark theme
    } else {
      currentTheme.value = 'sky' // Default light theme
    }
  } else if (themes[savedTheme]) {
    currentTheme.value = savedTheme
  } else {
    // Invalid saved theme, clear it and use system preference
    localStorage.removeItem('gemini-chat-theme')
    const systemPrefersDark = detectSystemTheme()
    currentTheme.value = systemPrefersDark ? 'ocean' : 'sky'
  }
  
  if (savedDarkMode !== null) {
    isDarkMode.value = savedDarkMode === 'true'
  } else {
    // If no saved dark mode preference, use system preference
    isDarkMode.value = detectSystemTheme()
  }
  
  // Listen for system theme changes
  if (window.matchMedia) {
    const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)')
    mediaQuery.addEventListener('change', (e) => {
      // Only auto-switch if user hasn't manually set a preference
      if (localStorage.getItem('gemini-chat-dark-mode') === null) {
        isDarkMode.value = e.matches
        // Auto-switch to appropriate theme variant
        if (localStorage.getItem('gemini-chat-theme') === null) {
          currentTheme.value = e.matches ? 'ocean' : 'sky'
        }
      }
    })
  }
}

export const useTheme = () => {
  // Current theme configuration with fallback
  const theme = computed(() => {
    if (themes[currentTheme.value]) {
      return themes[currentTheme.value]
    }
    // Fallback to ocean if current theme doesn't exist
    console.warn(`Theme '${currentTheme.value}' not found, falling back to 'ocean'`)
    currentTheme.value = 'ocean'
    return themes.ocean
  })
  
  // Theme colors
  const colors = computed(() => theme.value?.colors || themes.ocean.colors)
  
  // Set theme
  const setTheme = (themeName) => {
    if (themes[themeName]) {
      currentTheme.value = themeName
      localStorage.setItem('gemini-chat-theme', themeName)
    }
  }
  
  // Toggle dark mode
  const toggleDarkMode = () => {
    isDarkMode.value = !isDarkMode.value
    localStorage.setItem('gemini-chat-dark-mode', isDarkMode.value.toString())
  }
  
  // Get all available themes
  const availableThemes = computed(() => 
    Object.entries(themes).map(([key, config]) => ({
      key,
      name: config.name,
      preview: config.colors.primary
    }))
  )
  
  // CSS custom properties for dynamic theming
  const cssVariables = computed(() => {
    const vars = {}
    Object.entries(colors.value).forEach(([key, value]) => {
      vars[`--color-${key}`] = value
    })
    return vars
  })
  
  return {
    currentTheme: readonly(currentTheme),
    isDarkMode: readonly(isDarkMode),
    theme: readonly(theme),
    themes,
    colors: readonly(colors),
    availableThemes: readonly(availableThemes),
    cssVariables: readonly(cssVariables),
    setTheme,
    toggleDarkMode
  }
}